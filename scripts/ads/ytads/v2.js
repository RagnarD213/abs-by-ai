'use strict';
//
// YTADS V2 (Dan, 2026-12-09 / updated 2026-12-13): Automated Subscriber Acquisition & Policy Self-Healing Engine
//
// Demand Gen [1.2K VIEWS] campaigns (24611435493 US, 24611435691 Tier 1) were PAUSED on 2026-12-13
// and replaced by real Video Views (Target CPV) In-Feed campaigns managed by scripts/ads/ytads/video-views.js
// + Google Ads Script (since Google Ads API is read-only for VIDEO campaigns).
//
// v2.js owns the 2 clean sixpackabs.com Demand Gen [SUBSCRIBERS] ad groups ($20/day total):
//   - subs-us:     24422704023 / ag 200521202857 ($10/day, US ONLY)
//   - subs-tier1:  24163535721 / ag 199955027502 ($10/day, Tier 1)
//
// Rules (Dan, 2026-12-09 / 2026-12-11 / 2026-12-13):
//   1. New-Video Auto-Add (every 60s):
//      - Long-form + Shorts: add ENABLED to subs-us and subs-tier1 (long-form in-feed only).
//      - Honors skiplist.json and standing no-drug-terms metadata rule.
//   2. Clickbait / Policy Self-Healing (every 15m, Dan 2026-12-13):
//      - Any ENABLED ad in subs-us or subs-tier1 flagged APPROVED_LIMITED or DISAPPROVED
//        gets its copy automatically rewritten with flat tame copy (once per adId) to clear CLICKBAIT.
//   3. Subscriber Acquisition Pruner (every 60m, independently per campaign):
//      - Top 3 lowest cost-per-subscriber videos that have spent >= $10 (with >= 1 conversion)
//        stay ENABLED permanently while in the Top 3.
//      - Any ad with < $10 lifetime spend AND < 60 days old stays ENABLED.
//      - Any other ad that hits >= $10 spend OR >= 60 days old is PAUSED.
//
// CLI preview (read-only dry run):
//   node scripts/ads/ytads/v2.js --dry-run
//   node scripts/ads/ytads/v2.js --apply        (runs one Views + Subs evaluation pass)

const engine = require('./engine.js');
const { fetchVideos } = require('./feed.js');
const { createOp } = require('./instant.js');

const TARGETS = {
  'subs-us':     { campaign: '24422704023', adGroup: '200521202857', kind: 'subs',  longFormOnly: false },
  'subs-tier1':  { campaign: '24163535721', adGroup: '199955027502', kind: 'subs',  longFormOnly: false },
};

const VIEW_KEYS = [];
const SUB_KEYS = ['subs-us', 'subs-tier1'];

const VIEW_THRESHOLD = 1200;     // Dan 2026-12-09: pause [1.2K VIEWS] & stop Tier 2 rescue at 1,200 YouTube views
const RESCUE_HOURS = 48;         // Enable views-tier2 after 48h if still < 1,200 views
const EARLY_RESCUE_IDS = new Set(['JcHZYuqyn0M']); // Dan 2026-12-10: start Tier 2 immediately on JcHZYuqyn0M to clear 1,000+ by Saturday
const SPEND_LIMIT = 10;          // $10 spend test cap in Subscriber Acquisition
const MAX_AGE_DAYS = 60;         // 60-day max test window in Subscriber Acquisition
const TOP_N = 3;                 // Keep top 3 lowest cost/sub ads running in each Subscriber Acquisition campaign

const LOOKBACK_HOURS = 72;
const ADD_POLL_MS = 60 * 1000;
const VIEWS_POLL_MS = 15 * 60 * 1000;
const SUBS_POLL_MS = 60 * 60 * 1000;
const RETRY_AFTER_MS = 5 * 60 * 1000;
const MAX_FAILURES = 12;

const LOCK_ADD = 71631209;
const LOCK_VIEWS = 71631210;
const LOCK_SUBS = 71631211;

// Standing rule (Dan 2026-11-18): never advertise GLP-1 / restricted pharma terms in metadata.
const DRUG_RE = /\b(zepbound|ozempic|wegovy|mounjaro|tirzepatide|semaglutide|retatrutide|glp-?1|syringe|needle|vial)\b/i;

function isDrugRestricted(video) {
  return DRUG_RE.test(`${video.title || ''} ${video.description || ''}`);
}

function finalUrlFor(key, videoId) {
  return `https://sixpackabs.com/?utm_source=google&utm_medium=video_ad&utm_campaign=dgen-${key}&utm_content=yt-${videoId}`;
}

function keyFor(campaignId, adGroupId) {
  return Object.keys(TARGETS).find(
    k => TARGETS[k].campaign === String(campaignId) && TARGETS[k].adGroup === String(adGroupId)
  ) || null;
}

function targetKeysForVideo(isShort) {
  return Object.keys(TARGETS).filter(k => !isShort || !TARGETS[k].longFormOnly);
}

// Pure: determine which (video, keys) pairs still need ads created.
function planAdds({ videos, existing, now, startDate, skiplist }) {
  const out = [];
  const floor = Math.max(new Date(startDate).getTime(), now.getTime() - LOOKBACK_HOURS * 3600e3);
  for (const v of videos) {
    const t = new Date(v.published).getTime();
    if (!(t >= floor)) continue;
    if (engine.isSkipped(v, skiplist)) continue;
    if (isDrugRestricted(v)) continue;
    const keys = targetKeysForVideo(!!v.isShort).filter(k => !existing.has(`${k}:${v.id}`));
    if (keys.length) out.push({ video: v, keys });
  }
  return out;
}

// Pure: Newest-First Spotlight planner for all 3 [1.2K VIEWS] campaigns (Dan, 2026-12-10).
// - Every video with viewCount >= 1,200 is PAUSED across all 3 campaigns.
// - In views-us and views-tier1: ONLY the #1 newest non-disapproved under-1,200 video is ENABLED.
// - In views-tier2: ONLY the #1 newest non-disapproved under-1,200 video with age >= 48h
//   (or listed in earlyRescueIds) is ENABLED.
// All other ads in each [1.2K VIEWS] campaign are PAUSED until their turn in the queue.
// ads: [{ key, adGroupId, adId, name, status, approval, videoId }]
// ytStats: Map<videoId, { viewCount: number, publishedAt: string }>
function planViews({ ads, ytStats, now = new Date(), earlyRescueIds = EARLY_RESCUE_IDS }) {
  const pause = [];
  const enable = [];
  const spotlight = {};
  const warnings = [];
  const nowMs = now.getTime();

  for (const key of VIEW_KEYS) {
    const mine = ads.filter(a => a.key === key && a.videoId);
    const eligible = [];

    for (const a of mine) {
      const st = ytStats.get(a.videoId);
      if (!st) {
        warnings.push(`${key}: no YouTube stats for ${a.videoId} (${a.adId})`);
        continue;
      }
      if (st.viewCount >= VIEW_THRESHOLD) {
        if (a.status === 'ENABLED') {
          pause.push({ ...a, viewCount: st.viewCount, reason: `views>=${VIEW_THRESHOLD}` });
        }
        continue;
      }
      if (a.approval === 'DISAPPROVED') continue;
      const pubMs = Date.parse(st.publishedAt);
      const ageHours = Number.isFinite(pubMs) ? (nowMs - pubMs) / 3600e3 : 0;

      if (key === 'views-tier2') {
        if (ageHours < RESCUE_HOURS && !earlyRescueIds.has(a.videoId)) continue;
      }
      eligible.push({ ...a, viewCount: st.viewCount, pubMs: Number.isFinite(pubMs) ? pubMs : 0, ageHours: +ageHours.toFixed(1) });
    }

    // Pick #1 newest published video (tie-breaker: newest adId)
    eligible.sort((x, y) => (y.pubMs - x.pubMs) || (Number(y.adId) - Number(x.adId)));
    const winner = eligible[0] || null;
    spotlight[key] = winner ? { adId: winner.adId, videoId: winner.videoId, viewCount: winner.viewCount, ageHours: winner.ageHours, name: winner.name } : null;

    for (const a of mine) {
      const st = ytStats.get(a.videoId);
      if (!st || st.viewCount >= VIEW_THRESHOLD) continue; // already handled above
      if (winner && a.adId === winner.adId) {
        if (a.status !== 'ENABLED') {
          enable.push({ ...winner, reason: key === 'views-tier2' ? 'spotlight_tier2' : 'spotlight_newest' });
        }
      } else if (a.status === 'ENABLED') {
        pause.push({ ...a, viewCount: st.viewCount, reason: 'spotlight_queued' });
      }
    }
  }

  return { pause, enable, spotlight, warnings };
}

// Parse creation date stamped in ad name ("... · YYYY-MM-DD") if present.
function adDateMsFromName(name) {
  const m = String(name || '').match(/(\d{4}-\d{2}-\d{2})\s*$/);
  if (!m) return null;
  const t = Date.parse(`${m[1]}T00:00:00Z`);
  return Number.isFinite(t) ? t : null;
}

// Pure: plan Subscriber Acquisition Top-3 winners & $10 / 60-day pruning for ONE campaign.
// ads: [{ key, adGroupId, adId, name, status, approval, videoId, cost, conversions, publishedAt }]
function planSubs({ ads, now = new Date(), skiplist = null }) {
  const nowMs = now.getTime();
  // 1. Rank eligible ads that cleared $10 spend with >= 1 conversion, lowest cost/sub first, max 1 slot per videoId.
  //    Exclude DISAPPROVED/APPROVED_LIMITED, skipped, and drug-restricted ads so paused ghosts never hog Top 3 slots.
  const candidates = ads
    .filter(a =>
      a.cost >= SPEND_LIMIT &&
      a.conversions > 0 &&
      a.approval !== 'DISAPPROVED' &&
      a.approval !== 'APPROVED_LIMITED' &&
      !isDrugRestricted({ title: a.name }) &&
      !(skiplist && engine.isSkipped({ id: a.videoId, title: a.name }, skiplist))
    )
    .map(a => ({ ...a, cpa: a.cost / a.conversions }))
    .sort((x, y) => (x.cpa - y.cpa) || (y.conversions - x.conversions) || (Number(y.adId) - Number(x.adId)));

  const top3 = [];
  const top3VideoIds = new Set();
  for (const c of candidates) {
    if (c.videoId && top3VideoIds.has(c.videoId)) continue;
    top3.push(c);
    if (c.videoId) top3VideoIds.add(c.videoId);
    if (top3.length >= TOP_N) break;
  }
  const top3AdIds = new Set(top3.map(c => c.adId));

  const pause = [];
  const keep = [];
  const enable = [];

  // Re-enable any PAUSED ad that legitimately ranks in Top 3 (e.g. delayed conversions pushed it back into Top 3)
  for (const c of top3) {
    if (c.status === 'PAUSED') {
      enable.push({ ...c, reason: `top${TOP_N}_winner_reenable`, cpa: +c.cpa.toFixed(3) });
    }
  }

  for (const a of ads) {
    if (a.status !== 'ENABLED') continue;
    if (top3AdIds.has(a.adId)) {
      keep.push({ ...a, reason: 'top3_winner', cpa: +(a.cost / a.conversions).toFixed(3) });
      continue;
    }
    // Use the later of video publish date and ad creation date so seeded older winners get a fair 60-day window.
    const pubMs = a.publishedAt ? Date.parse(a.publishedAt) : null;
    const adMs = adDateMsFromName(a.name);
    const startMs = Math.max(Number.isFinite(pubMs) ? pubMs : 0, Number.isFinite(adMs) ? adMs : 0);
    const ageDays = startMs > 0 ? (nowMs - startMs) / 86400e3 : 0;

    if (a.cost >= SPEND_LIMIT) {
      pause.push({ ...a, ageDays: +ageDays.toFixed(1), reason: `spend>=$${SPEND_LIMIT}_not_top${TOP_N}` });
    } else if (ageDays >= MAX_AGE_DAYS) {
      pause.push({ ...a, ageDays: +ageDays.toFixed(1), reason: `age>=${MAX_AGE_DAYS}d_not_top${TOP_N}` });
    } else {
      keep.push({ ...a, ageDays: +ageDays.toFixed(1), reason: 'testing' });
    }
  }

  return { top3: top3.map(c => ({ adId: c.adId, videoId: c.videoId, name: c.name, cost: +c.cost.toFixed(2), conversions: c.conversions, cpa: +c.cpa.toFixed(3) })), enable, pause, keep };
}

// Fetch live public YouTube viewCount + publishedAt in batches of 50 via YouTube Data API.
async function fetchYouTubeStats(videoIds, { fetchImpl = fetch, env = process.env } = {}) {
  const uniq = [...new Set(videoIds.filter(Boolean))];
  const out = new Map();
  if (!uniq.length) return out;
  const tr = await fetchImpl('https://oauth2.googleapis.com/token', {
    method: 'POST',
    body: new URLSearchParams({
      client_id: env.GOOGLE_CLIENT_ID || '',
      client_secret: env.GOOGLE_CLIENT_SECRET || '',
      refresh_token: env.YOUTUBE_REFRESH_TOKEN || '',
      grant_type: 'refresh_token',
    }),
  });
  const tok = await tr.json();
  if (!tok.access_token) throw new Error(`YouTube token error: ${tok.error_description || tok.error || tr.status}`);

  for (let i = 0; i < uniq.length; i += 50) {
    const batch = uniq.slice(i, i + 50);
    const url = `https://www.googleapis.com/youtube/v3/videos?part=snippet,statistics&id=${encodeURIComponent(batch.join(','))}`;
    const r = await fetchImpl(url, { headers: { Authorization: `Bearer ${tok.access_token}` } });
    const data = await r.json();
    if (!r.ok) throw new Error(`YouTube videos.list HTTP ${r.status}: ${data.error?.message || ''}`);
    for (const item of (data.items || [])) {
      out.set(item.id, {
        viewCount: Number(item.statistics?.viewCount || 0),
        publishedAt: item.snippet?.publishedAt || null,
        title: item.snippet?.title || '',
      });
    }
  }
  return out;
}

async function readCampaignAds(ads, keys, { includeMetrics = false, includeCopy = false } = {}) {
  if (!keys.length) return [];
  const assetRows = await ads.search(`SELECT asset.resource_name, asset.youtube_video_asset.youtube_video_id FROM asset WHERE asset.type = 'YOUTUBE_VIDEO'`);
  const assetToYt = new Map();
  for (const r of assetRows) {
    const yt = r.asset.youtubeVideoAsset && r.asset.youtubeVideoAsset.youtubeVideoId;
    if (yt) assetToYt.set(r.asset.resourceName, yt);
  }
  const cids = [...new Set(keys.map(k => TARGETS[k].campaign))].join(',');
  const agids = [...new Set(keys.map(k => TARGETS[k].adGroup))].join(',');
  const metricCols = includeMetrics ? ', metrics.cost_micros, metrics.conversions' : '';
  const copyCols = includeCopy
    ? ', ad_group_ad.policy_summary.policy_topic_entries, ad_group_ad.ad.demand_gen_video_responsive_ad.headlines, ad_group_ad.ad.demand_gen_video_responsive_ad.long_headlines, ad_group_ad.ad.demand_gen_video_responsive_ad.descriptions'
    : '';
  const rows = await ads.search(`
    SELECT campaign.id, ad_group.id, ad_group_ad.ad.id, ad_group_ad.ad.name, ad_group_ad.status,
           ad_group_ad.policy_summary.approval_status,
           ad_group_ad.ad.demand_gen_video_responsive_ad.videos${metricCols}${copyCols}
    FROM ad_group_ad
    WHERE campaign.id IN (${cids}) AND ad_group.id IN (${agids}) AND ad_group_ad.status != 'REMOVED'
  `);
  return rows.map(r => {
    const ad = r.adGroupAd.ad;
    const dg = ad.demandGenVideoResponsiveAd || {};
    const v0 = (dg.videos || [])[0];
    const videoId = (v0 && assetToYt.get(v0.asset)) || ((ad.name || '').match(/yt:([A-Za-z0-9_-]{11})/) || [])[1] || null;
    const topics = ((r.adGroupAd.policySummary || {}).policyTopicEntries || []).map(t => t.topic).filter(Boolean);
    return {
      key: keyFor(r.campaign.id, r.adGroup.id),
      campaignId: String(r.campaign.id),
      adGroupId: String(r.adGroup.id),
      adId: String(ad.id),
      name: ad.name || '',
      status: r.adGroupAd.status,
      approval: (r.adGroupAd.policySummary || {}).approvalStatus || null,
      topics,
      videoId,
      cost: includeMetrics ? Number(r.metrics?.costMicros || 0) / 1e6 : 0,
      conversions: includeMetrics ? Number(r.metrics?.conversions || 0) : 0,
      copy: includeCopy ? {
        headlines: (dg.headlines || []).map(x => x.text).filter(Boolean),
        longHeadlines: (dg.longHeadlines || []).map(x => x.text).filter(Boolean),
        descriptions: (dg.descriptions || []).map(x => x.text).filter(Boolean),
      } : null,
    };
  }).filter(a => a.key);
}

// Pure: select enabled ads in subs campaigns that are APPROVED_LIMITED or DISAPPROVED and haven't been healed yet.
// Skips ads that already carry "· r2 ·" in their name so healing never loops.
function planPolicyHeals({ ads, healedAdIds = new Set() }) {
  return ads.filter(a =>
    a.status === 'ENABLED' &&
    a.videoId &&
    !/\br2\b/i.test(a.name || '') &&
    (a.approval === 'APPROVED_LIMITED' || a.approval === 'DISAPPROVED') &&
    !healedAdIds.has(String(a.adId))
  );
}

async function runPolicyHealPass({ ads, db, pool, writeTameHeadlinesFor, apply, log = console.log }) {
  if (!SUB_KEYS.length) return { candidates: [], healed: [] };
  const list = await readCampaignAds(ads, SUB_KEYS, { includeMetrics: false, includeCopy: true });
  const healedAdIds = new Set();
  if (pool) {
    const rows = (await pool.query("SELECT ad_id FROM ytads_events WHERE event = 'v2:policy_healed' AND ad_id IS NOT NULL")).rows;
    for (const r of rows) healedAdIds.add(String(r.ad_id));
  }
  const candidates = planPolicyHeals({ ads: list, healedAdIds });
  log(`YTADS v2 policy-heal: ${candidates.length} limited/disapproved ad(s) to replace with fresh r2 tame copy${apply ? '' : ' (dry run)'}`);
  const healed = [];
  if (!apply || !candidates.length || !writeTameHeadlinesFor) return { candidates, healed };

  const tameByVideo = new Map();
  const assetByVideo = new Map();
  const tplByKey = new Map();
  const now = new Date();

  async function getTemplate(key) {
    if (tplByKey.has(key)) return tplByKey.get(key);
    const t = TARGETS[key];
    const rows = await ads.search(
      `SELECT ad_group_ad.ad.id, ad_group_ad.ad.demand_gen_video_responsive_ad.business_name, ` +
      `ad_group_ad.ad.demand_gen_video_responsive_ad.logo_images, ad_group_ad.ad.demand_gen_video_responsive_ad.call_to_actions ` +
      `FROM ad_group_ad WHERE campaign.id = ${t.campaign} AND ad_group.id = ${t.adGroup} ` +
      `AND ad_group_ad.status != 'REMOVED' AND ad_group_ad.ad.type = 'DEMAND_GEN_VIDEO_RESPONSIVE_AD' ORDER BY ad_group_ad.ad.id DESC`
    );
    const usable = rows.find(r => {
      const d = r.adGroupAd.ad.demandGenVideoResponsiveAd || {};
      return d.businessName && (d.logoImages || []).length;
    });
    if (!usable) throw new Error(`${key}: no template ad found`);
    const d = usable.adGroupAd.ad.demandGenVideoResponsiveAd;
    const tpl = {
      adGroupId: t.adGroup,
      businessName: d.businessName.text,
      logoImages: d.logoImages.map(x => x.asset),
      callToActions: (d.callToActions || []).map(x => x.asset),
    };
    tplByKey.set(key, tpl);
    return tpl;
  }

  async function getVideoAsset(videoId) {
    if (assetByVideo.has(videoId)) return assetByVideo.get(videoId);
    const rows = await ads.search(`SELECT asset.resource_name FROM asset WHERE asset.type = 'YOUTUBE_VIDEO' AND asset.youtube_video_asset.youtube_video_id = '${videoId}'`);
    if (!rows.length) throw new Error(`no video asset for ${videoId}`);
    assetByVideo.set(videoId, rows[0].asset.resourceName);
    return rows[0].asset.resourceName;
  }

  for (const a of candidates) {
    try {
      let set = tameByVideo.get(a.videoId);
      if (!set) {
        const title = engine.titleOf(a.name) || a.name;
        set = await writeTameHeadlinesFor({ id: a.videoId, title, description: '' }, a.copy, a.topics);
        if (set) tameByVideo.set(a.videoId, set);
      }
      if (!set) continue;
      const tpl = await getTemplate(a.key);
      const videoAsset = await getVideoAsset(a.videoId);
      const title = engine.titleOf(a.name) || a.name;
      const r2Name = engine.testAdName(a.videoId, a.key, now, title, 2);
      const pauseOp = {
        adGroupAdOperation: {
          update: { resourceName: `customers/${ads.CID}/adGroupAds/${a.adGroupId}~${a.adId}`, status: 'PAUSED' },
          updateMask: 'status',
        },
      };
      // Check if video is long-form (keep in-feed only) by inspecting existing ad name / default to in-feed safe
      const createR2Op = createOp({
        cid: ads.CID, adGroupId: tpl.adGroupId, name: r2Name, set, template: tpl,
        videoAsset, isShort: false, status: 'ENABLED', finalUrls: [finalUrlFor(a.key, a.videoId)],
      });
      const r = await ads.mutate([pauseOp, createR2Op], { note: `v2 policy heal: pause ${a.adId} (${a.approval}) + create fresh r2`, reason: 'ytads-v2-policy-heal' });
      const newAdId = String(r.results[1] || '').split('~').pop();
      if (db) await db.event(a.videoId, a.key, a.adId, 'v2:policy_healed', { approval: a.approval, topics: a.topics, name: a.name, replacedByAdId: newAdId, r2Name, set });
      healed.push({ ...a, replacedByAdId: newAdId });
      log(`  HEALED ${a.key} ${a.adId} -> new r2 ad ${newAdId} (${a.approval} ${a.topics.join(',')})`);
    } catch (e) {
      log(`  HEAL ERR ${a.adId}: ${e.message}`);
      if (db) await db.event(a.videoId, a.key, a.adId, 'error', { op: 'v2PolicyHeal', error: e.message }).catch(() => {});
    }
  }
  return { candidates, healed };
}

async function runViewsPass({ ads, db, apply, now = new Date(), log = console.log, fetchImpl = fetch, env = process.env }) {
  if (!VIEW_KEYS.length) return { pause: [], enable: [], spotlight: {}, warnings: [] };
  const list = await readCampaignAds(ads, VIEW_KEYS, { includeMetrics: false });
  const ytStats = await fetchYouTubeStats(list.map(a => a.videoId), { fetchImpl, env });
  const p = planViews({ ads: list, ytStats, now });
  const spotStr = VIEW_KEYS.map(k => `${k}=${p.spotlight[k] ? `${p.spotlight[k].videoId}(${p.spotlight[k].viewCount})` : 'none'}`).join(' ');
  log(`YTADS v2 views: ${list.length} ad(s), spotlight [${spotStr}], enable ${p.enable.length}, pause ${p.pause.length}${apply ? '' : ' (dry run)'}`);
  for (const a of p.enable) log(`  ENABLE ${a.key} ${a.adId} (${a.reason}, ${a.viewCount} views, ${a.ageHours}h) ${a.name}`);
  for (const a of p.pause) log(`  PAUSE  ${a.key} ${a.adId} (${a.reason}, ${a.viewCount} views) ${a.name}`);
  for (const w of p.warnings) log(`  WARN   ${w}`);
  if (!apply) return p;

  const ops = [
    ...p.enable.map(a => ({ adGroupAdOperation: { update: { resourceName: `customers/${ads.CID}/adGroupAds/${a.adGroupId}~${a.adId}`, status: 'ENABLED' }, updateMask: 'status' } })),
    ...p.pause.map(a => ({ adGroupAdOperation: { update: { resourceName: `customers/${ads.CID}/adGroupAds/${a.adGroupId}~${a.adId}`, status: 'PAUSED' }, updateMask: 'status' } })),
  ];
  if (ops.length) {
    await ads.mutate(ops, { note: `v2 views spotlight: enable ${p.enable.length}, pause ${p.pause.length}`, reason: 'ytads-v2-views' });
    if (db) {
      for (const a of p.enable) await db.event(a.videoId, a.key, a.adId, 'v2:spotlight_enabled', { reason: a.reason, viewCount: a.viewCount, ageHours: a.ageHours, name: a.name });
      for (const a of p.pause) await db.event(a.videoId, a.key, a.adId, a.reason.startsWith('views>=') ? 'v2:views_paused' : 'v2:spotlight_queued', { reason: a.reason, viewCount: a.viewCount, name: a.name });
    }
  }
  return p;
}

async function runSubsPass({ ads, db, apply, skiplist = null, now = new Date(), log = console.log, fetchImpl = fetch, env = process.env }) {
  const effectiveSkiplist = skiplist || (() => {
    try { return require('./skiplist.json'); } catch { return { videoIds: [], titlePatterns: [] }; }
  })();
  const list = await readCampaignAds(ads, SUB_KEYS, { includeMetrics: true });
  const ytStats = await fetchYouTubeStats(list.map(a => a.videoId), { fetchImpl, env });
  const enriched = list.map(a => ({ ...a, publishedAt: ytStats.get(a.videoId)?.publishedAt || null }));
  const results = {};

  for (const key of SUB_KEYS) {
    const mine = enriched.filter(a => a.key === key);
    const p = planSubs({ ads: mine, now, skiplist: effectiveSkiplist });
    results[key] = p;
    log(`YTADS v2 subs [${key}]: ${mine.length} ad(s), top3=${p.top3.length}, keep=${p.keep.length}, enable=${p.enable.length}, pause=${p.pause.length}${apply ? '' : ' (dry run)'}`);
    for (const c of p.top3) log(`  TOP3   ${c.adId} $${c.cpa}/sub ($${c.cost}, ${c.conversions} subs) ${c.name}`);
    for (const a of p.enable) log(`  ENABLE ${a.adId} (${a.reason}, $${a.cpa}/sub, $${a.cost.toFixed(2)}, ${a.conversions} subs) ${a.name}`);
    for (const a of p.pause) log(`  PAUSE  ${a.adId} (${a.reason}, $${a.cost.toFixed(2)}, ${a.conversions} subs, ${a.ageDays}d) ${a.name}`);
    if (apply && (p.enable.length || p.pause.length)) {
      const ops = [
        ...p.enable.map(a => ({ adGroupAdOperation: { update: { resourceName: `customers/${ads.CID}/adGroupAds/${a.adGroupId}~${a.adId}`, status: 'ENABLED' }, updateMask: 'status' } })),
        ...p.pause.map(a => ({ adGroupAdOperation: { update: { resourceName: `customers/${ads.CID}/adGroupAds/${a.adGroupId}~${a.adId}`, status: 'PAUSED' }, updateMask: 'status' } })),
      ];
      await ads.mutate(
        ops,
        { note: `v2 subs [${key}]: enable ${p.enable.length}, pause ${p.pause.length} ad(s)`, reason: 'ytads-v2-subs' }
      );
      if (db) {
        for (const a of p.enable) await db.event(a.videoId, key, a.adId, 'v2:subs_reenabled', { reason: a.reason, cost: +a.cost.toFixed(2), conversions: a.conversions, cpa: a.cpa, name: a.name });
        for (const a of p.pause) await db.event(a.videoId, key, a.adId, 'v2:subs_paused', { reason: a.reason, cost: +a.cost.toFixed(2), conversions: a.conversions, ageDays: a.ageDays, name: a.name });
      }
    }
  }
  return results;
}

// Dan 2026-12-18: One-time scheduled budget transitions (America/Chicago date, Postgres-guarded).
// Holiday trim (Dec 18-25): $15/day each Views, $5/day each Subscribers ($40/day active).
// Day after Christmas (Dec 26): ramp to $20/day each Views + $20/day each Subscribers ($80/day active).
const SCHEDULED_BUDGET_RAMPS = [
  {
    id: 'budget_ramp_20261226',
    dateCT: '2026-12-26',
    budgets: [
      { campaignId: '24634217434', amount: 20, label: 'views-us-infeed' },
      { campaignId: '24623167563', amount: 20, label: 'views-tier1-infeed' },
      { campaignId: '24627807761', amount: 20, label: 'views-us-rescue' },
      { campaignId: '24627814454', amount: 20, label: 'views-tier1-rescue' },
      { campaignId: '24422704023', amount: 20, label: 'subs-us' },
      { campaignId: '24163535721', amount: 20, label: 'subs-tier1' },
    ],
  },
];

function centralDateStr(now = new Date()) {
  const parts = new Intl.DateTimeFormat('en-US', {
    timeZone: 'America/Chicago',
    year: 'numeric',
    month: '2-digit',
    day: '2-digit',
  }).formatToParts(now);
  const p = Object.fromEntries(parts.map(x => [x.type, x.value]));
  return `${p.year}-${p.month}-${p.day}`;
}

function dueBudgetRamps({ now = new Date(), doneIds = new Set(), ramps = SCHEDULED_BUDGET_RAMPS } = {}) {
  const todayCT = centralDateStr(now);
  return ramps.filter(r => todayCT >= r.dateCT && !doneIds.has(r.id));
}

async function runScheduledBudgetsPass({ ads, db, pool, apply, now = new Date(), log = console.log, ramps = SCHEDULED_BUDGET_RAMPS }) {
  const doneIds = new Set();
  if (pool) {
    const rows = (await pool.query("SELECT detail->>'rampId' AS id FROM ytads_events WHERE event = 'v2:budget_ramp'")).rows;
    for (const r of rows) if (r.id) doneIds.add(r.id);
  }
  const due = dueBudgetRamps({ now, doneIds, ramps });
  if (!due.length) return [];

  const applied = [];
  for (const ramp of due) {
    const cids = ramp.budgets.map(b => b.campaignId).join(',');
    const rows = await ads.search(
      `SELECT campaign.id, campaign_budget.resource_name, campaign_budget.amount_micros FROM campaign WHERE campaign.id IN (${cids})`
    );
    const byId = new Map(rows.map(r => [String(r.campaign.id), r.campaignBudget.resourceName]));
    const ops = [];
    for (const b of ramp.budgets) {
      const rn = byId.get(b.campaignId);
      if (!rn) throw new Error(`budget ramp ${ramp.id}: missing campaign ${b.campaignId}`);
      ops.push({
        campaignBudgetOperation: {
          update: { resourceName: rn, amountMicros: String(b.amount * 1e6) },
          updateMask: 'amount_micros',
        },
      });
    }
    log(`YTADS v2 budget-ramp [${ramp.id}]: updating ${ops.length} campaign budgets for ${ramp.dateCT}${apply ? '' : ' (dry run)'}`);
    if (apply) {
      await ads.mutate(ops, { note: `v2 scheduled budget ramp ${ramp.id} (${ramp.dateCT})`, reason: 'ytads-v2-budget' });
      if (db) await db.event(null, 'budget', null, 'v2:budget_ramp', { rampId: ramp.id, dateCT: ramp.dateCT, budgets: ramp.budgets });
    }
    applied.push(ramp.id);
  }
  return applied;
}

function start({ pool, db, writeHeadlinesFor, writeTameHeadlinesFor, config, ads = require('../api/client.js') }) {
  const done = new Set();
  const failures = new Map();
  let busyAdd = false, busyViews = false, busySubs = false;
  const allCampaignIds = [...new Set(Object.values(TARGETS).map(t => t.campaign))].join(',');
  const allAdGroupIds = [...new Set(Object.values(TARGETS).map(t => t.adGroup))].join(',');

  async function withLock(lockKey, fn) {
    const lock = await pool.connect().catch(() => null);
    if (!lock) return;
    let locked = false;
    try {
      locked = (await lock.query('SELECT pg_try_advisory_lock($1) AS ok', [lockKey])).rows[0].ok;
      if (!locked) return;
      await fn();
    } finally {
      if (locked) await lock.query('SELECT pg_advisory_unlock($1)', [lockKey]).catch(() => {});
      lock.release();
    }
  }

  async function existingAds(videoIds) {
    const found = new Set();
    for (const id of videoIds) {
      const rows = await ads.search(
        `SELECT campaign.id, ad_group.id FROM ad_group_ad WHERE campaign.id IN (${allCampaignIds}) AND ad_group.id IN (${allAdGroupIds}) AND ad_group_ad.ad.name LIKE '%yt:${id}%'`
      );
      for (const r of rows) {
        const key = keyFor(r.campaign.id, r.adGroup && r.adGroup.id);
        if (key) found.add(`${key}:${id}`);
      }
    }
    return found;
  }

  async function templateFor(key) {
    const t = TARGETS[key];
    const rows = await ads.search(
      `SELECT ad_group_ad.ad.id, ad_group_ad.ad.demand_gen_video_responsive_ad.business_name, ` +
      `ad_group_ad.ad.demand_gen_video_responsive_ad.logo_images, ad_group_ad.ad.demand_gen_video_responsive_ad.call_to_actions ` +
      `FROM ad_group_ad WHERE campaign.id = ${t.campaign} AND ad_group.id = ${t.adGroup} ` +
      `AND ad_group_ad.status != 'REMOVED' AND ad_group_ad.ad.type = 'DEMAND_GEN_VIDEO_RESPONSIVE_AD' ORDER BY ad_group_ad.ad.id DESC`
    );
    const usable = rows.find(r => {
      const d = r.adGroupAd.ad.demandGenVideoResponsiveAd || {};
      return d.businessName && (d.logoImages || []).length;
    });
    if (!usable) throw new Error(`${key}: no template ad found in ad group ${t.adGroup}`);
    const d = usable.adGroupAd.ad.demandGenVideoResponsiveAd;
    return {
      adGroupId: t.adGroup,
      templateAdId: usable.adGroupAd.ad.id,
      businessName: d.businessName.text,
      logoImages: d.logoImages.map(x => x.asset),
      callToActions: (d.callToActions || []).map(x => x.asset),
    };
  }

  async function videoAssetFor(videoId) {
    const rows = await ads.search(`SELECT asset.resource_name FROM asset WHERE asset.type = 'YOUTUBE_VIDEO' AND asset.youtube_video_asset.youtube_video_id = '${videoId}'`);
    if (rows.length) return rows[0].asset.resourceName;
    const r = await ads.mutate([{ assetOperation: { create: { youtubeVideoAsset: { youtubeVideoId: videoId }, name: 'yt ' + videoId } } }],
      { note: `v2: video asset for ${videoId}`, reason: 'ytads-v2-add' });
    return r.results[0];
  }

  async function headlinesFor(video) {
    const rows = (await pool.query("SELECT event, detail FROM ytads_events WHERE video_id = $1 AND event IN ('headlines','skip') ORDER BY at", [video.id])).rows;
    const last = rows.filter(r => r.event === 'headlines' && r.detail && r.detail.set).pop();
    if (last) return last.detail.set;
    if (rows.some(r => r.event === 'skip' && r.detail && r.detail.permanent)) return null;
    return writeHeadlinesFor(video);
  }

  async function tickAdd() {
    if (busyAdd) return;
    busyAdd = true;
    try {
      await withLock(LOCK_ADD, async () => {
        const cfg = config();
        const now = new Date();
        const videos = await fetchVideos();
        let todo = planAdds({ videos, existing: done, now, startDate: cfg.startDate, skiplist: cfg.skiplist })
          .filter(({ video }) => { const f = failures.get(video.id); return !f || (f.n < MAX_FAILURES && now - f.last >= RETRY_AFTER_MS); });
        if (!todo.length) return;
        const have = await existingAds(todo.map(t => t.video.id));
        for (const k of have) done.add(k);
        todo = planAdds({ videos: todo.map(t => t.video), existing: done, now, startDate: cfg.startDate, skiplist: cfg.skiplist });
        for (const { video, keys } of todo) {
          try {
            const set = await headlinesFor(video);
            if (!set) { for (const k of keys) done.add(`${k}:${video.id}`); continue; }
            const asset = await videoAssetFor(video.id);
            for (const key of keys) {
              const tpl = await templateFor(key);
              const name = engine.testAdName(video.id, key, now, video.title);
              const status = TARGETS[key].startPaused ? 'PAUSED' : 'ENABLED';
              const op = createOp({
                cid: ads.CID, adGroupId: tpl.adGroupId, name, set, template: tpl,
                videoAsset: asset, isShort: !!video.isShort, status, finalUrls: [finalUrlFor(key, video.id)],
              });
              const r = await ads.mutate([op], { note: `v2: new video ${video.id} -> ${key}`, reason: 'ytads-v2-add' });
              const adId = String(r.results[0] || '').split('~').pop();
              done.add(`${key}:${video.id}`);
              await db.event(video.id, key, adId, 'created', { name, via: 'v2', status, isShort: !!video.isShort, inFeedOnly: !video.isShort });
              console.log(`YTADS v2: created [${status}] ${name} (${adId})`);
            }
            failures.delete(video.id);
          } catch (e) {
            const f = failures.get(video.id) || { n: 0, last: 0 };
            f.n++; f.last = Date.now(); failures.set(video.id, f);
            console.error(`YTADS v2 add ${video.id} failed (${f.n}/${MAX_FAILURES}):`, e.message);
            await db.event(video.id, null, null, 'error', { op: 'v2Add', title: video.title, attempt: f.n, error: e.message }).catch(() => {});
          }
        }
      });
    } catch (e) {
      console.error('YTADS v2 tickAdd:', e.message);
    } finally { busyAdd = false; }
  }

  async function tickViews() {
    if (busyViews) return;
    busyViews = true;
    try {
      await withLock(LOCK_VIEWS, async () => {
        if (VIEW_KEYS.length) await runViewsPass({ ads, db, pool, apply: true });
        await runPolicyHealPass({ ads, db, pool, writeTameHeadlinesFor, apply: true });
        await runScheduledBudgetsPass({ ads, db, pool, apply: true });
      });
    } catch (e) {
      console.error('YTADS v2 tickViews:', e.message);
      await db.event(null, null, null, 'error', { op: 'v2Views', error: e.message }).catch(() => {});
    } finally { busyViews = false; }
  }

  async function tickSubs() {
    if (busySubs) return;
    busySubs = true;
    try {
      await withLock(LOCK_SUBS, () => runSubsPass({ ads, db, apply: true, skiplist: config().skiplist }));
    } catch (e) {
      console.error('YTADS v2 tickSubs:', e.message);
      await db.event(null, null, null, 'error', { op: 'v2Subs', error: e.message }).catch(() => {});
    } finally { busySubs = false; }
  }

  setTimeout(tickAdd, 20 * 1000).unref?.();
  setInterval(tickAdd, ADD_POLL_MS).unref?.();
  setTimeout(tickViews, 45 * 1000).unref?.();
  setInterval(tickViews, VIEWS_POLL_MS).unref?.();
  setTimeout(tickSubs, 90 * 1000).unref?.();
  setInterval(tickSubs, SUBS_POLL_MS).unref?.();
  console.log(`YTADS v2: active (spotlight 1-at-a-time @ ${VIEW_THRESHOLD} views / ${RESCUE_HOURS}h tier2; subs top ${TOP_N} / $${SPEND_LIMIT} / ${MAX_AGE_DAYS}d)`);
  return { tickAdd, tickViews, tickSubs };
}

module.exports = {
  start, runViewsPass, runSubsPass, runPolicyHealPass, runScheduledBudgetsPass,
  planAdds, planViews, planSubs, planPolicyHeals, dueBudgetRamps, centralDateStr, isDrugRestricted, finalUrlFor, keyFor, targetKeysForVideo,
  TARGETS, VIEW_KEYS, SUB_KEYS, VIEW_THRESHOLD, RESCUE_HOURS, EARLY_RESCUE_IDS, SPEND_LIMIT, MAX_AGE_DAYS, TOP_N, SCHEDULED_BUDGET_RAMPS,
};

if (require.main === module) {
  const fs = require('fs');
  const os = require('os');
  const path = require('path');
  const envPath = path.join(os.homedir(), '.absbyai-secrets.env');
  if (fs.existsSync(envPath)) {
    for (const line of fs.readFileSync(envPath, 'utf8').split('\n')) {
      const m = line.match(/^\s*(?:export\s+)?([A-Z0-9_]+)\s*=\s*(.*)\s*$/);
      if (m && !process.env[m[1]]) process.env[m[1]] = m[2].replace(/^["']|["']$/g, '');
    }
  }
  const apply = process.argv.includes('--apply');
  const ads = require('../api/client.js');
  (async () => {
    await runViewsPass({ ads, apply });
    await runSubsPass({ ads, apply });
  })().catch(e => { console.error(e.message); process.exit(1); });
}

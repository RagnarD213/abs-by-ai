'use strict';
//
// YTADS V2 (Dan, 2026-12-09): Automated Engagement & Subscriber Acquisition Engine
//
// Replaces instant.js + sunday.js once YTADS_V2=1 is enabled on Railway (abs-by-ai).
// Works across 5 clean sixpackabs.com Demand Gen ad groups:
//   [1.2K VIEWS] (Long-Form ONLY, in-feed only):
//     - views-us:    24611435493 / ag 202408687363 ($25/day, US ONLY, new campaign)
//     - views-tier1: 24611435691 / ag 208402008888 ($10/day, Tier 1, new campaign)
//     - views-tier2: 24122099676 / ag 205816771194 ($5/day,  Tier 2 emergency, $0.05 tCPA, 48h rescue)
//   [SUBSCRIBERS] (Long-Form + Shorts, existing trained US & Tier 1 campaigns):
//     - subs-us:     24422704023 / ag 200521202857 ($10/day, US ONLY)
//     - subs-tier1:  24163535721 / ag 199955027502 ($10/day, Tier 1)
//
// Rules (Dan, 2026-12-09):
//   1. New-Video Auto-Add (every 60s):
//      - Long-form: add ENABLED to views-us, views-tier1, subs-us, subs-tier1; add PAUSED to views-tier2.
//      - Short-form: add ENABLED to subs-us and subs-tier1 only.
//      - Honors skiplist.json and standing no-drug-terms metadata rule.
//   2. Video Views Manager — Newest-First Spotlight (every 15m, Dan 2026-12-10):
//      - Pull live public YouTube view counts and publish dates.
//      - Pause any video across all 3 [1.2K VIEWS] campaigns once YouTube viewCount >= 1,200.
//        (Never pauses it in Subscriber Acquisition campaigns.)
//      - In views-us and views-tier1: run ONLY the #1 newest eligible (non-disapproved)
//        under-1,200 long-form video at a time (auto-pausing older backlog ads and rotating
//        to the next newest as soon as the current spotlight hits 1,200 views).
//      - In views-tier2 (Emergency): run ONLY the #1 newest eligible under-1,200 long-form
//        video that is >= 48 hours old (or in EARLY_RESCUE_IDS), rotating automatically
//        as each video hits 1,200 views.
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
  'views-us':    { campaign: '24611435493', adGroup: '202408687363', kind: 'views', longFormOnly: true },
  'views-tier1': { campaign: '24611435691', adGroup: '208402008888', kind: 'views', longFormOnly: true },
  'views-tier2': { campaign: '24122099676', adGroup: '205816771194', kind: 'views', longFormOnly: true, startPaused: true },
  'subs-us':     { campaign: '24422704023', adGroup: '200521202857', kind: 'subs',  longFormOnly: false },
  'subs-tier1':  { campaign: '24163535721', adGroup: '199955027502', kind: 'subs',  longFormOnly: false },
};

const VIEW_KEYS = ['views-us', 'views-tier1', 'views-tier2'];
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
function planSubs({ ads, now = new Date() }) {
  const nowMs = now.getTime();
  // 1. Rank ads that cleared $10 spend with >= 1 conversion, lowest cost/sub first, max 1 slot per videoId
  const candidates = ads
    .filter(a => a.cost >= SPEND_LIMIT && a.conversions > 0 && a.approval !== 'DISAPPROVED')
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

  return { top3: top3.map(c => ({ adId: c.adId, videoId: c.videoId, name: c.name, cost: +c.cost.toFixed(2), conversions: c.conversions, cpa: +c.cpa.toFixed(3) })), pause, keep };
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

async function readCampaignAds(ads, keys, { includeMetrics = false } = {}) {
  const assetRows = await ads.search(`SELECT asset.resource_name, asset.youtube_video_asset.youtube_video_id FROM asset WHERE asset.type = 'YOUTUBE_VIDEO'`);
  const assetToYt = new Map();
  for (const r of assetRows) {
    const yt = r.asset.youtubeVideoAsset && r.asset.youtubeVideoAsset.youtubeVideoId;
    if (yt) assetToYt.set(r.asset.resourceName, yt);
  }
  const cids = [...new Set(keys.map(k => TARGETS[k].campaign))].join(',');
  const agids = [...new Set(keys.map(k => TARGETS[k].adGroup))].join(',');
  const metricCols = includeMetrics ? ', metrics.cost_micros, metrics.conversions' : '';
  const rows = await ads.search(`
    SELECT campaign.id, ad_group.id, ad_group_ad.ad.id, ad_group_ad.ad.name, ad_group_ad.status,
           ad_group_ad.policy_summary.approval_status,
           ad_group_ad.ad.demand_gen_video_responsive_ad.videos${metricCols}
    FROM ad_group_ad
    WHERE campaign.id IN (${cids}) AND ad_group.id IN (${agids}) AND ad_group_ad.status != 'REMOVED'
  `);
  return rows.map(r => {
    const ad = r.adGroupAd.ad;
    const v0 = ((ad.demandGenVideoResponsiveAd || {}).videos || [])[0];
    const videoId = (v0 && assetToYt.get(v0.asset)) || ((ad.name || '').match(/yt:([A-Za-z0-9_-]{11})/) || [])[1] || null;
    return {
      key: keyFor(r.campaign.id, r.adGroup.id),
      campaignId: String(r.campaign.id),
      adGroupId: String(r.adGroup.id),
      adId: String(ad.id),
      name: ad.name || '',
      status: r.adGroupAd.status,
      approval: (r.adGroupAd.policySummary || {}).approvalStatus || null,
      videoId,
      cost: includeMetrics ? Number(r.metrics?.costMicros || 0) / 1e6 : 0,
      conversions: includeMetrics ? Number(r.metrics?.conversions || 0) : 0,
    };
  }).filter(a => a.key);
}

async function runViewsPass({ ads, db, apply, now = new Date(), log = console.log, fetchImpl = fetch, env = process.env }) {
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

async function runSubsPass({ ads, db, apply, now = new Date(), log = console.log, fetchImpl = fetch, env = process.env }) {
  const list = await readCampaignAds(ads, SUB_KEYS, { includeMetrics: true });
  const ytStats = await fetchYouTubeStats(list.map(a => a.videoId), { fetchImpl, env });
  const enriched = list.map(a => ({ ...a, publishedAt: ytStats.get(a.videoId)?.publishedAt || null }));
  const results = {};

  for (const key of SUB_KEYS) {
    const mine = enriched.filter(a => a.key === key);
    const p = planSubs({ ads: mine, now });
    results[key] = p;
    log(`YTADS v2 subs [${key}]: ${mine.length} ad(s), top3=${p.top3.length}, keep=${p.keep.length}, pause=${p.pause.length}${apply ? '' : ' (dry run)'}`);
    for (const c of p.top3) log(`  TOP3  ${c.adId} $${c.cpa}/sub ($${c.cost}, ${c.conversions} subs) ${c.name}`);
    for (const a of p.pause) log(`  PAUSE ${a.adId} (${a.reason}, $${a.cost.toFixed(2)}, ${a.conversions} subs, ${a.ageDays}d) ${a.name}`);
    if (apply && p.pause.length) {
      await ads.mutate(
        p.pause.map(a => ({ adGroupAdOperation: { update: { resourceName: `customers/${ads.CID}/adGroupAds/${a.adGroupId}~${a.adId}`, status: 'PAUSED' }, updateMask: 'status' } })),
        { note: `v2 subs [${key}]: pause ${p.pause.length} ad(s)`, reason: 'ytads-v2-subs' }
      );
      if (db) for (const a of p.pause) await db.event(a.videoId, key, a.adId, 'v2:subs_paused', { reason: a.reason, cost: +a.cost.toFixed(2), conversions: a.conversions, ageDays: a.ageDays, name: a.name });
    }
  }
  return results;
}

function start({ pool, db, writeHeadlinesFor, config, ads = require('../api/client.js') }) {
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
      await withLock(LOCK_VIEWS, () => runViewsPass({ ads, db, pool, apply: true }));
    } catch (e) {
      console.error('YTADS v2 tickViews:', e.message);
      await db.event(null, null, null, 'error', { op: 'v2Views', error: e.message }).catch(() => {});
    } finally { busyViews = false; }
  }

  async function tickSubs() {
    if (busySubs) return;
    busySubs = true;
    try {
      await withLock(LOCK_SUBS, () => runSubsPass({ ads, db, apply: true }));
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
  start, runViewsPass, runSubsPass,
  planAdds, planViews, planSubs, isDrugRestricted, finalUrlFor, keyFor, targetKeysForVideo,
  TARGETS, VIEW_KEYS, SUB_KEYS, VIEW_THRESHOLD, RESCUE_HOURS, EARLY_RESCUE_IDS, SPEND_LIMIT, MAX_AGE_DAYS, TOP_N,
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

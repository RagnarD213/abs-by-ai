'use strict';
//
// YTADS VIDEO VIEWS PACING & SELF-HEALING ENGINE (Dan, 2026-12-13)
//
// Manages the real Google Ads Video Views (Target/Max CPV) campaigns that replaced
// the broken Demand Gen [1.2K VIEWS] campaigns (paused 2026-12-13).
//
// Architecture:
//   - Google Ads REST API is read-only for VIDEO campaigns (MUTATE_NOT_ALLOWED),
//     so an hourly Google Ads Script (video-views-script.js) posts a snapshot of the
//     Video Views campaigns/ad groups/ads to POST /api/ytads/video-views/sync,
//     receives deterministic commands from this pure engine, executes them via
//     AdsApp.videoCampaigns(), and posts results to /api/ytads/video-views/results.
//
// Standing Rules (Dan, 2026-12-13):
//   1. Separate campaigns: US ($20/day) and Tier 1 ($20/day). Zero Geo Tier 2.
//   2. In-Feed ONLY by default (protects retention & organic engagement).
//      Warm YT Viewers + High-Intent Fitness Men ad groups.
//   3. Last-resort In-Stream Rescue ONLY if a spotlight video is >= 48h old AND < 500 views.
//   4. Hard stop at 1,200 live public YouTube views (auto-pauses and rotates to next newest).
//   5. 48-hour closed-loop CPV pacing ladder (target 25 views/hr; 72h hard SLA):
//      - Baseline CPV: $0.06 Warm, $0.05 Fitness, $0.05 In-Stream Rescue.
//      - If behind pace AND underspending daily pace, bump CPV +$0.01 (cap $0.12 US / $0.10 Tier 1).
//      - Resets CPV back to baseline whenever spotlight switches to a new video.
//   6. Automatic Clickbait / APPROVED_LIMITED / DISAPPROVED self-healing:
//      - Pauses limited/disapproved (or high-CPV stalled) ads and creates a flat tame-copy r2 ad.
//

const VIEW_THRESHOLD = 1200;
const RESCUE_AGE_HOURS = 48;
const RESCUE_MAX_VIEWS = 500;
const SLA_HOURS = 72;
const TARGET_VIEWS_PER_HOUR = 25; // 600 @ 24h, 1,200 @ 48h

const BASE_CPV = {
  warm: 0.06,
  fitness: 0.05,
  rescue: 0.05,
};

const MAX_CPV = {
  us: 0.12,
  tier1: 0.10,
};

const CPV_STEP = 0.01;
const MIN_HOURS_BETWEEN_BUMPS = 6;
const HIGH_CPV_HEAL_MIN_SPEND = 3.0;
const HIGH_CPV_HEAL_THRESHOLD = 0.25;
const DEFAULT_BUSINESS_NAME = 'SixPackAbs.com';
const DEFAULT_LOGO_ASSET_ID = '447257134735'; // sixpackabs-logo-square-google-ads-1200.png (1200x1200)

// Standing rule (Dan 2026-11-18): never advertise GLP-1 / restricted pharma terms in metadata.
const DRUG_RE = /\b(zepbound|ozempic|wegovy|mounjaro|tirzepatide|semaglutide|retatrutide|glp-?1|syringe|needle|vial)\b/i;

function isDrugRestricted(video) {
  return DRUG_RE.test(`${video.title || ''} ${video.description || ''}`);
}

function classifyCampaign(name) {
  const s = String(name || '');
  if (!/\[1\.2K VIEWS\]/i.test(s) || !/\[VIDEO/i.test(s)) return null;
  if (/\[DGEN\]/i.test(s)) return null;
  const geo = /US ONLY/i.test(s) ? 'us' : (/TIER\s*1/i.test(s) ? 'tier1' : null);
  if (!geo) return null;
  const isRescueCampaign = /RESCUE|IN-?STREAM/i.test(s);
  return { geo, isRescueCampaign };
}

function classifyAdGroup(name, isRescueCampaign = false) {
  const s = String(name || '');
  if (isRescueCampaign || /RESCUE|IN-?STREAM/i.test(s)) return 'rescue';
  if (/WARM|VIEWER|SUB/i.test(s)) return 'warm';
  return 'fitness';
}

function expectedViewsAt(ageHours) {
  const h = Math.max(0, Math.min(48, Number(ageHours || 0)));
  return Math.round(h * TARGET_VIEWS_PER_HOUR);
}

function shouldTriggerRescue(viewCount, ageHours) {
  return Number(ageHours) >= RESCUE_AGE_HOURS && Number(viewCount) < RESCUE_MAX_VIEWS;
}

function parseVideoIdFromName(name) {
  const m = String(name || '').match(/yt:([A-Za-z0-9_-]{11})/);
  return m ? m[1] : null;
}

function isAttempt2(name) {
  return /\br2\b/i.test(String(name || ''));
}

function videoAdName(videoId, role, dateStr, title, attempt = 1) {
  const clean = String(title || '')
    .replace(/[|·•]/g, ' ')
    .replace(/\s+/g, ' ')
    .trim()
    .slice(0, 55);
  const tag = attempt > 1 ? ` · r${attempt}` : '';
  return `VV · ${clean} · yt:${videoId} · ${role}${tag} · ${dateStr}`;
}

// Determine which ad groups should receive a new video, which single video is in the spotlight,
// whether In-Stream rescue triggers, whether CPV bids should step up or reset, and whether
// any APPROVED_LIMITED / DISAPPROVED ad needs automatic tame-copy healing.
//
// Input:
//   snapshot: {
//     today: 'YYYY-MM-DD',
//     hourOfDay: 0..23 (local account hour),
//     campaigns: [{ id, name, status, budgetUsd, todaySpendUsd, adGroups: [{ id, name, status, cpvBidUsd, adGroupType }] }],
//     ads: [{ campaignId, adGroupId, adId, name, status, approval, topics: [], videoId, costUsd, views, impressions }]
//   }
//   videos: [{ id, title, description, published, isShort }]   (recent public videos)
//   ytStats: Map<videoId, { viewCount, publishedAt, title }>
//   copyByVideo: Map<videoId, { headlines, longHeadlines, descriptions }>
//   tameCopyByVideo: Map<videoId, { headlines, longHeadlines, descriptions }>
//   state: { lastSpotlightByGeo: { us, tier1 }, lastBumpAtByAdGroup: { [agId]: iso } }
//   now: Date
//   skiplist: { videoIds: [], titlePatterns: [] }
function planVideoViews({
  snapshot,
  videos = [],
  ytStats = new Map(),
  copyByVideo = new Map(),
  tameCopyByVideo = new Map(),
  state = {},
  now = new Date(),
  skiplist = { videoIds: [], titlePatterns: [] },
  startDate = '2026-12-01',
  ytStatsUnavailable = false,
}) {
  const commands = [];
  const needCopy = [];
  const needTameCopy = [];
  const warnings = [];
  const report = {
    spotlight: null,
    rescueActive: false,
    candidates: [],
    slaAlerts: [],
    counts: { create: 0, enable: 0, pause: 0, bidUpdate: 0, heal: 0 },
  };

  const nowMs = now.getTime();
  const todayStr = (snapshot && snapshot.today) || now.toISOString().slice(0, 10);
  const hourOfDay = Number.isFinite(Number(snapshot?.hourOfDay)) ? Number(snapshot.hourOfDay) : 12;
  const startFloorMs = Date.parse(startDate) || 0;

  const skipIds = new Set(skiplist.videoIds || []);
  const skipPats = (skiplist.titlePatterns || []).map(p => new RegExp(p, 'i'));
  const isSkipped = (v) => skipIds.has(v.id) || skipPats.some(re => re.test(v.title || '')) || isDrugRestricted(v);

  // 1. Identify managed Video Views campaigns & ad groups from snapshot
  const managedCampaigns = [];
  const agMeta = new Map();
  for (const c of (snapshot.campaigns || [])) {
    const meta = classifyCampaign(c.name);
    if (!meta) continue;
    const groups = (c.adGroups || []).map(ag => {
      const role = classifyAdGroup(ag.name, meta.isRescueCampaign);
      const item = {
        ...ag,
        campaignId: String(c.id),
        campaignName: c.name,
        geo: meta.geo,
        isRescueCampaign: meta.isRescueCampaign,
        role,
        budgetUsd: Number(c.budgetUsd || 20),
        todaySpendUsd: Number(c.todaySpendUsd || 0),
        cpvBidUsd: Number(ag.cpvBidUsd || 0),
      };
      agMeta.set(String(ag.id), item);
      return item;
    });
    managedCampaigns.push({ ...c, ...meta, adGroups: groups });
  }

  if (!managedCampaigns.length) {
    warnings.push('No managed [1.2K VIEWS] [VIDEO ...] campaigns found in Google Ads snapshot.');
    return { commands, needCopy, needTameCopy, warnings, report };
  }

  // 2. Build unified pool of eligible long-form videos (from feed + existing ads)
  const videoMap = new Map();
  for (const v of videos) {
    if (v.isShort) continue;
    if (isSkipped(v)) continue;
    const pubMs = Date.parse(v.published);
    if (Number.isFinite(pubMs) && pubMs < startFloorMs) continue;
    const st = ytStats.get(v.id);
    const viewCount = st ? st.viewCount : null;
    const publishedAt = (st && st.publishedAt) || v.published;
    videoMap.set(v.id, {
      id: v.id,
      title: (st && st.title) || v.title || '',
      description: v.description || '',
      publishedAt,
      pubMs: Date.parse(publishedAt) || 0,
      viewCount,
    });
  }

  // Also include any video already present in the managed campaigns
  const managedAds = [];
  for (const a of (snapshot.ads || [])) {
    const ag = agMeta.get(String(a.adGroupId));
    if (!ag) continue;
    const videoId = a.videoId || parseVideoIdFromName(a.name);
    if (!videoId) continue;
    managedAds.push({ ...a, videoId, ag, isR2: isAttempt2(a.name) });
    if (!videoMap.has(videoId)) {
      const st = ytStats.get(videoId);
      if (st && !isSkipped({ id: videoId, title: st.title || '', description: '' })) {
        videoMap.set(videoId, {
          id: videoId,
          title: st.title || '',
          description: '',
          publishedAt: st.publishedAt,
          pubMs: Date.parse(st.publishedAt) || 0,
          viewCount: st.viewCount,
        });
      }
    }
  }

  // Aggregate Google Ads paid TrueView views per video across all managed Video Views ads.
  // Faster paid-views auto-pause guard (Dan, 2027-01-02): YouTube's public view counter lags
  // Google Ads paid views by 2-4 hours. Using effectiveViews = max(ytPublicViews, paidViews)
  // pauses ads as soon as paid views clear 1,200 instead of overshooting while waiting on YouTube.
  const paidViewsByVideo = new Map();
  for (const a of managedAds) {
    const pv = Number(a.views || 0);
    if (pv > 0) paidViewsByVideo.set(a.videoId, (paidViewsByVideo.get(a.videoId) || 0) + pv);
  }

  // Fail-open guard (2026-12-31): if YouTube live stats could not be fetched (e.g. API
  // quota 403 or transient outage), keep under-1,200 spotlight ads untouched — but STILL
  // pause any ad whose Google Ads paid views have already reached 1,200.
  if (ytStatsUnavailable || ((videoMap.size > 0 || managedAds.length > 0) && ytStats.size === 0)) {
    for (const a of managedAds) {
      const paidViews = paidViewsByVideo.get(a.videoId) || 0;
      if (paidViews >= VIEW_THRESHOLD && a.status === 'ENABLED') {
        commands.push({
          id: `pause-1200-${a.adId}`,
          op: 'pauseAd',
          campaignId: a.campaignId,
          adGroupId: a.adGroupId,
          adId: String(a.adId),
          videoId: a.videoId,
          reason: `paid_views>=${VIEW_THRESHOLD} (paid=${paidViews}, yt=unavailable)`,
        });
        report.counts.pause++;
      }
    }
    warnings.push('YouTube live stats unavailable; keeping under-1,200 Video Views ads untouched (fail-open).');
    return { commands, needCopy, needTameCopy, warnings, report };
  }

  // 3. Determine which videos are under 1,200 views and pick the #1 Newest-First Spotlight
  const hasSpotlightClock = state && Object.prototype.hasOwnProperty.call(state, 'spotlightSinceByVideo');
  const spotlightSinceByVideo = (state && state.spotlightSinceByVideo) || {};
  const rescueForcedIds = new Set((state && state.rescueForcedVideoIds) || []);
  const rescueHoursFor = (videoId, ageHours) => {
    if (!hasSpotlightClock) return ageHours;
    const sinceIso = spotlightSinceByVideo[videoId];
    if (!sinceIso) return 0; // First time entering spotlight — give In-Feed 48h before In-Stream Rescue
    const sinceMs = Date.parse(sinceIso);
    if (!Number.isFinite(sinceMs)) return 0;
    return Math.max(0, +((nowMs - sinceMs) / 3600e3).toFixed(1));
  };

  const under1200 = [];
  for (const v of videoMap.values()) {
    if (v.viewCount == null) {
      warnings.push(`No live YouTube stats for ${v.id} (${v.title})`);
      continue;
    }
    const paidViews = paidViewsByVideo.get(v.id) || 0;
    const effectiveViews = Math.max(v.viewCount, paidViews);
    const ageHours = v.pubMs ? +((nowMs - v.pubMs) / 3600e3).toFixed(1) : 0;
    const rescueHours = rescueHoursFor(v.id, ageHours);
    const entry = {
      videoId: v.id,
      title: v.title,
      viewCount: v.viewCount,
      paidViews,
      effectiveViews,
      ageHours,
      spotlightHours: rescueHours,
      expectedViews: expectedViewsAt(ageHours),
      rescueEligible: shouldTriggerRescue(effectiveViews, rescueHours),
      slaStatus: effectiveViews >= VIEW_THRESHOLD
        ? 'HIT_1200'
        : ageHours >= SLA_HOURS
          ? 'MISSED_72H_SLA'
          : shouldTriggerRescue(effectiveViews, rescueHours)
            ? 'IN_STREAM_RESCUE'
            : effectiveViews >= expectedViewsAt(ageHours) * 0.75
              ? 'ON_PACE'
              : 'BEHIND_PACE',
    };
    report.candidates.push(entry);
    if (entry.slaStatus === 'MISSED_72H_SLA') report.slaAlerts.push(entry);

    if (effectiveViews < VIEW_THRESHOLD) {
      // Skip video only if EVERY existing r2 ad for it is permanently DISAPPROVED
      const vAds = managedAds.filter(a => a.videoId === v.id);
      const r2Ads = vAds.filter(a => a.isR2);
      const permanentlyDead = r2Ads.length > 0 && r2Ads.every(a => a.approval === 'DISAPPROVED');
      if (!permanentlyDead) under1200.push({ ...v, paidViews, effectiveViews, ageHours, rescueHours });
    }
  }

  under1200.sort((a, b) => b.pubMs - a.pubMs);
  const spotlight = under1200[0] || null;
  const spotlightHasRunningRescueAd = spotlight
    ? managedAds.some(a => a.videoId === spotlight.id && a.ag.role === 'rescue' && a.status === 'ENABLED' && a.ag.status === 'ENABLED')
    : false;
  const rescueActive = spotlight
    ? (rescueForcedIds.has(spotlight.id) || spotlightHasRunningRescueAd || shouldTriggerRescue(spotlight.effectiveViews, spotlight.rescueHours))
    : false;
  report.spotlight = spotlight
    ? { videoId: spotlight.id, title: spotlight.title, viewCount: spotlight.viewCount, paidViews: spotlight.paidViews, effectiveViews: spotlight.effectiveViews, ageHours: spotlight.ageHours, spotlightHours: spotlight.rescueHours, rescueActive }
    : null;
  report.rescueActive = rescueActive;

  // 4. Pause every ad for videos >= 1,200 views (YouTube public OR Google Ads paid) OR non-spotlight videos
  const adsByAgAndVideo = new Map();
  for (const a of managedAds) {
    const k = `${a.adGroupId}:${a.videoId}`;
    if (!adsByAgAndVideo.has(k)) adsByAgAndVideo.set(k, []);
    adsByAgAndVideo.get(k).push(a);

    const st = ytStats.get(a.videoId);
    const views = st ? st.viewCount : null;
    const paidViews = paidViewsByVideo.get(a.videoId) || 0;
    const effectiveViews = views != null ? Math.max(views, paidViews) : paidViews;
    if (effectiveViews >= VIEW_THRESHOLD) {
      if (a.status === 'ENABLED') {
        const reason = (views != null && views >= VIEW_THRESHOLD)
          ? `views>=${VIEW_THRESHOLD} (${views})`
          : `paid_views>=${VIEW_THRESHOLD} (paid=${paidViews}, yt=${views == null ? 'n/a' : views})`;
        commands.push({
          id: `pause-1200-${a.adId}`,
          op: 'pauseAd',
          campaignId: a.campaignId,
          adGroupId: a.adGroupId,
          adId: String(a.adId),
          videoId: a.videoId,
          reason,
        });
        report.counts.pause++;
      }
      continue;
    }

    if (!spotlight || a.videoId !== spotlight.id) {
      if (a.status === 'ENABLED') {
        commands.push({
          id: `pause-queue-${a.adId}`,
          op: 'pauseAd',
          campaignId: a.campaignId,
          adGroupId: a.adGroupId,
          adId: String(a.adId),
          videoId: a.videoId,
          reason: 'spotlight_queued',
        });
        report.counts.pause++;
      }
      continue;
    }

    // For the active spotlight video inside a rescue ad group when rescue is NOT active yet: pause it
    if (a.ag.role === 'rescue' && !rescueActive && a.status === 'ENABLED') {
      commands.push({
        id: `pause-rescue-wait-${a.adId}`,
        op: 'pauseAd',
        campaignId: a.campaignId,
        adGroupId: a.adGroupId,
        adId: String(a.adId),
        videoId: a.videoId,
        reason: 'rescue_not_triggered_yet',
      });
      report.counts.pause++;
    }
  }

  // 5. Manage campaign-level In-Feed vs Last-Resort In-Stream Rescue switch (keeps total spend strictly $20 US + $20 Tier 1 = $40/day)
  for (const c of managedCampaigns) {
    if (!spotlight) {
      if (c.isRescueCampaign && c.status === 'ENABLED') {
        commands.push({ id: `pause-camp-idle-${c.id}`, op: 'pauseCampaign', campaignId: String(c.id), reason: 'all_videos_cleared_1200' });
      }
      continue;
    }
    if (c.isRescueCampaign) {
      if (rescueActive && c.status === 'PAUSED') {
        commands.push({ id: `enable-camp-rescue-${c.id}`, op: 'enableCampaign', campaignId: String(c.id), reason: `rescue_48h_under_${RESCUE_MAX_VIEWS}` });
      } else if (!rescueActive && c.status === 'ENABLED') {
        commands.push({ id: `pause-camp-rescue-${c.id}`, op: 'pauseCampaign', campaignId: String(c.id), reason: 'rescue_idle' });
      }
    } else {
      // Primary In-Feed campaign: active normally; paused only while its geo's In-Stream Rescue campaign is active (if one exists)
      const hasRescueCampaignForGeo = managedCampaigns.some(x => x.geo === c.geo && x.isRescueCampaign);
      if (rescueActive && hasRescueCampaignForGeo && c.status === 'ENABLED') {
        commands.push({ id: `pause-camp-infeed-${c.id}`, op: 'pauseCampaign', campaignId: String(c.id), reason: 'handed_off_to_instream_rescue' });
      } else if ((!rescueActive || !hasRescueCampaignForGeo) && c.status === 'PAUSED') {
        commands.push({ id: `enable-camp-infeed-${c.id}`, op: 'enableCampaign', campaignId: String(c.id), reason: 'infeed_primary_active' });
      }
    }
  }

  // 6. Manage the active spotlight video across every managed ad group
  if (spotlight) {
    const needCopySet = new Set();
    const needTameSet = new Set();

    for (const ag of agMeta.values()) {
      const hasRescueCampaignForGeo = managedCampaigns.some(x => x.geo === ag.geo && x.isRescueCampaign);
      const wantActiveHere = ag.role === 'rescue'
        ? rescueActive
        : !(rescueActive && hasRescueCampaignForGeo);

      // Keep rescue ad group / campaign paused when rescue is not active; enabled when active
      if (ag.role === 'rescue') {
        if (rescueActive && ag.status === 'PAUSED') {
          commands.push({
            id: `enable-ag-${ag.id}`,
            op: 'enableAdGroup',
            campaignId: ag.campaignId,
            adGroupId: String(ag.id),
            reason: `rescue_48h_under_${RESCUE_MAX_VIEWS}`,
          });
        } else if (!rescueActive && ag.status === 'ENABLED') {
          commands.push({
            id: `pause-ag-${ag.id}`,
            op: 'pauseAdGroup',
            campaignId: ag.campaignId,
            adGroupId: String(ag.id),
            reason: 'rescue_idle',
          });
        }
      }

      if (!wantActiveHere) continue;

      const existing = adsByAgAndVideo.get(`${ag.id}:${spotlight.id}`) || [];
      const r2 = existing.find(a => a.isR2);
      const r1 = existing.find(a => !a.isR2);

      // Check if r1 needs automatic Clickbait / policy / high-CPV healing
      const r1Cpv = r1 && r1.views > 0 ? r1.costUsd / r1.views : null;
      const r1Broken = r1 && (
        r1.approval === 'DISAPPROVED' ||
        r1.approval === 'APPROVED_LIMITED' ||
        (r1.costUsd >= HIGH_CPV_HEAL_MIN_SPEND && (r1.views === 0 || r1Cpv > HIGH_CPV_HEAL_THRESHOLD))
      );

      if (r1Broken && !r2) {
        if (r1.status === 'ENABLED') {
          commands.push({
            id: `pause-heal-${r1.adId}`,
            op: 'pauseAd',
            campaignId: ag.campaignId,
            adGroupId: String(ag.id),
            adId: String(r1.adId),
            videoId: spotlight.id,
            reason: `policy_or_cpv_heal:${r1.approval || 'HIGH_CPV'}`,
          });
          report.counts.pause++;
        }
        const tameCopy = tameCopyByVideo.get(spotlight.id);
        if (!tameCopy) {
          if (!needTameSet.has(spotlight.id)) {
            needTameSet.add(spotlight.id);
            needTameCopy.push({
              video: spotlight,
              topics: r1.topics || [r1.approval || 'HIGH_CPV'],
            });
          }
        } else {
          commands.push({
            id: `heal-create-${ag.id}-${spotlight.id}`,
            op: 'createVideoAd',
            campaignId: ag.campaignId,
            adGroupId: String(ag.id),
            role: ag.role,
            geo: ag.geo,
            videoId: spotlight.id,
            adName: videoAdName(spotlight.id, `${ag.geo}-${ag.role}`, todayStr, spotlight.title, 2),
            copy: tameCopy,
            status: 'ENABLED',
            reason: 'auto_heal_tame_copy',
          });
          report.counts.heal++;
          report.counts.create++;
        }
        continue;
      }

      const activeCandidate = r2 || r1;
      if (activeCandidate) {
        if (activeCandidate.status !== 'ENABLED' && activeCandidate.approval !== 'DISAPPROVED') {
          commands.push({
            id: `enable-spot-${activeCandidate.adId}`,
            op: 'enableAd',
            campaignId: ag.campaignId,
            adGroupId: String(ag.id),
            adId: String(activeCandidate.adId),
            videoId: spotlight.id,
            reason: ag.role === 'rescue' ? 'spotlight_rescue_48h' : 'spotlight_newest',
          });
          report.counts.enable++;
        }
      } else {
        // Need to create the initial video ad for the spotlight video in this ad group
        const copy = copyByVideo.get(spotlight.id);
        if (!copy) {
          if (!needCopySet.has(spotlight.id)) {
            needCopySet.add(spotlight.id);
            needCopy.push(spotlight);
          }
        } else {
          commands.push({
            id: `create-${ag.id}-${spotlight.id}`,
            op: 'createVideoAd',
            campaignId: ag.campaignId,
            adGroupId: String(ag.id),
            role: ag.role,
            geo: ag.geo,
            videoId: spotlight.id,
            adName: videoAdName(spotlight.id, `${ag.geo}-${ag.role}`, todayStr, spotlight.title, 1),
            copy,
            status: 'ENABLED',
            reason: ag.role === 'rescue' ? 'create_rescue_48h' : 'create_spotlight',
          });
          report.counts.create++;
        }
      }

      // 6. Closed-loop CPV pacing controller (step up if behind & underspending; reset on new spotlight)
      const prevSpot = (state.lastSpotlightByGeo || {})[ag.geo] || null;
      const baseBid = BASE_CPV[ag.role] || 0.05;
      const maxBid = MAX_CPV[ag.geo] || 0.10;
      const currentBid = ag.cpvBidUsd > 0 ? ag.cpvBidUsd : baseBid;

      if (prevSpot && prevSpot !== spotlight.id) {
        if (Math.abs(currentBid - baseBid) >= 0.005) {
          commands.push({
            id: `bid-reset-${ag.id}`,
            op: 'setAdGroupCpv',
            campaignId: ag.campaignId,
            adGroupId: String(ag.id),
            cpvUsd: baseBid,
            previousCpvUsd: currentBid,
            reason: `new_spotlight_reset (${spotlight.id})`,
          });
          report.counts.bidUpdate++;
        }
      } else if (spotlight.ageHours >= 6 && activeCandidate && activeCandidate.approval === 'APPROVED') {
        const expected = expectedViewsAt(spotlight.ageHours);
        const behindViews = spotlight.viewCount < expected * 0.8;
        const dayFraction = Math.max(0.15, Math.min(1, hourOfDay / 24));
        const expectedSpendToday = ag.budgetUsd * dayFraction;
        const underspending = ag.todaySpendUsd < expectedSpendToday * 0.75;
        const lastBumpIso = (state.lastBumpAtByAdGroup || {})[String(ag.id)];
        const hoursSinceBump = lastBumpIso ? (nowMs - Date.parse(lastBumpIso)) / 3600e3 : 999;

        if (behindViews && underspending && hoursSinceBump >= MIN_HOURS_BETWEEN_BUMPS && currentBid < maxBid) {
          const nextBid = Math.min(maxBid, +(currentBid + CPV_STEP).toFixed(2));
          if (nextBid > currentBid) {
            commands.push({
              id: `bid-bump-${ag.id}`,
              op: 'setAdGroupCpv',
              campaignId: ag.campaignId,
              adGroupId: String(ag.id),
              cpvUsd: nextBid,
              previousCpvUsd: currentBid,
              reason: `behind_pace (${spotlight.viewCount}/${expected} views, $${ag.todaySpendUsd.toFixed(2)}/$${expectedSpendToday.toFixed(2)} spend)`,
            });
            report.counts.bidUpdate++;
          }
        }
      }
    }
  } else {
    // No under-1200 videos left — keep rescue ad groups paused
    for (const ag of agMeta.values()) {
      if (ag.role === 'rescue' && ag.status === 'ENABLED') {
        commands.push({
          id: `pause-ag-idle-${ag.id}`,
          op: 'pauseAdGroup',
          campaignId: ag.campaignId,
          adGroupId: String(ag.id),
          reason: 'all_videos_cleared_1200',
        });
      }
    }
  }

  return { commands, needCopy, needTameCopy, warnings, report };
}

function trimWords(text, maxLen) {
  const s = String(text || '').replace(/\s+/g, ' ').trim();
  if (s.length <= maxLen) return s;
  const cut = s.slice(0, maxLen);
  const lastSpace = cut.lastIndexOf(' ');
  const trimmed = (lastSpace > Math.floor(maxLen * 0.6) ? cut.slice(0, lastSpace) : cut).replace(/[,;:\-\s]+$/, '');
  return trimmed;
}

function buildVideoResponsiveAdOp({ cid, cmd, videoAssetRn, logoAssetRn }) {
  const copy = cmd.copy || {};
  const shortHeadline = trimWords((copy.headlines && copy.headlines[0]) || 'Watch Video', 15);
  const longHeadline = trimWords((copy.longHeadlines && copy.longHeadlines[0]) || (copy.headlines && copy.headlines[0]) || 'Practical Fitness Breakdown', 90);
  const description = trimWords((copy.descriptions && copy.descriptions[0]) || 'Practical training and nutrition walkthrough by Daniel Rose.', 70);
  const finalUrl = `https://sixpackabs.com/?utm_source=google&utm_medium=video_ad&utm_campaign=vv-${cmd.geo || 'us'}-${cmd.role || 'infeed'}&utm_content=yt-${cmd.videoId}`;
  const videoResponsiveAd = {
    businessName: { text: DEFAULT_BUSINESS_NAME },
    logoImages: [{ asset: logoAssetRn || `customers/${cid}/assets/${DEFAULT_LOGO_ASSET_ID}` }],
    longHeadlines: [{ text: longHeadline }],
    descriptions: [{ text: description }],
    videos: [{ asset: videoAssetRn }],
  };
  if (cmd.role === 'rescue') {
    videoResponsiveAd.headlines = [{ text: shortHeadline }];
    videoResponsiveAd.callToActions = [{ text: 'Watch now' }];
  }
  return {
    adGroupAdOperation: {
      create: {
        adGroup: `customers/${cid}/adGroups/${cmd.adGroupId}`,
        status: cmd.status === 'PAUSED' ? 'PAUSED' : 'ENABLED',
        ad: {
          name: cmd.adName,
          finalUrls: [finalUrl],
          videoResponsiveAd,
        },
      },
    },
  };
}

async function ensureYouTubeVideoAssetApi(ads, videoId) {
  const rows = await ads.search(
    `SELECT asset.resource_name FROM asset WHERE asset.type = 'YOUTUBE_VIDEO' AND asset.youtube_video_asset.youtube_video_id = '${videoId}'`
  );
  if (rows.length) return rows[0].asset.resourceName;
  const r = await ads.mutate(
    [{ assetOperation: { create: { youtubeVideoAsset: { youtubeVideoId: videoId }, name: `yt ${videoId}` } } }],
    { note: `video-views: video asset for ${videoId}`, reason: 'video-views' }
  );
  return r.results[0];
}

async function createVideoAdViaApi(ads, cmd, { videoAssetCache = new Map() } = {}) {
  const cid = String(ads.CID || '3427170837').replace(/-/g, '');
  let videoAssetRn = videoAssetCache.get(cmd.videoId);
  if (!videoAssetRn) {
    videoAssetRn = await ensureYouTubeVideoAssetApi(ads, cmd.videoId);
    videoAssetCache.set(cmd.videoId, videoAssetRn);
  }
  const op = buildVideoResponsiveAdOp({
    cid,
    cmd,
    videoAssetRn,
    logoAssetRn: `customers/${cid}/assets/${DEFAULT_LOGO_ASSET_ID}`,
  });
  const r = await ads.mutate([op], {
    note: `video-views: create ${cmd.adName}`,
    reason: cmd.reason || 'video-views',
  });
  const rn = (r.results && r.results[0]) || '';
  const adId = rn.includes('~') ? rn.split('~').pop() : rn;
  return { ok: true, adId: String(adId), resourceName: rn };
}

module.exports = {
  planVideoViews,
  buildVideoResponsiveAdOp,
  createVideoAdViaApi,
  classifyCampaign,
  classifyAdGroup,
  expectedViewsAt,
  shouldTriggerRescue,
  videoAdName,
  isDrugRestricted,
  VIEW_THRESHOLD,
  RESCUE_AGE_HOURS,
  RESCUE_MAX_VIEWS,
  SLA_HOURS,
  TARGET_VIEWS_PER_HOUR,
  BASE_CPV,
  MAX_CPV,
  CPV_STEP,
  DEFAULT_BUSINESS_NAME,
  DEFAULT_LOGO_ASSET_ID,
};

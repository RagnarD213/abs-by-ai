#!/usr/bin/env node
'use strict';
//
// Daily 1.2K Video Views Monitor (Dan, 2026-12-13)
// Prints a plain-English + data diagnostic of:
//   1. Recent long-form videos vs the 1,200-view / 72-hour (3 full days) SLA
//   2. Live spend, views, impressions, CTR/view-rate, and CPV per Video Views campaign
//   3. Any APPROVED_LIMITED / DISAPPROVED policy flags
//   4. Action recommendations if any video is behind pace or missed 72h
//
// Usage: node scripts/ads/ytads/daily-monitor.js [--days 10]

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

const ads = require('../api/client.js');
const { fetchVideos } = require('./feed.js');
const vv = require('./video-views.js');

async function fetchYtStats(ids) {
  const uniq = [...new Set(ids.filter(Boolean))];
  const out = new Map();
  if (!uniq.length) return out;
  const tr = await fetch('https://oauth2.googleapis.com/token', {
    method: 'POST',
    body: new URLSearchParams({
      client_id: process.env.GOOGLE_CLIENT_ID || '',
      client_secret: process.env.GOOGLE_CLIENT_SECRET || '',
      refresh_token: process.env.YOUTUBE_REFRESH_TOKEN || '',
      grant_type: 'refresh_token',
    }),
  });
  const tok = await tr.json();
  if (!tok.access_token) throw new Error(`YouTube OAuth failed: ${tok.error || tr.status}`);
  for (let i = 0; i < uniq.length; i += 50) {
    const batch = uniq.slice(i, i + 50);
    const r = await fetch(`https://www.googleapis.com/youtube/v3/videos?part=snippet,statistics&id=${encodeURIComponent(batch.join(','))}`, {
      headers: { Authorization: `Bearer ${tok.access_token}` },
    });
    const d = await r.json();
    for (const item of (d.items || [])) {
      out.set(item.id, {
        viewCount: Number(item.statistics?.viewCount || 0),
        likeCount: Number(item.statistics?.likeCount || 0),
        commentCount: Number(item.statistics?.commentCount || 0),
        publishedAt: item.snippet?.publishedAt || null,
        title: item.snippet?.title || '',
      });
    }
  }
  return out;
}

(async () => {
  const daysIdx = process.argv.indexOf('--days');
  const lookbackDays = daysIdx >= 0 ? Number(process.argv[daysIdx + 1] || 10) : 10;
  const now = new Date();
  const floorMs = now.getTime() - lookbackDays * 86400e3;

  // 1. Recent long-form videos from YouTube feed + live stats
  const feed = await fetchVideos();
  const longForms = feed.filter(v => !v.isShort && Date.parse(v.published) >= floorMs);
  // Ensure the 4 recent tracked videos are always included
  const trackedIds = ['-YVGqBSwpZM', '4a55jDzpPL0', 'JcHZYuqyn0M', 'qvNGMIko6qQ'];
  const allIds = [...new Set([...longForms.map(v => v.id), ...trackedIds])];
  const ytStats = await fetchYtStats(allIds);

  console.log(`=== 1.2K VIDEO VIEWS DAILY MONITOR (${now.toISOString()}) ===\n`);

  console.log('--- RECENT LONG-FORM VIDEOS (SLA: 1,200 views within 72h / 3 full days) ---');
  const sorted = allIds
    .map(id => ({ id, ...(ytStats.get(id) || {}) }))
    .filter(v => v.publishedAt)
    .sort((a, b) => Date.parse(b.publishedAt) - Date.parse(a.publishedAt));

  for (const v of sorted) {
    const ageH = +((now.getTime() - Date.parse(v.publishedAt)) / 3600e3).toFixed(1);
    const status = v.viewCount >= 1200
      ? 'HIT_1200'
      : ageH >= 72
        ? 'MISSED_72H_SLA'
        : vv.shouldTriggerRescue(v.viewCount, ageH)
          ? 'IN_STREAM_RESCUE_DUE'
          : v.viewCount >= vv.expectedViewsAt(ageH) * 0.75
            ? 'ON_PACE'
            : 'BEHIND_PACE';
    console.log(`${status.padEnd(20)} | ${String(v.viewCount).padStart(5)} views | ${String(ageH).padStart(5)}h | likes:${String(v.likeCount).padStart(3)} | ${v.id} | ${v.title}`);
  }

  // 2. Managed VIDEO campaigns & ad groups
  console.log('\n--- VIDEO VIEWS CAMPAIGNS (LAST 7 DAYS) ---');
  const camps = await ads.search(`
    SELECT campaign.id, campaign.name, campaign.status, campaign.bidding_strategy_type,
           campaign_budget.amount_micros
    FROM campaign
    WHERE campaign.advertising_channel_type = 'VIDEO' AND campaign.status != 'REMOVED'
  `);
  const metRows = await ads.search(`
    SELECT campaign.id, segments.date, metrics.cost_micros, metrics.impressions, metrics.clicks, metrics.video_trueview_views
    FROM campaign
    WHERE campaign.advertising_channel_type = 'VIDEO' AND segments.date DURING LAST_7_DAYS
    ORDER BY campaign.id, segments.date
  `);
  const metByCamp = new Map();
  for (const r of metRows) {
    const id = String(r.campaign.id);
    if (!metByCamp.has(id)) metByCamp.set(id, []);
    metByCamp.get(id).push(r);
  }
  for (const r of camps) {
    const c = r.campaign;
    const budget = Number(r.campaignBudget?.amountMicros || 0) / 1e6;
    console.log(`\n${c.id} | ${c.status} | ${c.biddingStrategyType} | $${budget}/d | ${c.name}`);
    const days = metByCamp.get(String(c.id)) || [];
    if (!days.length) console.log('  (no spend/impressions yet)');
    for (const d of days) {
      const cost = Number(d.metrics.costMicros || 0) / 1e6;
      const views = Number(d.metrics.videoTrueviewViews || 0);
      const imp = Number(d.metrics.impressions || 0);
      const cpv = views > 0 ? `$${(cost / views).toFixed(3)}` : '-';
      const vr = imp > 0 ? `${(views / imp * 100).toFixed(2)}%` : '-';
      console.log(`  ${d.segments.date} | $${cost.toFixed(2).padStart(5)} | imp:${String(imp).padStart(6)} | views:${String(views).padStart(4)} | VR:${vr.padStart(6)} | CPV:${cpv}`);
    }
  }

  // 3. Policy flags on active VIDEO + SUBSCRIBERS ads
  console.log('\n--- POLICY FLAGS (VIDEO VIEWS + SUBSCRIBERS) ---');
  const polVideo = await ads.search(`
    SELECT campaign.id, campaign.name, ad_group.name, ad_group_ad.ad.id, ad_group_ad.ad.name,
           ad_group_ad.status, ad_group_ad.policy_summary.approval_status,
           ad_group_ad.policy_summary.policy_topic_entries
    FROM ad_group_ad
    WHERE campaign.advertising_channel_type = 'VIDEO'
      AND ad_group_ad.status = 'ENABLED'
  `);
  const polSubs = await ads.search(`
    SELECT campaign.id, campaign.name, ad_group.name, ad_group_ad.ad.id, ad_group_ad.ad.name,
           ad_group_ad.status, ad_group_ad.policy_summary.approval_status,
           ad_group_ad.policy_summary.policy_topic_entries
    FROM ad_group_ad
    WHERE campaign.id IN (24422704023, 24163535721)
      AND ad_group_ad.status = 'ENABLED'
  `);
  const pol = [...polVideo, ...polSubs];
  const flagged = pol.filter(r => {
    const s = r.adGroupAd.policySummary?.approvalStatus;
    return s && s !== 'APPROVED';
  });
  if (!flagged.length) {
    console.log('None — all enabled Video Views and Subscriber ads are APPROVED.');
  } else {
    for (const r of flagged) {
      const ps = r.adGroupAd.policySummary || {};
      const topics = (ps.policyTopicEntries || []).map(t => t.topic).join(',');
      console.log(`FLAG | ${ps.approvalStatus} (${topics || '-'}) | camp:${r.campaign.id} | ad:${r.adGroupAd.ad.id} | ${r.adGroupAd.ad.name}`);
    }
  }

  process.exit(0);
})().catch(e => { console.error(e); process.exit(1); });

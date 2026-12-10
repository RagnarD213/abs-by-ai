#!/usr/bin/env node
/**
 * Populate all 5 PAUSED v2 draft campaigns with the full initial ad sets (Dan, 2026-12-09):
 *   - Video Views (views-us, views-tier1, views-tier2): all 7 public long-form videos < 1,000 views
 *   - subs-us: Top 3 US lowest-CPA winners + all compliant US ads (published last 30d, < $10 spend)
 *   - subs-tier1: Top 3 Tier 1 lowest-CPA winners + all compliant Tier 1 ads (published last 30d, < $10 spend)
 *
 *   node scripts/ads/api/dgen-engagement-v2-populate.js          # dry run
 *   node scripts/ads/api/dgen-engagement-v2-populate.js --apply  # apply + read back
 */
'use strict';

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

const ads = require('./client.js');
const lint = require('../ytads/lint.js');
const v2 = require('../ytads/v2.js');

const DATE_STR = '2026-12-09';
const IN_FEED_ONLY = { inFeedPreference: true, inStreamPreference: false, shortsPreference: false };
const texts = (arr) => (arr || []).map(x => ({ text: typeof x === 'string' ? x : x.text }));

// Lint-verified fallback copy for the 3 older public long-forms < 1,000 views with no existing Demand Gen ad
const FALLBACK_COPY = {
  ZxsFnsv7mLo: {
    title: 'Home Arm Workout: Shoulders, Biceps & Triceps With Just Dumbbells (Do It With Me)',
    headlines: [
      'Home Arm Workout With Dumbbells',
      'Shoulders, Biceps And Triceps',
      'Dumbbell Arm Workout At Home',
      'Follow Along Home Arm Workout',
      'Build Arms With Just Dumbbells',
    ],
    longHeadlines: [
      'Home Arm Workout: Shoulders, Biceps And Triceps With Just Dumbbells',
      'Follow Along With This Full Dumbbell Arm Workout You Can Do At Home',
      'Train Shoulders, Biceps And Triceps At Home Using Only Dumbbells',
    ],
    descriptions: [
      'Follow along through a complete home dumbbell workout for shoulders, biceps and triceps.',
      'Build strong, defined arms at home with just a pair of dumbbells. Follow-along workout.',
      'No gym needed. Follow this dumbbell routine targeting shoulders, biceps and triceps.',
    ],
  },
  '27vZC4xVkms': {
    title: '3 Minute Total Body Home Workout - Follow Along (No Talking)',
    headlines: [
      '3 Minute Total Body Home Workout',
      'Quick Follow Along Home Workout',
      '3 Minute Full Body Workout',
      'No Talking Follow Along Workout',
      'Fast Total Body Workout At Home',
    ],
    longHeadlines: [
      '3 Minute Total Body Home Workout You Can Follow Along With Right Now',
      'Quick No-Talking Total Body Workout You Can Do At Home In 3 Minutes',
      'Follow Along With This Simple 3 Minute Full Body Home Workout Routine',
    ],
    descriptions: [
      'Follow along with this quick 3 minute total body workout at home with zero talking.',
      'Short on time? Do this fast 3 minute full body home workout anywhere with no equipment.',
      'Press play and follow along for a complete 3 minute total body workout at home.',
    ],
  },
  Sv5wZha_a8c: {
    title: '1 Minute Ab Workout That Hits All 4 Ab Muscle Groups (At Home)',
    headlines: [
      '1 Minute Home Ab Workout',
      'Hit All 4 Ab Muscle Groups',
      '1 Minute At Home Ab Routine',
      'Quick 1 Minute Ab Workout',
      'Train All 4 Ab Areas At Home',
    ],
    longHeadlines: [
      '1 Minute Ab Workout That Targets All 4 Ab Muscle Groups At Home',
      'Follow Along With This Quick 1 Minute At Home Ab Workout Routine',
      'Hit Upper, Lower, Oblique And Deep Abs In One Simple Minute At Home',
    ],
    descriptions: [
      'Train all four ab muscle groups at home with this quick 1 minute follow-along ab routine.',
      'No equipment required. Follow this 1 minute home ab workout hitting all four ab areas.',
      'Short, focused 1 minute home ab routine designed to work every part of your core.',
    ],
  },
};

for (const [id, c] of Object.entries(FALLBACK_COPY)) {
  const res = lint.lintSet(c);
  if (!res.ok) throw new Error(`Fallback copy lint failed for ${id}: ${JSON.stringify(res.failures)}`);
}

// All 7 public long-form videos < 1,000 views
const LONG_UNDER_1000 = [
  { id: 'JcHZYuqyn0M', isShort: false, tier2Status: 'PAUSED' },  // Dec 9 (<48h)
  { id: 'qvNGMIko6qQ', isShort: false, tier2Status: 'ENABLED' }, // Dec 6
  { id: '8DLqQq-ESqk', isShort: false, tier2Status: 'ENABLED' }, // Dec 4
  { id: 'zSovJJbiLhQ', isShort: false, tier2Status: 'ENABLED' }, // Nov 29
  { id: 'ZxsFnsv7mLo', isShort: false, tier2Status: 'ENABLED' }, // Sep 27
  { id: '27vZC4xVkms', isShort: false, tier2Status: 'ENABLED' }, // Sep 6
  { id: 'Sv5wZha_a8c', isShort: false, tier2Status: 'ENABLED' }, // Aug 11
];

// Compliant 30-day (<$10 spend) ads from US (24422704023)
const SUBS_US_ADD = [
  { id: 'quo6qbLR7s4', isShort: true },
  { id: 'BVjnLYY5I64', isShort: true },
  { id: 'AvuD2qMK-HQ', isShort: true },
  { id: '8DLqQq-ESqk', isShort: false },
  { id: 'GNCckwEXLms', isShort: true },
  { id: 'wNtexdMWLhQ', isShort: true },
  { id: 'nUzqSGl-SlE', isShort: true },
  { id: 'mOr_iVjpsV0', isShort: true },
  { id: 'L979tXp6ugk', isShort: true },
  { id: 'wVsyBxoT85M', isShort: true },
];

// Compliant 30-day (<$10 spend) ads from Geo Tier 1 (24163535721)
const SUBS_T1_ADD = [
  { id: 'BVjnLYY5I64', isShort: true },
  { id: 'AvuD2qMK-HQ', isShort: true },
  { id: 'GNCckwEXLms', isShort: true },
  { id: 'wNtexdMWLhQ', isShort: true },
  { id: 'r4D1k4Z3X3w', isShort: true },
  { id: 'JmV98Mg7nrE', isShort: true },
  { id: 'nUzqSGl-SlE', isShort: true },
  { id: 'L979tXp6ugk', isShort: true },
];

const PLAN_BY_KEY = {
  'views-us':    LONG_UNDER_1000.map(x => ({ ...x, status: 'ENABLED' })),
  'views-tier1': LONG_UNDER_1000.map(x => ({ ...x, status: 'ENABLED' })),
  'views-tier2': LONG_UNDER_1000.map(x => ({ ...x, status: x.tier2Status })),
  'subs-us':     SUBS_US_ADD.map(x => ({ ...x, status: 'ENABLED' })),
  'subs-tier1':  SUBS_T1_ADD.map(x => ({ ...x, status: 'ENABLED' })),
};

async function main() {
  const apply = process.argv.includes('--apply');

  // 1. Load all existing YouTube video assets + existing ad copy across the account
  const assetRows = await ads.search(
    `SELECT asset.resource_name, asset.youtube_video_asset.youtube_video_id FROM asset WHERE asset.type = 'YOUTUBE_VIDEO'`
  );
  const assetToYt = new Map();
  const ytToAsset = new Map();
  for (const r of assetRows) {
    const yt = r.asset.youtubeVideoAsset && r.asset.youtubeVideoAsset.youtubeVideoId;
    if (yt) {
      assetToYt.set(r.asset.resourceName, yt);
      if (!ytToAsset.has(yt)) ytToAsset.set(yt, r.asset.resourceName);
    }
  }

  const allWanted = [...new Set(Object.values(PLAN_BY_KEY).flat().map(x => x.id))];
  // Ensure YouTube video assets exist for the 3 older videos if missing
  const missingAssets = allWanted.filter(id => !ytToAsset.has(id));
  if (missingAssets.length) {
    console.log('Missing YouTube video assets:', missingAssets.join(', '));
    const assetOps = missingAssets.map(id => ({
      assetOperation: { create: { youtubeVideoAsset: { youtubeVideoId: id }, name: 'yt ' + id } },
    }));
    await ads.mutate(assetOps, { dryRun: true, note: 'v2-populate: video assets' });
    console.log(`Asset dry-run OK (${assetOps.length})`);
    if (apply) {
      const r = await ads.mutate(assetOps, { note: 'v2-populate: create video assets (Dan 2026-12-09)' });
      missingAssets.forEach((id, idx) => ytToAsset.set(id, r.results[idx]));
      console.log('Created video assets:', r.results);
    } else {
      missingAssets.forEach((id, idx) => ytToAsset.set(id, `customers/${ads.CID}/assets/-${idx + 1}`));
    }
  }

  const adRows = await ads.search(`
    SELECT campaign.id, ad_group_ad.ad.id, ad_group_ad.ad.name,
           ad_group_ad.policy_summary.policy_topic_entries,
           ad_group_ad.ad.demand_gen_video_responsive_ad.videos,
           ad_group_ad.ad.demand_gen_video_responsive_ad.headlines,
           ad_group_ad.ad.demand_gen_video_responsive_ad.long_headlines,
           ad_group_ad.ad.demand_gen_video_responsive_ad.descriptions,
           ad_group_ad.ad.demand_gen_video_responsive_ad.logo_images,
           ad_group_ad.ad.demand_gen_video_responsive_ad.business_name,
           ad_group_ad.ad.demand_gen_video_responsive_ad.call_to_actions
    FROM ad_group_ad
    WHERE ad_group_ad.ad.type = 'DEMAND_GEN_VIDEO_RESPONSIVE_AD'
      AND ad_group_ad.status != 'REMOVED'
    ORDER BY ad_group_ad.ad.id DESC
  `);

  const copyByYt = new Map();
  let defaultBrand = null;
  for (const r of adRows) {
    const ad = r.adGroupAd.ad;
    const d = ad.demandGenVideoResponsiveAd || {};
    if (!defaultBrand && d.businessName && (d.logoImages || []).length) {
      defaultBrand = {
        logoImages: d.logoImages.map(x => ({ asset: x.asset })),
        businessName: { text: d.businessName.text },
        callToActions: (d.callToActions || []).map(x => ({ asset: x.asset })),
      };
    }
    const v0 = (d.videos || [])[0];
    const yt = v0 && assetToYt.get(v0.asset);
    if (!yt || !allWanted.includes(yt)) continue;
    const topics = (r.adGroupAd.policySummary?.policyTopicEntries || []).map(t => t.topic);
    const nonUrlIssues = topics.filter(t => t !== 'ONE_WEBSITE_PER_AD_GROUP').length;
    const score = (nonUrlIssues === 0 ? 10 : 0) + (r.campaign.id === '24422704023' ? 2 : 1);
    const cur = copyByYt.get(yt);
    if (!cur || score > cur.score) {
      const m = (ad.name || '').match(/^AT · (.+?) · yt:/);
      copyByYt.set(yt, {
        score,
        title: m ? m[1] : yt,
        headlines: texts(d.headlines),
        longHeadlines: texts(d.longHeadlines),
        descriptions: texts(d.descriptions),
        logoImages: (d.logoImages || []).map(x => ({ asset: x.asset })),
        businessName: { text: d.businessName.text },
        callToActions: (d.callToActions || []).map(x => ({ asset: x.asset })),
      });
    }
  }
  for (const [id, fb] of Object.entries(FALLBACK_COPY)) {
    if (!copyByYt.has(id)) {
      copyByYt.set(id, {
        title: fb.title,
        headlines: texts(fb.headlines),
        longHeadlines: texts(fb.longHeadlines),
        descriptions: texts(fb.descriptions),
        ...defaultBrand,
      });
    }
  }

  // 2. For each of the 5 target draft campaigns, check existing videos and add missing ones
  const summary = {};
  for (const [key, items] of Object.entries(PLAN_BY_KEY)) {
    const t = v2.TARGETS[key];
    const existingRows = await ads.search(`
      SELECT ad_group_ad.ad.id, ad_group_ad.ad.name, ad_group_ad.status,
             ad_group_ad.ad.demand_gen_video_responsive_ad.videos
      FROM ad_group_ad
      WHERE campaign.id = ${t.campaign} AND ad_group.id = ${t.adGroup} AND ad_group_ad.status != 'REMOVED'
    `);
    const haveYt = new Set();
    for (const r of existingRows) {
      const v0 = (r.adGroupAd.ad.demandGenVideoResponsiveAd?.videos || [])[0];
      const yt = (v0 && assetToYt.get(v0.asset)) || ((r.adGroupAd.ad.name || '').match(/yt:([A-Za-z0-9_-]{11})/) || [])[1];
      if (yt) haveYt.add(yt);
    }

    const ops = [];
    const adding = [];
    for (const item of items) {
      if (haveYt.has(item.id)) continue;
      const c = copyByYt.get(item.id);
      const assetRn = ytToAsset.get(item.id);
      if (!c) throw new Error(`No copy for ${item.id}`);
      if (!assetRn) throw new Error(`No video asset for ${item.id}`);
      const videoObj = { asset: assetRn };
      if (!item.isShort) videoObj.adVideoAssetInfo = { adVideoAssetInventoryPreferences: IN_FEED_ONLY };
      const dgAd = {
        videos: [videoObj],
        headlines: c.headlines,
        longHeadlines: c.longHeadlines,
        descriptions: c.descriptions,
        logoImages: c.logoImages,
        businessName: c.businessName,
      };
      if (c.callToActions && c.callToActions.length) dgAd.callToActions = c.callToActions;
      const adName = `AT · ${c.title} · yt:${item.id} · ${key} · ${DATE_STR}`;
      ops.push({
        adGroupAdOperation: {
          create: {
            adGroup: `customers/${ads.CID}/adGroups/${t.adGroup}`,
            status: item.status,
            ad: {
              name: adName,
              finalUrls: [v2.finalUrlFor(key, item.id)],
              demandGenVideoResponsiveAd: dgAd,
            },
          },
        },
      });
      adding.push(`[${item.status}] ${adName}`);
    }

    console.log(`\n=== ${key} (${t.campaign}): existing=${haveYt.size}, adding=${ops.length} ===`);
    for (const line of adding) console.log('  +', line);
    if (ops.length) {
      if (apply || !missingAssets.some(m => items.some(i => i.id === m))) {
        await ads.mutate(ops, { dryRun: true, note: `v2-populate ${key}` });
        console.log(`  DRY RUN OK (${ops.length} ops)`);
      } else {
        console.log(`  (skipping ad dry-run until new video assets exist in --apply)`);
      }
      if (apply) {
        const res = await ads.mutate(ops, { note: `v2-populate ${key} (Dan 2026-12-09)` });
        console.log(`  APPLIED ${res.results.length} ads`);
      }
    }

    if (apply) {
      const verify = await ads.search(
        `SELECT ad_group_ad.ad.id, ad_group_ad.ad.name, ad_group_ad.status FROM ad_group_ad WHERE campaign.id = ${t.campaign} AND ad_group_ad.status != 'REMOVED' ORDER BY ad_group_ad.ad.id`
      );
      summary[key] = {
        campaignId: t.campaign,
        totalAds: verify.length,
        enabled: verify.filter(r => r.adGroupAd.status === 'ENABLED').length,
        paused: verify.filter(r => r.adGroupAd.status === 'PAUSED').length,
        ads: verify.map(r => ({ id: r.adGroupAd.ad.id, status: r.adGroupAd.status, name: r.adGroupAd.ad.name })),
      };
    }
  }

  if (apply) {
    const out = path.join(__dirname, 'dgen-ads', 'engagement-v2-populated-20261209.result.json');
    fs.writeFileSync(out, JSON.stringify({ at: new Date().toISOString(), summary }, null, 2));
    console.log('\n=== FINAL COUNTS ===');
    for (const [k, s] of Object.entries(summary)) {
      console.log(`  ${k} (${s.campaignId}): ${s.totalAds} total (${s.enabled} ENABLED, ${s.paused} PAUSED)`);
    }
  }
}

main().catch(e => {
  console.error('FAILED:', e.message);
  if (e.body) console.error(JSON.stringify(e.body, null, 2));
  process.exit(1);
});

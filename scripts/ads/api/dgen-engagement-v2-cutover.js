#!/usr/bin/env node
/**
 * Execute Dan's final 5-campaign Engagement V2 cutover (Dan, 2026-12-09):
 *
 *   3 [1K VIEWS] campaigns (Long-Form ONLY, in-feed only, pause at 1,200 YouTube views):
 *     - views-us:    24611435493 (new US, already ENABLED, $25/day) -> rename to [1K VIEWS]
 *     - views-tier1: 24611435691 (new Tier 1, $10/day) -> rename to [1K VIEWS], ENABLE
 *     - views-tier2: 24122099676 (EXISTING Tier 2, $0.05 tCPA) -> rename to [1K VIEWS], set budget $5/day,
 *                    pause old mixed ad group 197884856303, create fresh clean sixpackabs.com in-feed ad group
 *                    with all 7 long-forms < 1,000 views (6 ENABLED, Dec 9 PAUSED until 48h)
 *
 *   2 [SUBSCRIBERS] campaigns (Long-Form + Shorts, Top 3 + $10 / 60-day pruning):
 *     - subs-us:     24422704023 (EXISTING US) -> rename to [SUBSCRIBERS], set budget $10/day,
 *                    pause old mixed ad group 201123318425, create fresh clean sixpackabs.com ad group
 *                    cloned with all 16 ads from draft 24622495432
 *     - subs-tier1:  24163535721 (EXISTING Tier 1) -> rename to [SUBSCRIBERS], set budget $10/day,
 *                    pause old mixed ad group 206274722584, create fresh clean sixpackabs.com ad group
 *                    cloned with all 14 ads from draft 24616142585
 *
 *   Cleanup unused zero-spend drafts created earlier today:
 *     - Remove 24616141421 (unused Tier 2 views draft), 24622495432 (unused US subs draft),
 *       24616142585 (unused Tier 1 subs draft).
 *
 * Usage:
 *   node scripts/ads/api/dgen-engagement-v2-cutover.js           # dry run all mutations
 *   ADS_ALLOW_ENABLE_CAMPAIGN=1 node scripts/ads/api/dgen-engagement-v2-cutover.js --apply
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
const { rn } = ads;

const CAMPS = {
  viewsUs:    { id: '24611435493', name: '[1.2K VIEWS] [DGEN] MU 18-65+ | in-feed | US ONLY | LONG FORM', budget: 25, adGroupId: '202408687363' },
  viewsTier1: { id: '24611435691', name: '[1.2K VIEWS] [DGEN] MU 18-65+ | in-feed | geo tier 1 | LONG FORM', budget: 10, adGroupId: '208402008888' },
  viewsTier2: {
    id: '24122099676', name: '[1.2K VIEWS] [DGEN] [EMERGENCY] MU 18-65+ | in-feed | geo tier 2 | LONG FORM',
    budget: 5, oldGroupId: '197884856303', newGroupName: '[1.2K VIEWS] [DGEN] [EMERGENCY] MU 18-65+, UA | geo tier 2 | LONG FORM',
    targetCpaMicros: '50000', channels: { channelConfig: 'SELECTED_CHANNELS', selectedChannels: { youtubeInFeed: true } },
    cloneAdsFromCampaign: '24616141421', needsGroupGeo: false,
  },
  subsUs: {
    id: '24422704023', name: '[SUBSCRIBERS] [DGEN] MU 18-65+ | in-feed & shorts | US ONLY | ALL CONTENT',
    budget: 10, oldGroupId: '201123318425', newGroupName: '[SUBSCRIBERS] [DGEN] MU 18-65+, UA | US ONLY | ALL CONTENT',
    targetCpaMicros: '7000000', channels: { channelConfig: 'SELECTED_CHANNELS', selectedChannels: { youtubeInFeed: true, youtubeShorts: true } },
    cloneAdsFromCampaign: '24622495432', needsGroupGeo: true,
  },
  subsTier1: {
    id: '24163535721', name: '[SUBSCRIBERS] [DGEN] MU 18-65+ | in-feed & shorts | geo tier 1 | ALL CONTENT',
    budget: 10, oldGroupId: '206274722584', newGroupName: '[SUBSCRIBERS] [DGEN] MU 18-65+, UA | geo tier 1 | ALL CONTENT',
    targetCpaMicros: '7000000', channels: { channelConfig: 'SELECTED_CHANNELS', selectedChannels: { youtubeInFeed: true, youtubeShorts: true } },
    cloneAdsFromCampaign: '24616142585', needsGroupGeo: false,
  },
};

const REMOVE_DRAFTS = ['24616141421', '24622495432', '24616142585'];
const AUDIENCE = `customers/${ads.CID}/audiences/356696681`;
const texts = (arr) => (arr || []).map(x => ({ text: x.text }));
const q = (s) => s.replace(/'/g, "\\'");

async function loadCloneAds(fromCampaignId) {
  const rows = await ads.search(`
    SELECT ad_group_ad.ad.name, ad_group_ad.status, ad_group_ad.ad.final_urls,
           ad_group_ad.ad.demand_gen_video_responsive_ad.videos,
           ad_group_ad.ad.demand_gen_video_responsive_ad.headlines,
           ad_group_ad.ad.demand_gen_video_responsive_ad.long_headlines,
           ad_group_ad.ad.demand_gen_video_responsive_ad.descriptions,
           ad_group_ad.ad.demand_gen_video_responsive_ad.logo_images,
           ad_group_ad.ad.demand_gen_video_responsive_ad.business_name,
           ad_group_ad.ad.demand_gen_video_responsive_ad.call_to_actions
    FROM ad_group_ad
    WHERE campaign.id = ${fromCampaignId} AND ad_group_ad.status != 'REMOVED'
    ORDER BY ad_group_ad.ad.id
  `);
  return rows.map(r => {
    const ad = r.adGroupAd.ad;
    const d = ad.demandGenVideoResponsiveAd;
    const dg = {
      videos: d.videos.map(v => v.adVideoAssetInfo ? { asset: v.asset, adVideoAssetInfo: v.adVideoAssetInfo } : { asset: v.asset }),
      headlines: texts(d.headlines),
      longHeadlines: texts(d.longHeadlines),
      descriptions: texts(d.descriptions),
      logoImages: (d.logoImages || []).map(x => ({ asset: x.asset })),
      businessName: { text: d.businessName.text },
    };
    if ((d.callToActions || []).length) dg.callToActions = d.callToActions.map(x => ({ asset: x.asset }));
    return { name: ad.name, status: r.adGroupAd.status, finalUrls: ad.finalUrls, dg };
  });
}

async function main() {
  const apply = process.argv.includes('--apply');

  // 1. Read budget resource names for the 3 existing campaigns we're adjusting
  const campRows = await ads.search(
    `SELECT campaign.id, campaign.name, campaign.status, campaign_budget.resource_name, campaign_budget.amount_micros FROM campaign WHERE campaign.id IN (${Object.values(CAMPS).map(c => c.id).join(',')})`
  );
  const byId = new Map(campRows.map(r => [r.campaign.id, r]));

  // 2. For each of the 3 reused existing campaigns: pause old mixed ad group + create fresh clean sixpackabs.com ad group + clone ads
  //    (Runs BEFORE removing the 3 drafts so the clone sources are untouched until all ads are created!)
  const newGroupIds = {};
  for (const key of ['viewsTier2', 'subsUs', 'subsTier1']) {
    const cfg = CAMPS[key];
    console.log(`\n=== STEP 1 [${key}] (${cfg.id}): clean ad group + ads from ${cfg.cloneAdsFromCampaign} ===`);
    const existingGroup = await ads.search(
      `SELECT ad_group.id FROM ad_group WHERE campaign.id = ${cfg.id} AND ad_group.name = '${q(cfg.newGroupName)}' AND ad_group.status != 'REMOVED'`
    );
    const cloneAds = await loadCloneAds(cfg.cloneAdsFromCampaign);
    let n = 0;
    const tmp = (kind) => rn.temp(kind, ++n);
    const ops = [];

    // Pause old mixed ad group
    ops.push({ adGroupOperation: { update: { resourceName: rn.adGroup(cfg.oldGroupId), status: 'PAUSED' }, updateMask: 'status' } });

    let groupRn;
    if (existingGroup.length) {
      groupRn = rn.adGroup(existingGroup[0].adGroup.id);
      console.log(`  reuse existing clean ad group ${existingGroup[0].adGroup.id}`);
    } else {
      groupRn = tmp('adGroups');
      ops.push({
        adGroupOperation: {
          create: {
            resourceName: groupRn,
            name: cfg.newGroupName,
            status: 'ENABLED',
            campaign: rn.campaign(cfg.id),
            optimizedTargetingEnabled: false,
            targetCpaMicros: cfg.targetCpaMicros,
            demandGenAdGroupSettings: { channelControls: cfg.channels },
          },
        },
      });
      if (cfg.needsGroupGeo) {
        // US campaign 24422704023 is API-built so location + language live at ad-group level
        ops.push({ adGroupCriterionOperation: { create: { adGroup: groupRn, location: { geoTargetConstant: rn.geo(2840) } } } });
        ops.push({ adGroupCriterionOperation: { create: { adGroup: groupRn, language: { languageConstant: 'languageConstants/1000' } } } });
      }
      ops.push({ adGroupCriterionOperation: { create: { adGroup: groupRn, audience: { audience: AUDIENCE } } } });
      for (const a of cloneAds) {
        ops.push({
          adGroupAdOperation: {
            create: {
              adGroup: groupRn,
              status: a.status,
              ad: { name: a.name, finalUrls: a.finalUrls, demandGenVideoResponsiveAd: a.dg },
            },
          },
        });
      }
    }

    console.log(`  pause old group ${cfg.oldGroupId}, create clean group + ${cloneAds.length} ads (${ops.length} ops)`);
    await ads.mutate(ops, { dryRun: true, note: `v2-cutover: ${key}` });
    console.log(`  DRY RUN OK (${ops.length} ops)`);
    if (apply) {
      await ads.mutate(ops, { note: `v2-cutover: clean ad group + ads for ${key} (Dan 2026-12-09)` });
      const [g] = await ads.search(
        `SELECT ad_group.id FROM ad_group WHERE campaign.id = ${cfg.id} AND ad_group.name = '${q(cfg.newGroupName)}' AND ad_group.status = 'ENABLED'`
      );
      newGroupIds[key] = g.adGroup.id;
      console.log(`  APPLIED ${key} -> new clean ad group ${g.adGroup.id}`);
    }
  }

  // 3. Atomically remove the 3 unused $0 drafts FIRST (freeing the exact [SUBSCRIBERS] names),
  //    then rename all 5 campaigns, adjust budgets to $25/$10/$5/$10/$10, and enable views-tier1.
  const campOps = [
    ...REMOVE_DRAFTS.map(id => ({ campaignOperation: { remove: rn.campaign(id) } })),
    // Rename views-us (already ENABLED, $25/day)
    { campaignOperation: { update: { resourceName: rn.campaign(CAMPS.viewsUs.id), name: CAMPS.viewsUs.name }, updateMask: 'name' } },
    // Rename + ENABLE views-tier1 ($10/day)
    { campaignOperation: { update: { resourceName: rn.campaign(CAMPS.viewsTier1.id), name: CAMPS.viewsTier1.name, status: 'ENABLED' }, updateMask: 'name,status' } },
    // Rename views-tier2 + set budget $5/day
    { campaignOperation: { update: { resourceName: rn.campaign(CAMPS.viewsTier2.id), name: CAMPS.viewsTier2.name }, updateMask: 'name' } },
    { campaignBudgetOperation: { update: { resourceName: byId.get(CAMPS.viewsTier2.id).campaignBudget.resourceName, amountMicros: String(CAMPS.viewsTier2.budget * 1e6) }, updateMask: 'amount_micros' } },
    // Rename subs-us + set budget $10/day
    { campaignOperation: { update: { resourceName: rn.campaign(CAMPS.subsUs.id), name: CAMPS.subsUs.name }, updateMask: 'name' } },
    { campaignBudgetOperation: { update: { resourceName: byId.get(CAMPS.subsUs.id).campaignBudget.resourceName, amountMicros: String(CAMPS.subsUs.budget * 1e6) }, updateMask: 'amount_micros' } },
    // Rename subs-tier1 + set budget $10/day
    { campaignOperation: { update: { resourceName: rn.campaign(CAMPS.subsTier1.id), name: CAMPS.subsTier1.name }, updateMask: 'name' } },
    { campaignBudgetOperation: { update: { resourceName: byId.get(CAMPS.subsTier1.id).campaignBudget.resourceName, amountMicros: String(CAMPS.subsTier1.budget * 1e6) }, updateMask: 'amount_micros' } },
    // Rename the ad groups of views-us and views-tier1 to match [1.2K VIEWS]
    { adGroupOperation: { update: { resourceName: rn.adGroup(CAMPS.viewsUs.adGroupId), name: '[1.2K VIEWS] [DGEN] MU 18-65+, UA | US ONLY | LONG FORM' }, updateMask: 'name' } },
    { adGroupOperation: { update: { resourceName: rn.adGroup(CAMPS.viewsTier1.adGroupId), name: '[1.2K VIEWS] [DGEN] MU 18-65+, UA | geo tier 1 | LONG FORM' }, updateMask: 'name' } },
  ];

  console.log('\n=== STEP 2: Remove 3 unused drafts, rename all 5, set budgets, enable views-tier1 ===');
  await ads.mutate(campOps, { dryRun: true, note: 'v2-cutover: campaigns' });
  console.log(`DRY RUN OK (${campOps.length} ops)`);
  if (apply) {
    await ads.mutate(campOps, { note: 'v2-cutover: remove unused drafts, rename, budgets, enable views-tier1 (Dan 2026-12-09)' });
    console.log('APPLIED Step 2');
  }

  // 5. Full read-back verification
  if (apply) {
    const finalTargets = {
      'views-us':    { campaign: CAMPS.viewsUs.id,    adGroup: CAMPS.viewsUs.adGroupId },
      'views-tier1': { campaign: CAMPS.viewsTier1.id, adGroup: CAMPS.viewsTier1.adGroupId },
      'views-tier2': { campaign: CAMPS.viewsTier2.id, adGroup: newGroupIds.viewsTier2 },
      'subs-us':     { campaign: CAMPS.subsUs.id,     adGroup: newGroupIds.subsUs },
      'subs-tier1':  { campaign: CAMPS.subsTier1.id,  adGroup: newGroupIds.subsTier1 },
    };
    const readback = [];
    for (const [key, t] of Object.entries(finalTargets)) {
      const [c] = await ads.search(`SELECT campaign.id, campaign.name, campaign.status, campaign_budget.amount_micros, campaign.bidding_strategy_type FROM campaign WHERE campaign.id = ${t.campaign}`);
      const ags = await ads.search(`SELECT ad_group.id, ad_group.name, ad_group.status FROM ad_group WHERE campaign.id = ${t.campaign} AND ad_group.status != 'REMOVED'`);
      const adList = await ads.search(`SELECT ad_group_ad.ad.id, ad_group_ad.status, ad_group_ad.ad.name FROM ad_group_ad WHERE campaign.id = ${t.campaign} AND ad_group.id = ${t.adGroup} AND ad_group_ad.status != 'REMOVED'`);
      readback.push({
        key,
        campaignId: c.campaign.id,
        name: c.campaign.name,
        status: c.campaign.status,
        budget: Number(c.campaignBudget.amountMicros) / 1e6,
        bidding: c.campaign.biddingStrategyType,
        activeAdGroupId: t.adGroup,
        allAdGroups: ags.map(r => ({ id: r.adGroup.id, status: r.adGroup.status, name: r.adGroup.name })),
        enabledAds: adList.filter(r => r.adGroupAd.status === 'ENABLED').length,
        pausedAds: adList.filter(r => r.adGroupAd.status === 'PAUSED').length,
      });
    }
    const out = path.join(__dirname, 'dgen-ads', 'engagement-v2-cutover-20261209.result.json');
    fs.writeFileSync(out, JSON.stringify({ at: new Date().toISOString(), finalTargets, readback }, null, 2));
    console.log('\n=== FINAL LIVE 5-CAMPAIGN READBACK ===');
    for (const r of readback) {
      console.log(`  ${r.key}: cid=${r.campaignId} ag=${r.activeAdGroupId} ${r.status} $${r.budget}/day (${r.enabledAds} enabled, ${r.pausedAds} paused) | ${r.name}`);
    }
  }
}

main().catch(e => {
  console.error('FAILED:', e.message);
  if (e.body) console.error(JSON.stringify(e.body, null, 2));
  process.exit(1);
});

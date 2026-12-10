#!/usr/bin/env node
/**
 * Build the 5 new PAUSED Demand Gen engagement v2 draft campaigns (Dan, 2026-12-09).
 *
 *   node scripts/ads/api/dgen-engagement-v2-drafts.js            # plan + Google dry run
 *   node scripts/ads/api/dgen-engagement-v2-drafts.js --apply    # build PAUSED, set goals, read back
 *
 * 3 Long-Form "Video Views" campaigns (goal: push every new long-form video to 1,000 YouTube views,
 * then auto-pause; in-feed only; Demand Gen optimized for YouTube channel subscriptions):
 *   - views-us:    $25/day, US ONLY (PRESENCE), Maximize Conversions ($7 ad group tCPA)
 *   - views-tier1: $10/day, Tier 1 (5 countries + 85 excluded, PRESENCE_OR_INTEREST), Max Conv ($7 tCPA)
 *   - views-tier2: $5/day,  Tier 2 (153 countries + 85 excluded, PRESENCE_OR_INTEREST), Target CPA $0.05
 *
 * 2 "Subscriber Acquisition" campaigns (goal: all Shorts + long-forms; keep top 3 lowest cost/sub
 * plus any ad under $10 spend and under 60 days old; in-feed & shorts):
 *   - subs-us:     $10/day, US ONLY (PRESENCE), Maximize Conversions ($7 ad group tCPA)
 *   - subs-tier1:  $10/day, Tier 1 (5 countries + 85 excluded, PRESENCE_OR_INTEREST), Max Conv ($7 tCPA)
 *
 * All 5 campaigns are created PAUSED for Dan's review. Every ad uses https://sixpackabs.com/?utm_...
 * so each ad group has a single clean website domain (zero ONE_WEBSITE_PER_AD_GROUP disapprovals).
 * Idempotent by campaign/ad group/ad name: existing resources are reused, never duplicated.
 */
'use strict';

const fs = require('fs');
const os = require('os');
const path = require('path');

// Load ~/.absbyai-secrets.env if running locally without exported env vars
const envPath = path.join(os.homedir(), '.absbyai-secrets.env');
if (fs.existsSync(envPath)) {
  for (const line of fs.readFileSync(envPath, 'utf8').split('\n')) {
    const m = line.match(/^\s*(?:export\s+)?([A-Z0-9_]+)\s*=\s*(.*)\s*$/);
    if (m && !process.env[m[1]]) process.env[m[1]] = m[2].replace(/^["']|["']$/g, '');
  }
}

const ads = require('./client.js');
const { rn, dg } = ads;

const SRC_US = '24422704023';
const SRC_T1 = '24163535721';
const SRC_T2 = '24122099676';

const GOAL = { category: 'ENGAGEMENT', origin: 'YOUTUBE_HOSTED' }; // YouTube channel subscriptions
const IN_FEED_ONLY = { inFeedPreference: true, inStreamPreference: false, shortsPreference: false };
const DATE_STR = '2026-12-09';

// Long-form videos currently under 1,000 YouTube views:
// - JcHZYuqyn0M (Dec 9, ~9 views, <48h old -> PAUSED in Tier 2 until 48h)
// - qvNGMIko6qQ (Dec 6, ~144 views, >48h old -> ENABLED in Tier 2)
const VIEWS_SEED = [
  { videoId: 'JcHZYuqyn0M', isShort: false, tier2Status: 'PAUSED' },
  { videoId: 'qvNGMIko6qQ', isShort: false, tier2Status: 'ENABLED' },
];

// Subscriber Acquisition seeds: top 3 historical lowest-CPA winners (Oct 7 - Dec 9, >=$10 spend)
// plus the newest compliant videos from the last 3 days (<$10 spend).
const SUBS_US_SEED = [
  { videoId: 'JmV98Mg7nrE', isShort: true,  srcCamp: SRC_US }, // #1 US ($0.41/sub)
  { videoId: 'PqXvo2unfDo', isShort: true,  srcCamp: SRC_US }, // #2 US ($0.42/sub)
  { videoId: 'VXwJVVQqmPU', isShort: false, srcCamp: SRC_US }, // #3 US ($0.46/sub)
  { videoId: 'JcHZYuqyn0M', isShort: false, srcCamp: SRC_US }, // Dec 9 long-form
  { videoId: 'On5vFUoI4vY', isShort: true,  srcCamp: SRC_US }, // Dec 9 Short
  { videoId: 'qvNGMIko6qQ', isShort: false, srcCamp: SRC_US }, // Dec 6 long-form
];

const SUBS_T1_SEED = [
  { videoId: 'bi_fpkW-3eE', isShort: true,  srcCamp: SRC_T1 }, // #1 T1 ($0.23/sub)
  { videoId: 'distZH0Jv2Y', isShort: true,  srcCamp: SRC_T1 }, // #2 T1 ($0.24/sub)
  { videoId: 'xyi-B_5tccw', isShort: true,  srcCamp: SRC_T1 }, // #3 T1 ($0.25/sub)
  { videoId: 'JcHZYuqyn0M', isShort: false, srcCamp: SRC_T1 }, // Dec 9 long-form
  { videoId: 'On5vFUoI4vY', isShort: true,  srcCamp: SRC_T1 }, // Dec 9 Short
  { videoId: 'qvNGMIko6qQ', isShort: false, srcCamp: SRC_T1 }, // Dec 6 long-form
];

const SPECS = [
  {
    key: 'views-us',
    name: '[VIDEO VIEWS] [DGEN] MU 18-65+ | in-feed | US ONLY | LONG FORM',
    groupName: '[VIDEO VIEWS] [DGEN] MU 18-65+, UA | US ONLY | LONG FORM',
    source: SRC_US,
    budget: 25,
    bidding: 'MAXIMIZE_CONVERSIONS',
    adGroupTargetCpaMicros: '7000000',
    geoType: { positiveGeoTargetType: 'PRESENCE' },
    channels: { channelConfig: 'SELECTED_CHANNELS', selectedChannels: { youtubeInFeed: true } },
    seeds: VIEWS_SEED.map(s => ({ ...s, srcCamp: SRC_US, status: 'ENABLED' })),
  },
  {
    key: 'views-tier1',
    name: '[VIDEO VIEWS] [DGEN] MU 18-65+ | in-feed | geo tier 1 | LONG FORM',
    groupName: '[VIDEO VIEWS] [DGEN] MU 18-65+, UA | geo tier 1 | LONG FORM',
    source: SRC_T1,
    budget: 10,
    bidding: 'MAXIMIZE_CONVERSIONS',
    adGroupTargetCpaMicros: '7000000',
    geoType: { positiveGeoTargetType: 'PRESENCE_OR_INTEREST' },
    channels: { channelConfig: 'SELECTED_CHANNELS', selectedChannels: { youtubeInFeed: true } },
    seeds: VIEWS_SEED.map(s => ({ ...s, srcCamp: SRC_T1, status: 'ENABLED' })),
  },
  {
    key: 'views-tier2',
    name: '[VIDEO VIEWS] [DGEN] MU 18-65+ | in-feed | geo tier 2 | LONG FORM',
    groupName: '[VIDEO VIEWS] [DGEN] MU 18-65+, UA | geo tier 2 | LONG FORM',
    source: SRC_T2,
    budget: 5,
    bidding: 'TARGET_CPA',
    campaignTargetCpaMicros: '50000',
    adGroupTargetCpaMicros: '50000',
    geoType: { positiveGeoTargetType: 'PRESENCE_OR_INTEREST' },
    channels: { channelConfig: 'SELECTED_CHANNELS', selectedChannels: { youtubeInFeed: true } },
    seeds: VIEWS_SEED.map(s => ({ ...s, srcCamp: SRC_T2, status: s.tier2Status })),
  },
  {
    key: 'subs-us',
    name: '[SUBSCRIBERS] [DGEN] MU 18-65+ | in-feed & shorts | US ONLY | ALL CONTENT',
    groupName: '[SUBSCRIBERS] [DGEN] MU 18-65+, UA | US ONLY | ALL CONTENT',
    source: SRC_US,
    budget: 10,
    bidding: 'MAXIMIZE_CONVERSIONS',
    adGroupTargetCpaMicros: '7000000',
    geoType: { positiveGeoTargetType: 'PRESENCE' },
    channels: { channelConfig: 'SELECTED_CHANNELS', selectedChannels: { youtubeInFeed: true, youtubeShorts: true } },
    seeds: SUBS_US_SEED.map(s => ({ ...s, status: 'ENABLED' })),
  },
  {
    key: 'subs-tier1',
    name: '[SUBSCRIBERS] [DGEN] MU 18-65+ | in-feed & shorts | geo tier 1 | ALL CONTENT',
    groupName: '[SUBSCRIBERS] [DGEN] MU 18-65+, UA | geo tier 1 | ALL CONTENT',
    source: SRC_T1,
    budget: 10,
    bidding: 'MAXIMIZE_CONVERSIONS',
    adGroupTargetCpaMicros: '7000000',
    geoType: { positiveGeoTargetType: 'PRESENCE_OR_INTEREST' },
    channels: { channelConfig: 'SELECTED_CHANNELS', selectedChannels: { youtubeInFeed: true, youtubeShorts: true } },
    seeds: SUBS_T1_SEED.map(s => ({ ...s, status: 'ENABLED' })),
  },
];

const q = (s) => s.replace(/'/g, "\\'");
const texts = (arr) => (arr || []).map(x => ({ text: x.text }));
const finalUrlFor = (key, videoId) =>
  `https://sixpackabs.com/?utm_source=google&utm_medium=video_ad&utm_campaign=dgen-${key}&utm_content=yt-${videoId}`;

async function loadSourceGeoAndAudience(sourceCid) {
  const [srcGroup] = await ads.search(
    `SELECT ad_group.id FROM ad_group WHERE campaign.id = ${sourceCid} AND ad_group.status = 'ENABLED'`
  );
  const [aud] = await ads.search(
    `SELECT ad_group_criterion.audience.audience FROM ad_group_criterion WHERE ad_group.id = ${srcGroup.adGroup.id} AND ad_group_criterion.type = 'AUDIENCE' AND ad_group_criterion.status = 'ENABLED'`
  );
  const campGeo = await ads.search(
    `SELECT campaign_criterion.type, campaign_criterion.negative, campaign_criterion.location.geo_target_constant, campaign_criterion.language.language_constant FROM campaign_criterion WHERE campaign.id = ${sourceCid} AND campaign_criterion.type IN ('LOCATION','LANGUAGE')`
  );
  const groupGeo = await ads.search(
    `SELECT ad_group_criterion.type, ad_group_criterion.negative, ad_group_criterion.location.geo_target_constant, ad_group_criterion.language.language_constant FROM ad_group_criterion WHERE campaign.id = ${sourceCid} AND ad_group_criterion.type IN ('LOCATION','LANGUAGE') AND ad_group_criterion.status != 'REMOVED' AND ad_group.status = 'ENABLED'`
  );
  const geo = new Map();
  for (const c of [...campGeo.map(r => r.campaignCriterion), ...groupGeo.map(r => r.adGroupCriterion)]) {
    const v = c.location
      ? { location: { geoTargetConstant: c.location.geoTargetConstant } }
      : { language: { languageConstant: c.language.languageConstant } };
    if (c.negative) v.negative = true;
    geo.set(JSON.stringify(v), v);
  }
  return { audience: aud.adGroupCriterion.audience.audience, geoCriteria: [...geo.values()] };
}

async function loadSeedTemplates(videoIds) {
  // Map YouTube video IDs -> existing ad creative (preferring clean/newest from US/Tier1/Tier2)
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
  const want = new Set(videoIds);
  const adRows = await ads.search(`
    SELECT campaign.id, ad_group_ad.ad.id, ad_group_ad.ad.name, ad_group_ad.status,
           ad_group_ad.policy_summary.approval_status,
           ad_group_ad.policy_summary.policy_topic_entries,
           ad_group_ad.ad.demand_gen_video_responsive_ad.videos,
           ad_group_ad.ad.demand_gen_video_responsive_ad.headlines,
           ad_group_ad.ad.demand_gen_video_responsive_ad.long_headlines,
           ad_group_ad.ad.demand_gen_video_responsive_ad.descriptions,
           ad_group_ad.ad.demand_gen_video_responsive_ad.logo_images,
           ad_group_ad.ad.demand_gen_video_responsive_ad.business_name,
           ad_group_ad.ad.demand_gen_video_responsive_ad.call_to_actions
    FROM ad_group_ad
    WHERE campaign.id IN (${SRC_US},${SRC_T1},${SRC_T2})
      AND ad_group_ad.status != 'REMOVED'
      AND ad_group_ad.ad.type = 'DEMAND_GEN_VIDEO_RESPONSIVE_AD'
    ORDER BY ad_group_ad.ad.id DESC
  `);
  const byYt = new Map();
  for (const r of adRows) {
    const ad = r.adGroupAd.ad;
    const d = ad.demandGenVideoResponsiveAd || {};
    const v0 = (d.videos || [])[0];
    const yt = v0 && assetToYt.get(v0.asset);
    if (!yt || !want.has(yt)) continue;
    const topics = (r.adGroupAd.policySummary?.policyTopicEntries || []).map(t => t.topic);
    const hasNonUrlIssue = topics.some(t => t !== 'ONE_WEBSITE_PER_AD_GROUP');
    const score = (hasNonUrlIssue ? 0 : 10) + (r.campaign.id === SRC_US ? 3 : r.campaign.id === SRC_T1 ? 2 : 1);
    const cur = byYt.get(yt);
    if (!cur || score > cur.score) {
      // Extract clean video title from "AT · <Title> · yt:<id> · ..."
      const m = (ad.name || '').match(/^AT · (.+?) · yt:/);
      const title = m ? m[1] : yt;
      byYt.set(yt, {
        score,
        yt,
        title,
        topics,
        videoAsset: v0.asset,
        headlines: texts(d.headlines),
        longHeadlines: texts(d.longHeadlines),
        descriptions: texts(d.descriptions),
        logoImages: (d.logoImages || []).map(x => ({ asset: x.asset })),
        businessName: { text: d.businessName.text },
        callToActions: (d.callToActions || []).map(x => ({ asset: x.asset })),
      });
    }
  }
  return byYt;
}

async function buildOne(spec, sourceCache, seedMap, apply) {
  console.log(`\n==================== ${spec.key.toUpperCase()}: ${spec.name}`);
  if (!sourceCache.has(spec.source)) {
    sourceCache.set(spec.source, await loadSourceGeoAndAudience(spec.source));
  }
  const { audience, geoCriteria } = sourceCache.get(spec.source);
  const posLoc = geoCriteria.filter(c => c.location && !c.negative).length;
  const negLoc = geoCriteria.filter(c => c.location && c.negative).length;
  const langCnt = geoCriteria.filter(c => c.language).length;

  const existing = await ads.search(
    `SELECT campaign.id FROM campaign WHERE campaign.name = '${q(spec.name)}' AND campaign.status != 'REMOVED'`
  );
  let campaignId = existing.length ? existing[0].campaign.id : null;
  const groupByName = {};
  const existingAdNames = new Set();
  if (campaignId) {
    for (const r of await ads.search(`SELECT ad_group.id, ad_group.name FROM ad_group WHERE campaign.id = ${campaignId} AND ad_group.status != 'REMOVED'`)) {
      groupByName[r.adGroup.name] = r.adGroup.id;
    }
    for (const r of await ads.search(`SELECT ad_group_ad.ad.name FROM ad_group_ad WHERE campaign.id = ${campaignId} AND ad_group_ad.status != 'REMOVED'`)) {
      existingAdNames.add(r.adGroupAd.ad.name);
    }
  }

  let n = 0;
  const tmp = (kind) => rn.temp(kind, ++n);
  const ops = [];
  const plan = [];

  let camp;
  if (campaignId) {
    camp = rn.campaign(campaignId);
    plan.push(`reuse campaign ${campaignId}`);
  } else {
    const budget = tmp('campaignBudgets');
    camp = tmp('campaigns');
    ops.push({
      campaignBudgetOperation: {
        create: {
          resourceName: budget,
          name: spec.name,
          amountMicros: String(spec.budget * 1e6),
          deliveryMethod: 'STANDARD',
          explicitlyShared: false,
        },
      },
    });
    const campCreate = {
      resourceName: camp,
      name: spec.name,
      status: 'PAUSED',
      advertisingChannelType: 'DEMAND_GEN',
      campaignBudget: budget,
      geoTargetTypeSetting: spec.geoType,
      containsEuPoliticalAdvertising: 'DOES_NOT_CONTAIN_EU_POLITICAL_ADVERTISING',
    };
    if (spec.bidding === 'TARGET_CPA') {
      campCreate.targetCpa = { targetCpaMicros: spec.campaignTargetCpaMicros };
    } else {
      campCreate.maximizeConversions = {};
    }
    ops.push({ campaignOperation: { create: campCreate } });
    plan.push(
      `create PAUSED campaign, $${spec.budget}/day, ${spec.bidding}${spec.campaignTargetCpaMicros ? ' $' + Number(spec.campaignTargetCpaMicros) / 1e6 : ''}, ${spec.geoType.positiveGeoTargetType}`
    );
  }

  let group = groupByName[spec.groupName] ? rn.adGroup(groupByName[spec.groupName]) : null;
  if (group) {
    plan.push(`reuse ad group ${groupByName[spec.groupName]}`);
  } else {
    group = tmp('adGroups');
    ops.push({
      adGroupOperation: {
        create: {
          resourceName: group,
          name: spec.groupName,
          status: 'ENABLED',
          campaign: camp,
          optimizedTargetingEnabled: false,
          targetCpaMicros: spec.adGroupTargetCpaMicros,
          demandGenAdGroupSettings: { channelControls: spec.channels },
        },
      },
    });
    for (const c of geoCriteria) {
      ops.push({ adGroupCriterionOperation: { create: { adGroup: group, ...c } } });
    }
    ops.push({ adGroupCriterionOperation: { create: { adGroup: group, audience: { audience } } } });
    plan.push(
      `create ad group "${spec.groupName}" ($${Number(spec.adGroupTargetCpaMicros) / 1e6} tCPA, ${posLoc} countries targeted, ${negLoc} excluded, ${langCnt} lang, audience ${audience.split('/').pop()})`
    );
  }

  for (const seed of spec.seeds) {
    const tpl = seedMap.get(seed.videoId);
    if (!tpl) throw new Error(`Missing existing ad template for video ${seed.videoId}`);
    const adName = `AT · ${tpl.title} · yt:${seed.videoId} · ${spec.key} · ${DATE_STR}`;
    if (existingAdNames.has(adName)) {
      plan.push(`skip existing ad "${adName}"`);
      continue;
    }
    const videoObj = { asset: tpl.videoAsset };
    if (!seed.isShort) {
      videoObj.adVideoAssetInfo = { adVideoAssetInventoryPreferences: IN_FEED_ONLY };
    }
    const dgAd = {
      videos: [videoObj],
      headlines: tpl.headlines,
      longHeadlines: tpl.longHeadlines,
      descriptions: tpl.descriptions,
      logoImages: tpl.logoImages,
      businessName: tpl.businessName,
    };
    if (tpl.callToActions.length) dgAd.callToActions = tpl.callToActions;
    ops.push({
      adGroupAdOperation: {
        create: {
          adGroup: group,
          status: seed.status,
          ad: {
            name: adName,
            finalUrls: [finalUrlFor(spec.key, seed.videoId)],
            demandGenVideoResponsiveAd: dgAd,
          },
        },
      },
    });
    plan.push(
      `create ad [${seed.status}] "${adName}" (${seed.isShort ? 'Short' : 'Long-form in-feed only'}; prior topics: ${tpl.topics.join(',') || 'clean'})`
    );
  }

  console.log('PLAN:\n  ' + plan.join('\n  '));
  if (ops.length) {
    await ads.mutate(ops, { dryRun: true, note: `v2-draft ${spec.key}` });
    console.log(`DRY RUN OK (${ops.length} ops validated)`);
    if (!apply) return { key: spec.key, dryRunOk: true, ops: ops.length };
    const res = await ads.mutate(ops, { note: `v2-draft ${spec.key} (Dan 2026-12-09)` });
    console.log(`APPLIED ${res.results.length} ops`);
    if (!campaignId) {
      campaignId = (
        await ads.search(`SELECT campaign.id FROM campaign WHERE campaign.name = '${q(spec.name)}' AND campaign.status != 'REMOVED'`)
      )[0].campaign.id;
    }
  } else if (!apply) {
    console.log('Nothing to create');
    return { key: spec.key, campaignId, nothingToCreate: true };
  }

  // Lock conversion goal to YouTube channel subscriptions ONLY
  const goalQ = `SELECT campaign_conversion_goal.category, campaign_conversion_goal.origin, campaign_conversion_goal.biddable FROM campaign_conversion_goal WHERE campaign.id = ${campaignId}`;
  const goals = (await ads.search(goalQ)).map(r => r.campaignConversionGoal);
  const isWanted = (g) => g.category === GOAL.category && g.origin === GOAL.origin;
  if (!goals.some(isWanted)) throw new Error(`${spec.key}: missing ENGAGEMENT / YOUTUBE_HOSTED goal row`);
  const unwanted = goals.filter(g => !isWanted(g) && g.biddable);
  if (unwanted.length || !goals.find(isWanted).biddable) {
    await ads.mutate(dg.conversionGoals(campaignId, [GOAL], unwanted), { note: `v2-draft ${spec.key} | goals` });
  }

  // Read back and verify
  const [c] = await ads.search(
    `SELECT campaign.id, campaign.name, campaign.status, campaign.bidding_strategy_type, campaign.target_cpa.target_cpa_micros, campaign_budget.amount_micros, campaign.geo_target_type_setting.positive_geo_target_type FROM campaign WHERE campaign.id = ${campaignId}`
  );
  const biddableGoals = (await ads.search(goalQ))
    .filter(r => r.campaignConversionGoal.biddable)
    .map(r => `${r.campaignConversionGoal.category}/${r.campaignConversionGoal.origin}`);
  const groups = await ads.search(
    `SELECT ad_group.id, ad_group.name, ad_group.status, ad_group.target_cpa_micros, ad_group.optimized_targeting_enabled, ad_group.demand_gen_ad_group_settings.channel_controls.selected_channels.youtube_in_feed, ad_group.demand_gen_ad_group_settings.channel_controls.selected_channels.youtube_shorts FROM ad_group WHERE campaign.id = ${campaignId} AND ad_group.status != 'REMOVED'`
  );
  const criteria = await ads.search(
    `SELECT ad_group_criterion.type, ad_group_criterion.negative FROM ad_group_criterion WHERE campaign.id = ${campaignId} AND ad_group_criterion.type IN ('AUDIENCE','LOCATION','LANGUAGE') AND ad_group_criterion.status != 'REMOVED'`
  );
  const adBack = await ads.search(
    `SELECT ad_group_ad.ad.id, ad_group_ad.ad.name, ad_group_ad.status, ad_group_ad.ad.final_urls, ad_group_ad.policy_summary.approval_status FROM ad_group_ad WHERE campaign.id = ${campaignId} AND ad_group_ad.status != 'REMOVED'`
  );

  const summary = {
    key: spec.key,
    campaignId: c.campaign.id,
    name: c.campaign.name,
    status: c.campaign.status,
    budget: Number(c.campaignBudget.amountMicros) / 1e6,
    bidding: c.campaign.biddingStrategyType,
    campaignTargetCpa: c.campaign.targetCpa ? Number(c.campaign.targetCpa.targetCpaMicros) / 1e6 : null,
    geoType: c.campaign.geoTargetTypeSetting.positiveGeoTargetType,
    biddableGoals,
    adGroupId: groups[0]?.adGroup.id,
    adGroupTargetCpa: groups[0] ? Number(groups[0].adGroup.targetCpaMicros) / 1e6 : null,
    channels: groups[0]?.adGroup.demandGenAdGroupSettings?.channelControls?.selectedChannels,
    criteriaCounts: {
      posLocations: criteria.filter(r => r.adGroupCriterion.type === 'LOCATION' && !r.adGroupCriterion.negative).length,
      negLocations: criteria.filter(r => r.adGroupCriterion.type === 'LOCATION' && r.adGroupCriterion.negative).length,
      languages: criteria.filter(r => r.adGroupCriterion.type === 'LANGUAGE').length,
      audiences: criteria.filter(r => r.adGroupCriterion.type === 'AUDIENCE').length,
    },
    ads: adBack.map(r => ({
      id: r.adGroupAd.ad.id,
      status: r.adGroupAd.status,
      name: r.adGroupAd.ad.name,
      url: (r.adGroupAd.ad.finalUrls || [])[0],
    })),
  };
  console.log('READ BACK:', JSON.stringify(summary, null, 2));
  return summary;
}

async function main() {
  const apply = process.argv.includes('--apply');
  const allVideoIds = [...new Set(SPECS.flatMap(s => s.seeds.map(x => x.videoId)))];
  const seedMap = await loadSeedTemplates(allVideoIds);
  const sourceCache = new Map();
  const results = [];
  for (const spec of SPECS) {
    results.push(await buildOne(spec, sourceCache, seedMap, apply));
  }
  if (apply) {
    const out = path.join(__dirname, 'dgen-ads', 'engagement-v2-drafts-20261209.result.json');
    fs.writeFileSync(out, JSON.stringify({ at: new Date().toISOString(), results }, null, 2));
    console.log(`\nSaved read-back receipt: ${path.relative(process.cwd(), out)}`);
  }
}

main().catch(e => {
  console.error('FAILED:', e.message);
  if (e.body) console.error(JSON.stringify(e.body, null, 2));
  process.exit(1);
});

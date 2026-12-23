#!/usr/bin/env node
/**
 * Build the All American Greens Demand Gen acquisition campaign (account 342-717-0837).
 *
 *   node scripts/ads/api/dgen-aag-campaign.js            # plan + Google validateOnly dry run
 *   node scripts/ads/api/dgen-aag-campaign.js --apply    # create PAUSED, attach custom goal, read back
 *
 * Structure (Dan, 2026-12-18):
 *   - $5/day, Maximize Conversions, campaign-specific custom goal: All American Greens Purchase (7948474222) only
 *   - 2 Ad Groups, both Optimized Targeting OFF:
 *       1) Long-Form 16x9 | In-Stream  -> YouTube In-Stream ONLY (RA-39 L04 + RA-55 L08)
 *       2) Shorts 9x16 | Shorts        -> YouTube Shorts ONLY (RA-43 S01 + RA-45 S03)
 *   - No In-Feed, Gmail, Discover, Display; TV screens (CONNECTED_TV) excluded
 *   - Audience: Male + Unknown, 35-65+ & Unknown, DR Supplement VSL Competitors custom segments
 *   - Geo: United States (PRESENCE), excluding 4 Naperville-area IL counties (DuPage, Will, Kane, Kendall)
 *     plus Naperville and 14 adjacent IL cities
 *   - Copy: ultra-conservative, tame-linted (lint.js { tame: true }), zero medical/toxin/weight-loss claims
 */
'use strict';

const fs = require('fs');
const os = require('os');
const path = require('path');
const ads = require('./client.js');
const { lintSet } = require('../ytads/lint.js');
const { rn, GEO, LANG, CID } = ads;

async function mutateCustomAudiences(operations, dryRun = false) {
  const S = { ...process.env };
  try {
    for (const line of fs.readFileSync(path.join(os.homedir(), '.absbyai-secrets.env'), 'utf8').split('\n')) {
      const m = line.match(/^([A-Z0-9_]+)=(.*)$/);
      if (m && !S[m[1]]) S[m[1]] = m[2].replace(/^"|"$/g, '');
    }
  } catch (e) {}
  const tr = await fetch('https://oauth2.googleapis.com/token', {
    method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    body: new URLSearchParams({ client_id: S.GOOGLE_CLIENT_ID, client_secret: S.GOOGLE_CLIENT_SECRET,
      refresh_token: S.GOOGLE_ADS_REFRESH_TOKEN, grant_type: 'refresh_token' }),
  });
  const tj = await tr.json();
  if (!tj.access_token) throw new Error('OAuth refresh failed for customAudiences');
  const h = { Authorization: `Bearer ${tj.access_token}`, 'Content-Type': 'application/json', 'login-customer-id': CID };
  if (S.GOOGLE_ADS_DEVELOPER_TOKEN) h['developer-token'] = S.GOOGLE_ADS_DEVELOPER_TOKEN;
  const r = await fetch(`https://googleads.googleapis.com/${ads.API_VERSION}/customers/${CID}/customAudiences:mutate`, {
    method: 'POST', headers: h, body: JSON.stringify({ operations, validateOnly: !!dryRun }),
  });
  const j = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error('customAudiences:mutate failed: ' + (ads.summarizeError(j) || JSON.stringify(j).slice(0, 400)));
  return (j.results || []).map(x => x.resourceName);
}

const CAMPAIGN_NAME = '[AAG] [DGEN] [PURCHASE] MU 35-65+ | US excl Naperville | DR VSL Competitors';
const BUDGET_DOLLARS = 5;
const BUSINESS_NAME = 'SixPackAbs.com';
const ENTRY_URL = 'https://shop.sixpackabs.com/pages/greens';
const AAG_PURCHASE_ACTION = `customers/${CID}/conversionActions/7948474222`;
const CUSTOM_GOAL_NAME = 'All American Greens | Purchase only';
const LOGO_ASSET_NAME = 'sixpackabs-logo-square-1200.png';
const LOGO_LOCAL_PATH = '/Users/danrrose/.gemini/antigravity/brain/c25eab6e-3f8e-48d3-9587-905c454483a3/scratch/sixpackabs-logo-square-1200.png';

const SEARCH_AUD_NAME = 'custom | search | DR greens & VSL supplement competitors';
const URL_AUD_NAME = 'custom | interest | DR greens & VSL supplement sites';
const AUDIENCE_NAME = 'AAG | MU 35-65+ | DR supplement VSL competitors';

const COMPETITOR_KEYWORDS = [
  'testogreens', 'testo greens', 'testogreens max', 'live anabolic',
  'v shred', 'vshred', 'sculpt nation', 'sculpt nation greens',
  'morning kick', 'chuck norris morning kick', 'roundhouse provisions',
  'field of greens', 'brickhouse nutrition', 'balance of nature',
  'gundry md', 'gundry md bio complete 3', 'umzu',
  'golden hippo supplements', 'super greens supplement', 'greens powder reviews',
];

const COMPETITOR_URLS = [
  'liveanabolic.com', 'vshred.com', 'sculptnation.com', 'roundhouseprovisions.com',
  'brickhousenutrition.com', 'balanceofnature.com', 'gundrymd.com',
  'umzu.com', 'goldenhippo.com', 'activatedyou.com',
];

// 4 Naperville-area Illinois counties + Naperville & 14 adjacent Illinois cities
const EXCLUDED_GEOS = [
  { id: 9057537, label: 'DuPage County, IL' },
  { id: 9057613, label: 'Will County, IL' },
  { id: 9057560, label: 'Kane County, IL' },
  { id: 9057562, label: 'Kendall County, IL' },
  { id: 1016710, label: 'Naperville, IL' },
  { id: 1016280, label: 'Aurora, IL' },
  { id: 1016310, label: 'Bolingbrook, IL' },
  { id: 1016956, label: 'Wheaton, IL' },
  { id: 1016626, label: 'Lisle, IL' },
  { id: 1016971, label: 'Woodridge, IL' },
  { id: 1016774, label: 'Plainfield, IL' },
  { id: 1016934, label: 'Warrenville, IL' },
  { id: 1016818, label: 'Romeoville, IL' },
  { id: 1016418, label: 'Downers Grove, IL' },
  { id: 1016749, label: 'Oswego, IL' },
  { id: 1016949, label: 'West Chicago, IL' },
  { id: 1016964, label: 'Winfield, IL' },
  { id: 1016690, label: 'Montgomery, IL' },
  { id: 1016500, label: 'Glen Ellyn, IL' },
];

const GROUPS = [
  {
    name: 'Long-Form 16x9 | In-Stream',
    channels: { channelConfig: 'SELECTED_CHANNELS', selectedChannels: { youtubeInStream: true } },
    ads: [
      {
        name: 'RA-39 AAG L04 | Gummy Bears vs Greens | 16x9',
        youtubeId: 'ErMLDcSsRNA',
        finalUrl: `${ENTRY_URL}?utm_source=google&utm_medium=video_ad&utm_campaign=aag-l04&utm_content=16x9-r4`,
        headlines: [
          'All American Greens Powder',
          'Gummy Bears vs Greens Powder',
          'Organic Watermelon Greens',
          'Daily Greens From SixPackAbs',
          'Watch Daniel Rose Explain',
        ],
        longHeadlines: [
          'Daniel Rose compares everyday snacks and organic greens powder in this short video.',
          'Learn what is inside All American Greens watermelon powder on SixPackAbs.',
          'Explore our daily organic wheatgrass and spirulina greens drink mix.',
        ],
        descriptions: [
          'Watch Daniel Rose break down ingredients in All American Greens powder.',
          'Crisp watermelon flavored organic greens powder from SixPackAbs.',
          'Visit the official page to read the full ingredient list and details.',
        ],
      },
      {
        name: 'RA-55 AAG L08 | Packaged Soup Labels | 16x9',
        youtubeId: 'HIBHxVe1z9M',
        finalUrl: `${ENTRY_URL}?utm_source=google&utm_medium=video_ad&utm_campaign=aag-l08&utm_content=16x9-r6`,
        headlines: [
          'All American Greens Powder',
          'Check Your Food Labels',
          'Organic Watermelon Greens',
          'Daily Greens From SixPackAbs',
          'Watch Daniel Rose Explain',
        ],
        longHeadlines: [
          'Daniel Rose talks through everyday packaged food ingredients and daily greens.',
          'Learn what is inside All American Greens watermelon powder on SixPackAbs.',
          'Explore our daily organic wheatgrass and spirulina greens drink mix.',
        ],
        descriptions: [
          'Watch Daniel Rose discuss everyday food ingredients and daily nutrition.',
          'Crisp watermelon flavored organic greens powder from SixPackAbs.',
          'Visit the official page to read the full ingredient list and details.',
        ],
      },
    ],
  },
  {
    name: 'Shorts 9x16 | Shorts',
    channels: { channelConfig: 'SELECTED_CHANNELS', selectedChannels: { youtubeShorts: true } },
    ads: [
      {
        name: 'RA-43 AAG S01 | Daily Wellness Trends | 9x16',
        youtubeId: 'RCEutGN_cEk',
        finalUrl: `${ENTRY_URL}?utm_source=google&utm_medium=video_ad&utm_campaign=aag-s01&utm_content=9x16-r7`,
        headlines: [
          'All American Greens Powder',
          'Daily Greens Routine Guide',
          'Organic Watermelon Greens',
          'Daily Greens From SixPackAbs',
          'Watch Daniel Rose Explain',
        ],
        longHeadlines: [
          'Daniel Rose reviews popular daily wellness trends and organic greens powder.',
          'Learn what is inside All American Greens watermelon powder on SixPackAbs.',
          'Explore our daily organic wheatgrass and spirulina greens drink mix.',
        ],
        descriptions: [
          'Watch Daniel Rose compare common wellness routines and daily greens.',
          'Crisp watermelon flavored organic greens powder from SixPackAbs.',
          'Visit the official page to read the full ingredient list and details.',
        ],
      },
      {
        name: 'RA-45 AAG S03 | Morning Greens Mix | 9x16',
        youtubeId: 'nfK9A3y_ZWc',
        finalUrl: `${ENTRY_URL}?utm_source=google&utm_medium=video_ad&utm_campaign=aag-s03&utm_content=9x16-r6`,
        headlines: [
          'All American Greens Powder',
          'Morning Greens Drink Mix',
          'Organic Watermelon Greens',
          'Daily Greens From SixPackAbs',
          'Watch Daniel Rose Explain',
        ],
        longHeadlines: [
          'Daniel Rose shares how he mixes All American Greens into his daily routine.',
          'Learn what is inside All American Greens watermelon powder on SixPackAbs.',
          'Explore our daily organic wheatgrass and spirulina greens drink mix.',
        ],
        descriptions: [
          'Watch Daniel Rose introduce All American Greens watermelon drink mix.',
          'Crisp watermelon flavored organic greens powder from SixPackAbs.',
          'Visit the official page to read the full ingredient list and details.',
        ],
      },
    ],
  },
];

const q = (s) => s.replace(/'/g, "\\'");

async function main() {
  const apply = process.argv.includes('--apply');

  // 1. Lint ALL copy under strict tame mode + zero em/en dashes
  for (const g of GROUPS) {
    for (const ad of g.ads) {
      const res = lintSet(ad, { tame: true });
      if (!res.ok) {
        throw new Error(`Copy failed tame lint for ${ad.name}: ${JSON.stringify(res.failures)}`);
      }
      for (const s of [...ad.headlines, ...ad.longHeadlines, ...ad.descriptions]) {
        if (/[\u2014\u2013]/.test(s)) throw new Error(`Em/en dash in ad copy: ${s}`);
      }
    }
  }
  console.log('TAME COPY LINT: ALL 4 ADS PASSED (0 failures)');

  // 2. Discover existing assets, custom audiences, audience, custom goal, campaign
  const existingVideoAssets = await ads.search(`SELECT asset.resource_name, asset.youtube_video_asset.youtube_video_id FROM asset WHERE asset.type = 'YOUTUBE_VIDEO'`);
  const videoAssetByYt = Object.fromEntries(existingVideoAssets.map(r => [r.asset.youtubeVideoAsset.youtubeVideoId, r.asset.resourceName]));

  const existingImgs = await ads.search(`SELECT asset.resource_name, asset.name FROM asset WHERE asset.type = 'IMAGE' AND asset.name = '${q(LOGO_ASSET_NAME)}'`);
  let logoAssetRn = existingImgs.length ? existingImgs[0].asset.resourceName : null;

  const existingCtas = await ads.search(`SELECT asset.resource_name, asset.call_to_action_asset.call_to_action FROM asset WHERE asset.type = 'CALL_TO_ACTION'`);
  let ctaAssetRn = (existingCtas.find(r => r.asset.callToActionAsset.callToAction === 'LEARN_MORE') || {}).asset?.resourceName || null;

  const existingCustomAuds = await ads.search(`SELECT custom_audience.resource_name, custom_audience.name FROM custom_audience WHERE custom_audience.status != 'REMOVED'`);
  const customAudByName = Object.fromEntries(existingCustomAuds.map(r => [r.customAudience.name, r.customAudience.resourceName]));

  const existingAuds = await ads.search(`SELECT audience.resource_name, audience.name FROM audience WHERE audience.status != 'REMOVED'`);
  const audByName = Object.fromEntries(existingAuds.map(r => [r.audience.name, r.audience.resourceName]));

  const existingGoals = await ads.search(`SELECT custom_conversion_goal.resource_name, custom_conversion_goal.name FROM custom_conversion_goal WHERE custom_conversion_goal.status != 'REMOVED'`);
  let customGoalRn = (existingGoals.find(r => r.customConversionGoal.name === CUSTOM_GOAL_NAME) || {}).customConversionGoal?.resourceName || null;

  const existingCamps = await ads.search(`SELECT campaign.id, campaign.name, campaign.status FROM campaign WHERE campaign.name = '${q(CAMPAIGN_NAME)}' AND campaign.status != 'REMOVED'`);
  let campaignId = existingCamps.length ? existingCamps[0].campaign.id : null;

  // Phase 1: Prerequisites (Assets, Custom Audiences, Custom Conversion Goal)
  // Creating these standalone or in one atomic batch before Audience/Campaign
  const prepOps = [];
  const prepPlan = [];
  let t = 0;
  const tmp = (kind) => rn.temp(kind, ++t);

  if (!logoAssetRn) {
    const imgBytes = fs.readFileSync(LOGO_LOCAL_PATH).toString('base64');
    prepOps.push({
      assetOperation: {
        create: {
          name: LOGO_ASSET_NAME,
          type: 'IMAGE',
          imageAsset: { data: imgBytes },
        },
      },
    });
    prepPlan.push(`upload square logo image asset "${LOGO_ASSET_NAME}"`);
  }
  if (!ctaAssetRn) {
    prepOps.push({
      assetOperation: {
        create: {
          name: 'CTA Learn More',
          type: 'CALL_TO_ACTION',
          callToActionAsset: { callToAction: 'LEARN_MORE' },
        },
      },
    });
    prepPlan.push('create CALL_TO_ACTION asset LEARN_MORE');
  }
  for (const g of GROUPS) {
    for (const ad of g.ads) {
      if (!videoAssetByYt[ad.youtubeId]) {
        prepOps.push({
          assetOperation: {
            create: {
              name: ad.name,
              type: 'YOUTUBE_VIDEO',
              youtubeVideoAsset: { youtubeVideoId: ad.youtubeId },
            },
          },
        });
        prepPlan.push(`create YOUTUBE_VIDEO asset for ${ad.youtubeId} (${ad.name})`);
      }
    }
  }
  const customAudOps = [];
  if (!customAudByName[SEARCH_AUD_NAME]) {
    customAudOps.push({
      create: {
        name: SEARCH_AUD_NAME,
        type: 'SEARCH',
        description: 'Direct-response greens and supplement VSL competitor search terms',
        members: COMPETITOR_KEYWORDS.map(keyword => ({ memberType: 'KEYWORD', keyword })),
      },
    });
    prepPlan.push(`create custom audience "${SEARCH_AUD_NAME}" (${COMPETITOR_KEYWORDS.length} keywords)`);
  }
  if (!customAudByName[URL_AUD_NAME]) {
    customAudOps.push({
      create: {
        name: URL_AUD_NAME,
        type: 'AUTO',
        description: 'Direct-response greens and supplement VSL competitor domains',
        members: COMPETITOR_URLS.map(url => ({ memberType: 'URL', url })),
      },
    });
    prepPlan.push(`create custom audience "${URL_AUD_NAME}" (${COMPETITOR_URLS.length} URLs)`);
  }
  if (!customGoalRn) {
    prepOps.push({
      customConversionGoalOperation: {
        create: {
          name: CUSTOM_GOAL_NAME,
          conversionActions: [AAG_PURCHASE_ACTION],
          status: 'ENABLED',
        },
      },
    });
    prepPlan.push(`create custom conversion goal "${CUSTOM_GOAL_NAME}" -> All American Greens Purchase (7948474222)`);
  }

  console.log('PREP PLAN:\n  ' + (prepPlan.length ? prepPlan.join('\n  ') : '(all prerequisites already exist)'));
  if (customAudOps.length) {
    await mutateCustomAudiences(customAudOps, true);
    console.log(`Custom audiences dry-run OK (${customAudOps.length} ops)`);
    if (apply) {
      const caRes = await mutateCustomAudiences(customAudOps, false);
      console.log('Custom audiences APPLIED:', caRes);
      const ca2 = await ads.search(`SELECT custom_audience.resource_name, custom_audience.name FROM custom_audience WHERE custom_audience.status != 'REMOVED'`);
      for (const r of ca2) customAudByName[r.customAudience.name] = r.customAudience.resourceName;
    }
  }
  if (prepOps.length) {
    await ads.mutate(prepOps, { dryRun: true, note: 'dgen-aag-campaign prep dry-run' });
    console.log(`Prep dry-run OK (${prepOps.length} ops)`);
    if (apply) {
      const prepRes = await ads.mutate(prepOps, { note: 'dgen-aag-campaign prep' });
      console.log(`Prep APPLIED (${prepRes.results.length} ops)`);
      // Refresh lookups after apply
      const imgs2 = await ads.search(`SELECT asset.resource_name FROM asset WHERE asset.type = 'IMAGE' AND asset.name = '${q(LOGO_ASSET_NAME)}'`);
      logoAssetRn = imgs2[0].asset.resourceName;
      const ctas2 = await ads.search(`SELECT asset.resource_name, asset.call_to_action_asset.call_to_action FROM asset WHERE asset.type = 'CALL_TO_ACTION'`);
      ctaAssetRn = ctas2.find(r => r.asset.callToActionAsset.callToAction === 'LEARN_MORE').asset.resourceName;
      const vids2 = await ads.search(`SELECT asset.resource_name, asset.youtube_video_asset.youtube_video_id FROM asset WHERE asset.type = 'YOUTUBE_VIDEO'`);
      for (const r of vids2) videoAssetByYt[r.asset.youtubeVideoAsset.youtubeVideoId] = r.asset.resourceName;
      const cg2 = await ads.search(`SELECT custom_conversion_goal.resource_name, custom_conversion_goal.name FROM custom_conversion_goal WHERE custom_conversion_goal.status != 'REMOVED'`);
      customGoalRn = cg2.find(r => r.customConversionGoal.name === CUSTOM_GOAL_NAME).customConversionGoal.resourceName;
    }
  }

  // Phase 2: Audience + Campaign + 2 Ad Groups + Geo/Lang/Aud/Device Exclusions + 4 Ads
  const ops = [];
  const plan = [];

  if (!apply && (prepOps.length || customAudOps.length)) {
    // Re-build a single combined dry-run batch with temp resourceNames (using an existing customAudience placeholder only for dry-run shape check)
    const allOps = [];
    let k = 0;
    const tmp2 = (kind) => rn.temp(kind, ++k);
    const lRn = logoAssetRn || tmp2('assets');
    if (!logoAssetRn) {
      allOps.push({ assetOperation: { create: { resourceName: lRn, name: LOGO_ASSET_NAME, type: 'IMAGE', imageAsset: { data: fs.readFileSync(LOGO_LOCAL_PATH).toString('base64') } } } });
    }
    const cRn = ctaAssetRn || tmp2('assets');
    if (!ctaAssetRn) {
      allOps.push({ assetOperation: { create: { resourceName: cRn, name: 'CTA Learn More', type: 'CALL_TO_ACTION', callToActionAsset: { callToAction: 'LEARN_MORE' } } } });
    }
    const vMap = { ...videoAssetByYt };
    for (const g of GROUPS) for (const ad of g.ads) {
      if (!vMap[ad.youtubeId]) {
        const vr = tmp2('assets');
        vMap[ad.youtubeId] = vr;
        allOps.push({ assetOperation: { create: { resourceName: vr, name: ad.name, type: 'YOUTUBE_VIDEO', youtubeVideoAsset: { youtubeVideoId: ad.youtubeId } } } });
      }
    }
    const sCa = customAudByName[SEARCH_AUD_NAME] || existingCustomAuds[0].customAudience.resourceName;
    const uCa = customAudByName[URL_AUD_NAME] || existingCustomAuds[1].customAudience.resourceName;
    const audRn = audByName[AUDIENCE_NAME] || tmp2('audiences');
    if (!audByName[AUDIENCE_NAME]) {
      allOps.push({
        audienceOperation: {
          create: {
            resourceName: audRn,
            name: AUDIENCE_NAME,
            dimensions: [
              { age: { ageRanges: [{ minAge: 35 }], includeUndetermined: true } },
              { gender: { genders: ['MALE'], includeUndetermined: true } },
              { audienceSegments: { segments: [{ customAudience: { customAudience: sCa } }, { customAudience: { customAudience: uCa } }] } },
            ],
          },
        },
      });
    }
    const budRn = tmp2('campaignBudgets');
    const campRn = tmp2('campaigns');
    allOps.push({ campaignBudgetOperation: { create: { resourceName: budRn, name: CAMPAIGN_NAME, amountMicros: String(BUDGET_DOLLARS * 1e6), deliveryMethod: 'STANDARD', explicitlyShared: false } } });
    allOps.push({
      campaignOperation: {
        create: {
          resourceName: campRn,
          name: CAMPAIGN_NAME,
          status: 'PAUSED',
          advertisingChannelType: 'DEMAND_GEN',
          campaignBudget: budRn,
          maximizeConversions: {},
          geoTargetTypeSetting: { positiveGeoTargetType: 'PRESENCE', negativeGeoTargetType: 'PRESENCE' },
          containsEuPoliticalAdvertising: 'DOES_NOT_CONTAIN_EU_POLITICAL_ADVERTISING',
        },
      },
    });
    // Target Mobile, Desktop, and Tablet ONLY (excludes CONNECTED_TV / TV screens)
    for (const dev of ['MOBILE', 'DESKTOP', 'TABLET']) {
      allOps.push({ campaignCriterionOperation: { create: { campaign: campRn, device: { type: dev } } } });
    }
    for (const g of GROUPS) {
      const grpRn = tmp2('adGroups');
      allOps.push({
        adGroupOperation: {
          create: {
            resourceName: grpRn,
            name: g.name,
            status: 'ENABLED',
            campaign: campRn,
            optimizedTargetingEnabled: false,
            demandGenAdGroupSettings: { channelControls: g.channels },
          },
        },
      });
      allOps.push({ adGroupCriterionOperation: { create: { adGroup: grpRn, location: { geoTargetConstant: rn.geo(GEO.US) } } } });
      for (const ex of EXCLUDED_GEOS) {
        allOps.push({ adGroupCriterionOperation: { create: { adGroup: grpRn, negative: true, location: { geoTargetConstant: rn.geo(ex.id) } } } });
      }
      allOps.push({ adGroupCriterionOperation: { create: { adGroup: grpRn, language: { languageConstant: rn.language(LANG.EN) } } } });
      allOps.push({ adGroupCriterionOperation: { create: { adGroup: grpRn, audience: { audience: audRn } } } });
      for (const ad of g.ads) {
        allOps.push({
          adGroupAdOperation: {
            create: {
              adGroup: grpRn,
              status: 'ENABLED',
              ad: {
                name: ad.name,
                finalUrls: [ad.finalUrl],
                demandGenVideoResponsiveAd: {
                  videos: [{ asset: vMap[ad.youtubeId] }],
                  headlines: ad.headlines.map(text => ({ text })),
                  longHeadlines: ad.longHeadlines.map(text => ({ text })),
                  descriptions: ad.descriptions.map(text => ({ text })),
                  logoImages: [{ asset: lRn }],
                  businessName: { text: BUSINESS_NAME },
                  callToActions: [{ asset: cRn }],
                },
              },
            },
          },
        });
      }
    }
    await ads.mutate(allOps, { dryRun: true, note: 'dgen-aag-campaign full dry-run' });
    console.log(`FULL DRY RUN OK (${allOps.length} operations validated by Google, nothing changed). Pass --apply to build.`);
    await ads.close();
    return;
  }

  // --apply path: Audience first (if missing)
  let audienceRn = audByName[AUDIENCE_NAME] || null;
  if (!audienceRn) {
    const audOp = [{
      audienceOperation: {
        create: {
          name: AUDIENCE_NAME,
          dimensions: [
            { age: { ageRanges: [{ minAge: 35 }], includeUndetermined: true } },
            { gender: { genders: ['MALE'], includeUndetermined: true } },
            { audienceSegments: { segments: [
              { customAudience: { customAudience: customAudByName[SEARCH_AUD_NAME] } },
              { customAudience: { customAudience: customAudByName[URL_AUD_NAME] } },
            ] } },
          ],
        },
      },
    }];
    const r = await ads.mutate(audOp, { note: 'dgen-aag-campaign audience' });
    audienceRn = r.results[0];
    console.log('Created Audience:', audienceRn);
  }

  // Campaign + Ad Groups + Criteria + Ads
  const groupByName = {};
  const adNames = new Set();
  if (campaignId) {
    (await ads.search(`SELECT ad_group.id, ad_group.name FROM ad_group WHERE campaign.id = ${campaignId} AND ad_group.status != 'REMOVED'`)).forEach(r => { groupByName[r.adGroup.name] = r.adGroup.id; });
    (await ads.search(`SELECT ad_group_ad.ad.name FROM ad_group_ad WHERE campaign.id = ${campaignId} AND ad_group_ad.status != 'REMOVED'`)).forEach(r => adNames.add(r.adGroupAd.ad.name));
  }

  let campRn;
  if (campaignId) {
    campRn = rn.campaign(campaignId);
    plan.push(`reuse campaign ${campaignId}`);
  } else {
    const budRn = tmp('campaignBudgets');
    campRn = tmp('campaigns');
    ops.push({ campaignBudgetOperation: { create: { resourceName: budRn, name: CAMPAIGN_NAME, amountMicros: String(BUDGET_DOLLARS * 1e6), deliveryMethod: 'STANDARD', explicitlyShared: false } } });
    ops.push({
      campaignOperation: {
        create: {
          resourceName: campRn,
          name: CAMPAIGN_NAME,
          status: 'PAUSED',
          advertisingChannelType: 'DEMAND_GEN',
          campaignBudget: budRn,
          maximizeConversions: {},
          geoTargetTypeSetting: { positiveGeoTargetType: 'PRESENCE', negativeGeoTargetType: 'PRESENCE' },
          containsEuPoliticalAdvertising: 'DOES_NOT_CONTAIN_EU_POLITICAL_ADVERTISING',
        },
      },
    });
    for (const dev of ['MOBILE', 'DESKTOP', 'TABLET']) {
      ops.push({ campaignCriterionOperation: { create: { campaign: campRn, device: { type: dev } } } });
    }
    plan.push(`create campaign "${CAMPAIGN_NAME}" PAUSED, $${BUDGET_DOLLARS}/day, Maximize Conversions, TV screens excluded`);
  }

  for (const g of GROUPS) {
    let grpRn = groupByName[g.name] ? rn.adGroup(groupByName[g.name]) : null;
    if (!grpRn) {
      grpRn = tmp('adGroups');
      ops.push({
        adGroupOperation: {
          create: {
            resourceName: grpRn,
            name: g.name,
            status: 'ENABLED',
            campaign: campRn,
            optimizedTargetingEnabled: false,
            demandGenAdGroupSettings: { channelControls: g.channels },
          },
        },
      });
      ops.push({ adGroupCriterionOperation: { create: { adGroup: grpRn, location: { geoTargetConstant: rn.geo(GEO.US) } } } });
      for (const ex of EXCLUDED_GEOS) {
        ops.push({ adGroupCriterionOperation: { create: { adGroup: grpRn, negative: true, location: { geoTargetConstant: rn.geo(ex.id) } } } });
      }
      ops.push({ adGroupCriterionOperation: { create: { adGroup: grpRn, language: { languageConstant: rn.language(LANG.EN) } } } });
      ops.push({ adGroupCriterionOperation: { create: { adGroup: grpRn, audience: { audience: audienceRn } } } });
      plan.push(`create ad group "${g.name}" (Optimized Targeting OFF, ${JSON.stringify(g.channels.selectedChannels)}, US - ${EXCLUDED_GEOS.length} Naperville exclusions)`);
    }
    for (const ad of g.ads) {
      if (adNames.has(ad.name)) { plan.push(`skip ad "${ad.name}" (exists)`); continue; }
      ops.push({
        adGroupAdOperation: {
          create: {
            adGroup: grpRn,
            status: 'ENABLED',
            ad: {
              name: ad.name,
              finalUrls: [ad.finalUrl],
              demandGenVideoResponsiveAd: {
                videos: [{ asset: videoAssetByYt[ad.youtubeId] }],
                headlines: ad.headlines.map(text => ({ text })),
                longHeadlines: ad.longHeadlines.map(text => ({ text })),
                descriptions: ad.descriptions.map(text => ({ text })),
                logoImages: [{ asset: logoAssetRn }],
                businessName: { text: BUSINESS_NAME },
                callToActions: [{ asset: ctaAssetRn }],
              },
            },
          },
        },
      });
      plan.push(`create ad "${ad.name}" (${ad.youtubeId}) -> ${ad.finalUrl}`);
    }
  }

  console.log('MAIN PLAN:\n  ' + plan.join('\n  '));
  if (ops.length) {
    await ads.mutate(ops, { dryRun: true, note: 'dgen-aag-campaign main dry-run' });
    const res = await ads.mutate(ops, { note: 'dgen-aag-campaign main build (PAUSED)' });
    console.log(`APPLIED ${res.results.length} operations`);
    if (!campaignId) {
      campaignId = (await ads.search(`SELECT campaign.id FROM campaign WHERE campaign.name = '${q(CAMPAIGN_NAME)}' AND campaign.status != 'REMOVED'`))[0].campaign.id;
    }
  }

  // Attach campaign-specific custom conversion goal (All American Greens Purchase 7948474222 only)
  // AND explicitly disable all inherited standard campaign conversion goals so YouTube follow-on views
  // and other account goals never become biddable alongside the custom goal.
  const goalCfgOps = [{
    conversionGoalCampaignConfigOperation: {
      update: {
        resourceName: `customers/${CID}/conversionGoalCampaignConfigs/${campaignId}`,
        goalConfigLevel: 'CAMPAIGN',
        customConversionGoal: customGoalRn,
      },
      updateMask: 'goal_config_level,custom_conversion_goal',
    },
  }];
  const existingCampGoals = await ads.search(`SELECT campaign_conversion_goal.resource_name, campaign_conversion_goal.biddable FROM campaign_conversion_goal WHERE campaign.id = ${campaignId}`);
  for (const r of existingCampGoals) {
    if (r.campaignConversionGoal.biddable) {
      goalCfgOps.push({
        campaignConversionGoalOperation: {
          update: {
            resourceName: r.campaignConversionGoal.resourceName,
            biddable: false,
          },
          updateMask: 'biddable',
        },
      });
    }
  }
  await ads.mutate(goalCfgOps, { note: 'dgen-aag-campaign custom conversion goal (AAG Purchase only, all standard goals non-biddable)' });
  console.log('Attached custom conversion goal and disabled standard goals:', customGoalRn);

  // Full readback
  const back = {
    campaign: await ads.search(`SELECT campaign.id, campaign.name, campaign.status, campaign.bidding_strategy_type, campaign_budget.amount_micros, campaign.geo_target_type_setting.positive_geo_target_type, campaign.geo_target_type_setting.negative_geo_target_type FROM campaign WHERE campaign.id = ${campaignId}`),
    goalConfig: await ads.search(`SELECT conversion_goal_campaign_config.goal_config_level, conversion_goal_campaign_config.custom_conversion_goal FROM conversion_goal_campaign_config WHERE campaign.id = ${campaignId}`),
    campaignCriteria: await ads.search(`SELECT campaign_criterion.type, campaign_criterion.negative, campaign_criterion.device.type FROM campaign_criterion WHERE campaign.id = ${campaignId} AND campaign_criterion.status != 'REMOVED'`),
    groups: await ads.search(`SELECT ad_group.id, ad_group.name, ad_group.status, ad_group.optimized_targeting_enabled, ad_group.demand_gen_ad_group_settings.channel_controls.channel_config, ad_group.demand_gen_ad_group_settings.channel_controls.selected_channels.youtube_in_stream, ad_group.demand_gen_ad_group_settings.channel_controls.selected_channels.youtube_in_feed, ad_group.demand_gen_ad_group_settings.channel_controls.selected_channels.youtube_shorts, ad_group.demand_gen_ad_group_settings.channel_controls.selected_channels.gmail, ad_group.demand_gen_ad_group_settings.channel_controls.selected_channels.discover, ad_group.demand_gen_ad_group_settings.channel_controls.selected_channels.display FROM ad_group WHERE campaign.id = ${campaignId} AND ad_group.status != 'REMOVED'`),
    groupCriteria: await ads.search(`SELECT ad_group.id, ad_group.name, ad_group_criterion.type, ad_group_criterion.negative, ad_group_criterion.location.geo_target_constant, ad_group_criterion.language.language_constant, ad_group_criterion.audience.audience FROM ad_group_criterion WHERE campaign.id = ${campaignId} AND ad_group_criterion.status != 'REMOVED'`),
    ads: await ads.search(`SELECT ad_group.id, ad_group.name, ad_group_ad.ad.id, ad_group_ad.ad.name, ad_group_ad.status, ad_group_ad.ad.final_urls, ad_group_ad.policy_summary.review_status, ad_group_ad.policy_summary.approval_status FROM ad_group_ad WHERE campaign.id = ${campaignId} AND ad_group_ad.status != 'REMOVED'`),
  };

  const outPath = path.join(__dirname, 'dgen-ads', 'aag-campaign.result.json');
  fs.writeFileSync(outPath, JSON.stringify({ at: new Date().toISOString(), campaignId, customGoalRn, audienceRn, logoAssetRn, ctaAssetRn, ...back }, null, 2));
  console.log('\n=== READBACK SUMMARY ===');
  const c = back.campaign[0];
  console.log(`Campaign ${c.campaign.id} | ${c.campaign.status} | ${c.campaign.biddingStrategyType} | $${c.campaignBudget.amountMicros / 1e6}/day | geo ${c.campaign.geoTargetTypeSetting.positiveGeoTargetType}/${c.campaign.geoTargetTypeSetting.negativeGeoTargetType}`);
  console.log('Goal config:', JSON.stringify(back.goalConfig[0]?.conversionGoalCampaignConfig));
  console.log('Campaign criteria (devices):', JSON.stringify(back.campaignCriteria.map(r => r.campaignCriterion)));
  for (const g of back.groups) {
    const cr = back.groupCriteria.filter(x => x.adGroup.id === g.adGroup.id).map(x => x.adGroupCriterion);
    const posLoc = cr.filter(x => x.type === 'LOCATION' && !x.negative).length;
    const negLoc = cr.filter(x => x.type === 'LOCATION' && x.negative).length;
    console.log(`  Group ${g.adGroup.id} "${g.adGroup.name}" | optTarget=${!!g.adGroup.optimizedTargetingEnabled} | channels=${JSON.stringify(g.adGroup.demandGenAdGroupSettings)} | loc=+${posLoc}/-${negLoc}`);
  }
  for (const a of back.ads) {
    console.log(`  Ad ${a.adGroupAd.ad.id} (${a.adGroup.name}) | ${a.adGroupAd.ad.name} | ${a.adGroupAd.policySummary.reviewStatus}/${a.adGroupAd.policySummary.approvalStatus} | ${a.adGroupAd.ad.finalUrls[0]}`);
  }
  console.log('Saved readback to', outPath);
  await ads.close();
}

main().catch(async (e) => { console.error('FAILED:', e.message); await ads.close(); process.exit(1); });

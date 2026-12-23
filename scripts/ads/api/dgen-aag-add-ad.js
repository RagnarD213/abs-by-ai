#!/usr/bin/env node
/**
 * Add a newly finished All American Greens video ad to campaign 24652323751 (account 342-717-0837).
 *
 * Standing rule (Dan, 2026-12-18): every finished All American Greens ad (Unlisted HD + approved thumbnail)
 * is added automatically to the matching ad group in campaign 24652323751:
 *   - 16x9 (long-form) -> ad group 204592528764 ("Long-Form 16x9 | In-Stream", YouTube In-Stream ONLY)
 *   - 9x16 (short-form) -> ad group 202992926797 ("Shorts 9x16 | Shorts", YouTube Shorts ONLY)
 *
 * Usage:
 *   node scripts/ads/api/dgen-aag-add-ad.js --config <path/to/ad.json>           # dry-run (validateOnly)
 *   node scripts/ads/api/dgen-aag-add-ad.js --config <path/to/ad.json> --apply   # create ENABLED ad + read back
 *
 * Config JSON shape:
 *   {
 *     "format": "16x9" | "9x16",
 *     "job": "RA-40",
 *     "code": "l05",
 *     "round": 4,
 *     "name": "RA-40 AAG L05 | Broccoli vs Greens | 16x9",
 *     "youtubeId": "XXXXXXXXXXX",
 *     "cta": "WATCH_NOW" | "START_NOW",   // optional; default START_NOW on /greens-quiz, else WATCH_NOW
 *     "headlines": ["...5 tame lines <= 40 chars..."],
 *     "longHeadlines": ["...3 tame lines <= 90 chars..."],
 *     "descriptions": ["...3 tame lines <= 90 chars..."]
 *   }
 *
 * Enforces strict tame copy linting (scripts/ads/ytads/lint.js with { tame: true }), zero em/en dashes,
 * SixPackAbs.com branding, shop.sixpackabs.com/pages/greens final URL, and leaves campaign budget,
 * status, geo/device exclusions, and Optimized Targeting untouched.
 */
'use strict';

const fs = require('fs');
const ads = require('./client.js');
const { lintSet } = require('../ytads/lint.js');
const { rn, CID } = ads;

const CAMPAIGN_ID = '24652323751';
const GROUPS = {
  '16x9': { id: '204592528764', label: 'Long-Form 16x9 | In-Stream' },
  '9x16': { id: '202992926797', label: 'Shorts 9x16 | Shorts' },
};
const ENTRY_URL = 'https://shop.sixpackabs.com/pages/greens';
const BUSINESS_NAME = 'SixPackAbs.com';
const LOGO_ASSET = `customers/${CID}/assets/449578767152`;
// Button label matches what the ad promises (Dan, 2026-12-23): a video ad says Watch now, a quiz ad says Start now.
const CTA_ASSETS = {
  WATCH_NOW: `customers/${CID}/assets/450017206626`,
  START_NOW: `customers/${CID}/assets/401407635767`,
};

const DEFAULT_HEADLINES = [
  'All American Greens Powder',
  'Organic Watermelon Greens',
  'Daily Greens From SixPackAbs',
  'Watch Daniel Rose Explain',
  'Daily Organic Greens Mix',
];
const DEFAULT_LONG_HEADLINES = [
  'Learn what is inside All American Greens watermelon powder on SixPackAbs.',
  'Explore our daily organic wheatgrass and spirulina greens drink mix.',
  'Watch Daniel Rose walk through the All American Greens ingredient label.',
];
const DEFAULT_DESCRIPTIONS = [
  'Crisp watermelon flavored organic greens powder from SixPackAbs.',
  'Visit the official page to read the full ingredient list and details.',
  'Watch Daniel Rose introduce All American Greens daily drink mix.',
];

function arg(flag) {
  const i = process.argv.indexOf(flag);
  return i >= 0 ? process.argv[i + 1] : null;
}

async function main() {
  const cfgPath = arg('--config');
  if (!cfgPath) throw new Error('Pass --config <path/to/ad.json>');
  const apply = process.argv.includes('--apply');
  const cfg = JSON.parse(fs.readFileSync(cfgPath, 'utf8'));

  const group = GROUPS[cfg.format];
  if (!group) throw new Error('format must be "16x9" or "9x16"');
  if (!cfg.youtubeId || !/^[A-Za-z0-9_-]{11}$/.test(cfg.youtubeId)) throw new Error('Invalid youtubeId');
  if (!cfg.name || !cfg.code || !cfg.round) throw new Error('Config requires name, code, and round');

  const copy = {
    headlines: cfg.headlines || DEFAULT_HEADLINES,
    longHeadlines: cfg.longHeadlines || DEFAULT_LONG_HEADLINES,
    descriptions: cfg.descriptions || DEFAULT_DESCRIPTIONS,
  };
  const lint = lintSet(copy, { tame: true });
  if (!lint.ok) throw new Error('Copy failed strict tame lint: ' + JSON.stringify(lint.failures));
  for (const s of [...copy.headlines, ...copy.longHeadlines, ...copy.descriptions]) {
    if (/[\u2014\u2013]/.test(s)) throw new Error('Em or en dash found in ad copy: ' + s);
  }
  console.log(`TAME COPY LINT: PASS (${cfg.name})`);

  const codeClean = String(cfg.code).toLowerCase().replace(/[^a-z0-9-]/g, '');
  const finalUrl = cfg.finalUrl || `${ENTRY_URL}?utm_source=google&utm_medium=video_ad&utm_campaign=aag-${codeClean}&utm_content=${cfg.format}-r${cfg.round}`;
  if (!finalUrl.startsWith(ENTRY_URL)) throw new Error(`Final URL must stay on ${ENTRY_URL}`);
  const cta = cfg.cta || (new URL(finalUrl).pathname.endsWith('/greens-quiz') ? 'START_NOW' : 'WATCH_NOW');
  if (!CTA_ASSETS[cta]) throw new Error('cta must be "WATCH_NOW" or "START_NOW"');

  // Check if video already has an active ad in this ad group
  const existingAds = await ads.search(`SELECT ad_group_ad.ad.id, ad_group_ad.ad.name, ad_group_ad.ad.demand_gen_video_responsive_ad.videos FROM ad_group_ad WHERE ad_group.id = ${group.id} AND ad_group_ad.status != 'REMOVED'`);
  const existingAssets = await ads.search(`SELECT asset.resource_name, asset.youtube_video_asset.youtube_video_id FROM asset WHERE asset.type = 'YOUTUBE_VIDEO'`);
  const assetByYt = Object.fromEntries(existingAssets.map(r => [r.asset.youtubeVideoAsset.youtubeVideoId, r.asset.resourceName]));
  let videoAssetRn = assetByYt[cfg.youtubeId] || null;

  for (const row of existingAds) {
    const vids = (row.adGroupAd.ad.demandGenVideoResponsiveAd?.videos || []).map(v => v.asset);
    if (row.adGroupAd.ad.name === cfg.name || (videoAssetRn && vids.includes(videoAssetRn))) {
      console.log(`Already present in group ${group.id} (${group.label}): ad ${row.adGroupAd.ad.id} "${row.adGroupAd.ad.name}"`);
      await ads.close();
      return;
    }
  }

  const ops = [];
  if (!videoAssetRn) {
    videoAssetRn = rn.temp('assets', 1);
    ops.push({
      assetOperation: {
        create: {
          resourceName: videoAssetRn,
          name: cfg.name,
          type: 'YOUTUBE_VIDEO',
          youtubeVideoAsset: { youtubeVideoId: cfg.youtubeId },
        },
      },
    });
  }
  ops.push({
    adGroupAdOperation: {
      create: {
        adGroup: rn.adGroup(group.id),
        status: 'ENABLED',
        ad: {
          name: cfg.name,
          finalUrls: [finalUrl],
          demandGenVideoResponsiveAd: {
            videos: [{ asset: videoAssetRn }],
            headlines: copy.headlines.map(text => ({ text })),
            longHeadlines: copy.longHeadlines.map(text => ({ text })),
            descriptions: copy.descriptions.map(text => ({ text })),
            logoImages: [{ asset: LOGO_ASSET }],
            businessName: { text: BUSINESS_NAME },
            callToActions: [{ asset: CTA_ASSETS[cta] }],
          },
        },
      },
    },
  });

  console.log(`PLAN: add "${cfg.name}" (${cfg.youtubeId}) -> group ${group.id} (${group.label}) | button ${cta} | ${finalUrl}`);
  await ads.mutate(ops, { dryRun: true, note: `aag-add-ad dry-run: ${cfg.name}` });
  console.log(`Google dry-run OK (${ops.length} ops validated)`);
  if (!apply) {
    console.log('Pass --apply to create the ad.');
    await ads.close();
    return;
  }

  const res = await ads.mutate(ops, { note: `aag-add-ad: ${cfg.name} -> campaign ${CAMPAIGN_ID} group ${group.id}` });
  console.log('APPLIED:', res.results);
  const back = await ads.search(`SELECT ad_group_ad.ad.id, ad_group_ad.ad.name, ad_group_ad.status, ad_group_ad.policy_summary.review_status, ad_group_ad.policy_summary.approval_status, ad_group_ad.ad.final_urls FROM ad_group_ad WHERE ad_group.id = ${group.id} AND ad_group_ad.status != 'REMOVED'`);
  const created = back.find(r => r.adGroupAd.ad.name === cfg.name);
  console.log('READBACK:', JSON.stringify(created));
  await ads.close();
}

main().catch(async (e) => { console.error('FAILED:', e.message); await ads.close(); process.exit(1); });

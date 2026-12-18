#!/usr/bin/env node
/**
 * Read-only Morning Brief check for All American Greens campaign 24652323751 (account 342-717-0837).
 *
 * Standing rule (Dan, 2026-12-18):
 *   - Campaign 24652323751 is manually managed by Dan (never auto-pause or mutate ads).
 *   - Flag any ENABLED ad with lifetime spend > $200 and 0 purchases so Dan can review it and decide.
 *
 * Output: JSON on stdout with { status, campaignId, thresholdUsd, flagged, activeAds }.
 */
'use strict';

const ads = require('../ads/api/client.js');

const CAMPAIGN_ID = '24652323751';
const OCID = '8444849202';
const THRESHOLD_USD = 200;

async function main() {
  const rows = await ads.search(`
    SELECT ad_group.id, ad_group.name, ad_group_ad.ad.id, ad_group_ad.ad.name, ad_group_ad.status,
           metrics.cost_micros, metrics.clicks, metrics.impressions, metrics.conversions, metrics.conversions_value
    FROM ad_group_ad
    WHERE campaign.id = ${CAMPAIGN_ID}
      AND ad_group.status = 'ENABLED'
      AND ad_group_ad.status = 'ENABLED'
  `);

  const activeAds = rows.map(r => {
    const spend = Math.round((Number(r.metrics?.costMicros || 0) / 1e6) * 100) / 100;
    const conversions = Number(r.metrics?.conversions || 0);
    const convValue = Math.round(Number(r.metrics?.conversionsValue || 0) * 100) / 100;
    const adGroupId = String(r.adGroup.id);
    const adId = String(r.adGroupAd.ad.id);
    return {
      adId,
      adName: r.adGroupAd.ad.name,
      adGroupId,
      adGroupName: r.adGroup.name,
      spendUsd: spend,
      clicks: Number(r.metrics?.clicks || 0),
      impressions: Number(r.metrics?.impressions || 0),
      conversions,
      conversionValueUsd: convValue,
      url: `https://ads.google.com/aw/ads?campaignId=${CAMPAIGN_ID}&adGroupId=${adGroupId}&ocid=${OCID}`,
    };
  });

  const flagged = activeAds.filter(a => a.spendUsd > THRESHOLD_USD && a.conversions === 0);

  console.log(JSON.stringify({
    status: 'ok',
    campaignId: CAMPAIGN_ID,
    thresholdUsd: THRESHOLD_USD,
    manualManagementOnly: true,
    flaggedCount: flagged.length,
    flagged,
    activeAds,
  }, null, 2));
  await ads.close();
}

main().catch(async (e) => {
  console.log(JSON.stringify({ status: 'error', campaignId: CAMPAIGN_ID, reason: e.message }));
  await ads.close();
  process.exitCode = 1;
});

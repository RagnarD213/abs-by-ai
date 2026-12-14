// ======================================================================
// ABS BY AI — 1.2K Video Views Pacing & Self-Healing: the HANDS (Google Ads Script)
// ======================================================================
// Installed in Google Ads account 342-717-0837 (Tools -> Scripts), scheduled HOURLY.
// Manages the real Google Ads Video Views (Target CPV) campaigns because Google's
// REST API returns MUTATE_NOT_ALLOWED on VIDEO campaigns.
//
// Campaigns managed (matched by name containing "[1.2K VIEWS]" and "[VIDEO"):
//   - [1.2K VIEWS] [VIDEO IN-FEED] US ONLY | $20/day
//   - [1.2K VIEWS] [VIDEO IN-FEED] Tier 1 | $20/day
//   - [1.2K VIEWS] [VIDEO RESCUE IN-STREAM] US ONLY | $20/day   (last-resort >=48h & <500 views)
//   - [1.2K VIEWS] [VIDEO RESCUE IN-STREAM] Tier 1 | $20/day    (last-resort >=48h & <500 views)
//
// Canonical source: scripts/ads/ytads/video-views-script.js
// The pasted copy in Google Ads differs ONLY in the KEY line.

var SERVER = 'https://absbyai.com';
var KEY = 'PASTE_YTADS_KEY_HERE'; // = YTADS_KEY on Railway. Never commit a real key.
var SCRIPT_VERSION = 2;
var DEFAULT_BUSINESS_NAME = 'SixPackAbs.com';
var DEFAULT_LOGO_ASSET_ID = 447257134735; // sixpackabs-logo-square-google-ads-1200.png (1200x1200)

function main() {
  var cid = AdsApp.currentAccount().getCustomerId().replace(/-/g, '');
  var snapshot = readVideoSnapshot(cid);
  Logger.log('Video Views snapshot: ' + snapshot.campaigns.length + ' campaign(s), ' + snapshot.ads.length + ' ad(s)');

  var plan = post('/api/ytads/video-views/sync', snapshot);
  if (!plan || !plan.commands) {
    Logger.log('No plan from server: ' + JSON.stringify(plan));
    return;
  }
  Logger.log('Run ' + plan.runId + (plan.dryRun ? ' DRY RUN' : ' LIVE') + ': ' + plan.commands.length + ' command(s). ' + JSON.stringify(plan.summary || {}));

  var results = [];
  if (plan.dryRun) {
    for (var i = 0; i < plan.commands.length; i++) {
      Logger.log('DRY ' + plan.commands[i].op + ' ' + (plan.commands[i].reason || ''));
      results.push({ id: plan.commands[i].id, op: plan.commands[i].op, skipped: true, dryRun: true });
    }
  } else {
    for (var j = 0; j < plan.commands.length; j++) {
      var c = plan.commands[j];
      var r;
      try { r = executeCommand(c); }
      catch (e) { r = { id: c.id, op: c.op, ok: false, error: String(e && e.message || e) }; }
      Logger.log((r.ok ? 'OK   ' : 'FAIL ') + c.op + ' ' + (c.reason || '') + (r.error ? ' — ' + r.error : '') + (r.adId ? ' -> ad ' + r.adId : ''));
      results.push(r);
    }
  }

  var ack = post('/api/ytads/video-views/results', { runId: plan.runId, results: results });
  Logger.log('Results posted: ' + JSON.stringify(ack));
}

// ----------------------------------------------------------------------
// READ (GAQL over VIDEO campaigns)
// ----------------------------------------------------------------------

function readVideoSnapshot(cid) {
  var tz = AdsApp.currentAccount().getTimeZone();
  var now = new Date();
  var today = Utilities.formatDate(now, tz, 'yyyy-MM-dd');
  var hourOfDay = Number(Utilities.formatDate(now, tz, 'H'));

  var campaigns = {};
  var q1 = AdsApp.search(
    "SELECT campaign.id, campaign.name, campaign.status, campaign_budget.amount_micros " +
    "FROM campaign WHERE campaign.advertising_channel_type = 'VIDEO' AND campaign.status != 'REMOVED'"
  );
  while (q1.hasNext()) {
    var r1 = q1.next();
    var id = String(r1.campaign.id);
    campaigns[id] = {
      id: id,
      name: r1.campaign.name || '',
      status: r1.campaign.status,
      budgetUsd: r1.campaignBudget ? Number(r1.campaignBudget.amountMicros || 0) / 1e6 : 20,
      todaySpendUsd: 0,
      adGroups: [],
    };
  }

  // Today's spend per VIDEO campaign
  var qSpend = AdsApp.search(
    "SELECT campaign.id, metrics.cost_micros FROM campaign " +
    "WHERE campaign.advertising_channel_type = 'VIDEO' AND segments.date = '" + today + "'"
  );
  while (qSpend.hasNext()) {
    var rs = qSpend.next();
    var c = campaigns[String(rs.campaign.id)];
    if (c) c.todaySpendUsd += Number(rs.metrics.costMicros || 0) / 1e6;
  }

  // Ad groups + current Target CPV bid
  var q2 = AdsApp.search(
    "SELECT campaign.id, ad_group.id, ad_group.name, ad_group.status, ad_group.type, ad_group.target_cpv_micros, ad_group.cpv_bid_micros " +
    "FROM ad_group WHERE campaign.advertising_channel_type = 'VIDEO' AND ad_group.status != 'REMOVED'"
  );
  while (q2.hasNext()) {
    var r2 = q2.next();
    var camp = campaigns[String(r2.campaign.id)];
    if (!camp) continue;
    var bidMicros = Number(r2.adGroup.targetCpvMicros || r2.adGroup.cpvBidMicros || 0);
    camp.adGroups.push({
      id: String(r2.adGroup.id),
      name: r2.adGroup.name || '',
      status: r2.adGroup.status,
      adGroupType: r2.adGroup.type || '',
      cpvBidUsd: bidMicros / 1e6,
    });
  }

  // YouTube video assets map
  var assets = {};
  var qAsset = AdsApp.search("SELECT asset.resource_name, asset.youtube_video_asset.youtube_video_id FROM asset WHERE asset.type = 'YOUTUBE_VIDEO'");
  while (qAsset.hasNext()) {
    var ra = qAsset.next();
    if (ra.asset && ra.asset.youtubeVideoAsset) {
      assets[ra.asset.resourceName] = ra.asset.youtubeVideoAsset.youtubeVideoId;
    }
  }

  // Ads (all non-removed ads + lifetime metrics)
  var adsMap = {};
  var qAds = AdsApp.search(
    "SELECT campaign.id, ad_group.id, ad_group_ad.ad.id, ad_group_ad.ad.name, ad_group_ad.ad.type, " +
    "ad_group_ad.status, ad_group_ad.policy_summary.approval_status, ad_group_ad.policy_summary.policy_topic_entries, " +
    "ad_group_ad.ad.video_responsive_ad.videos " +
    "FROM ad_group_ad WHERE campaign.advertising_channel_type = 'VIDEO' AND ad_group_ad.status != 'REMOVED'"
  );
  while (qAds.hasNext()) {
    var r3 = qAds.next();
    var a = r3.adGroupAd, ad = a.ad;
    var key = r3.adGroup.id + '~' + ad.id;
    var topics = [];
    ((a.policySummary && a.policySummary.policyTopicEntries) || []).forEach(function (t) {
      if (t && t.topic) topics.push(t.topic);
    });
    var vids = (ad.videoResponsiveAd && ad.videoResponsiveAd.videos) || [];
    var ytId = (vids.length && vids[0].asset && assets[vids[0].asset]) || null;
    if (!ytId) {
      var m = String(ad.name || '').match(/yt:([A-Za-z0-9_-]{11})/);
      if (m) ytId = m[1];
    }
    adsMap[key] = {
      campaignId: String(r3.campaign.id),
      adGroupId: String(r3.adGroup.id),
      adId: String(ad.id),
      name: ad.name || '',
      type: ad.type || '',
      status: a.status,
      approval: a.policySummary ? a.policySummary.approvalStatus : null,
      topics: topics,
      videoId: ytId,
      costUsd: 0,
      views: 0,
      impressions: 0,
    };
  }

  var qMet = AdsApp.search(
    "SELECT ad_group.id, ad_group_ad.ad.id, metrics.cost_micros, metrics.video_trueview_views, metrics.impressions " +
    "FROM ad_group_ad WHERE campaign.advertising_channel_type = 'VIDEO' AND ad_group_ad.status != 'REMOVED' " +
    "AND segments.date DURING LAST_30_DAYS"
  );
  while (qMet.hasNext()) {
    var rm = qMet.next();
    var hit = adsMap[rm.adGroup.id + '~' + rm.adGroupAd.ad.id];
    if (!hit) continue;
    hit.costUsd += Number(rm.metrics.costMicros || 0) / 1e6;
    hit.views += Number(rm.metrics.videoTrueviewViews || 0);
    hit.impressions += Number(rm.metrics.impressions || 0);
  }

  var campList = [], adList = [];
  for (var cidKey in campaigns) campList.push(campaigns[cidKey]);
  for (var ak in adsMap) adList.push(adsMap[ak]);

  return {
    version: SCRIPT_VERSION,
    customerId: cid,
    at: now.toISOString(),
    today: today,
    hourOfDay: hourOfDay,
    timeZone: tz,
    campaigns: campList,
    ads: adList,
  };
}

// ----------------------------------------------------------------------
// WRITE (AdsApp.videoCampaigns / videoAdGroups / videoAds)
// ----------------------------------------------------------------------

function findVideoCampaign(campaignId) {
  var it = AdsApp.videoCampaigns().withIds([Number(campaignId)]).get();
  return it.hasNext() ? it.next() : null;
}

function findVideoAdGroup(adGroupId) {
  var it = AdsApp.videoAdGroups().withIds([Number(adGroupId)]).get();
  return it.hasNext() ? it.next() : null;
}

function findVideoAd(adGroupId, adId) {
  var ag = findVideoAdGroup(adGroupId);
  if (!ag) return null;
  var it = ag.videoAds().withIds([[Number(adGroupId), Number(adId)]]).get();
  return it.hasNext() ? it.next() : null;
}

function ensureLogoImageAsset() {
  var it = AdsApp.adAssets().assets().withIds([DEFAULT_LOGO_ASSET_ID]).get();
  if (it.hasNext()) return it.next();
  var q = AdsApp.search(
    "SELECT asset.id FROM asset WHERE asset.type = 'IMAGE' " +
    "AND asset.name = 'sixpackabs-logo-square-google-ads-1200.png' LIMIT 1"
  );
  if (q.hasNext()) {
    var it2 = AdsApp.adAssets().assets().withIds([Number(q.next().asset.id)]).get();
    if (it2.hasNext()) return it2.next();
  }
  throw new Error('logo image asset not found: ' + DEFAULT_LOGO_ASSET_ID);
}

function buildResponsiveVideoAdOp(agc, opts) {
  var builder = agc.newVideoAd().responsiveVideoAdBuilder()
    .withAdName(opts.adName)
    .withFinalUrl(opts.finalUrl)
    .withLongHeadline(opts.longHeadline)
    .withDescription(opts.description)
    .withVideo(opts.videoAsset);

  if (typeof builder.withBusinessName === 'function') {
    builder.withBusinessName(opts.businessName);
  }
  if (typeof builder.withLogoImages === 'function') {
    builder.withLogoImages([opts.logoAsset]);
  }
  if (opts.includeCta) {
    if (typeof builder.withCallToAction === 'function') builder.withCallToAction('Watch now');
    if (typeof builder.withHeadline === 'function') builder.withHeadline(opts.shortHeadline);
  }
  return builder.build();
}

function ensureYouTubeVideoAsset(videoId) {
  var q = AdsApp.search("SELECT asset.id, asset.resource_name FROM asset WHERE asset.type = 'YOUTUBE_VIDEO' AND asset.youtube_video_asset.youtube_video_id = '" + videoId + "'");
  if (q.hasNext()) {
    var id = Number(q.next().asset.id);
    var it = AdsApp.adAssets().assets().withIds([id]).get();
    if (it.hasNext()) return it.next();
  }
  var op = AdsApp.adAsset().newYouTubeVideoAssetBuilder()
    .withName('yt ' + videoId)
    .withYouTubeVideoId(videoId)
    .build();
  if (!op.isSuccessful()) throw new Error('video asset create failed: ' + op.getErrors().join('; '));
  return op.getResult();
}

function executeCommand(c) {
  var out = { id: c.id, op: c.op, ok: false };

  if (c.op === 'pauseCampaign') {
    var cp = findVideoCampaign(c.campaignId);
    if (!cp) throw new Error('video campaign not found: ' + c.campaignId);
    cp.pause();
    out.ok = true;
    return out;
  }

  if (c.op === 'enableCampaign') {
    var ce = findVideoCampaign(c.campaignId);
    if (!ce) throw new Error('video campaign not found: ' + c.campaignId);
    ce.enable();
    out.ok = true;
    return out;
  }

  if (c.op === 'pauseAdGroup') {
    var agp = findVideoAdGroup(c.adGroupId);
    if (!agp) throw new Error('video ad group not found: ' + c.adGroupId);
    agp.pause();
    out.ok = true;
    return out;
  }

  if (c.op === 'enableAdGroup') {
    var age = findVideoAdGroup(c.adGroupId);
    if (!age) throw new Error('video ad group not found: ' + c.adGroupId);
    age.enable();
    out.ok = true;
    return out;
  }

  if (c.op === 'pauseAd') {
    var ap = findVideoAd(c.adGroupId, c.adId);
    if (!ap) throw new Error('video ad not found: ' + c.adGroupId + '~' + c.adId);
    ap.pause();
    out.ok = true;
    return out;
  }

  if (c.op === 'enableAd') {
    var ae = findVideoAd(c.adGroupId, c.adId);
    if (!ae) throw new Error('video ad not found: ' + c.adGroupId + '~' + c.adId);
    ae.enable();
    out.ok = true;
    return out;
  }

  if (c.op === 'setAdGroupCpv') {
    var agb = findVideoAdGroup(c.adGroupId);
    if (!agb) throw new Error('video ad group not found: ' + c.adGroupId);
    agb.bidding().setCpv(Number(c.cpvUsd));
    out.ok = true;
    return out;
  }

  if (c.op === 'createVideoAd') {
    var agc = findVideoAdGroup(c.adGroupId);
    if (!agc) throw new Error('video ad group not found: ' + c.adGroupId);
    var asset = ensureYouTubeVideoAsset(c.videoId);
    var logoAsset = ensureLogoImageAsset();
    var copy = c.copy || {};
    var shortHeadline = ((copy.headlines && copy.headlines[0]) || 'Watch Video').slice(0, 15);
    var longHeadline = (copy.longHeadlines && copy.longHeadlines[0]) || (copy.headlines && copy.headlines[0]) || 'Practical Fitness Breakdown';
    var description = (copy.descriptions && copy.descriptions[0]) || 'Practical training and nutrition walkthrough by Daniel Rose.';
    var finalUrl = 'https://sixpackabs.com/?utm_source=google&utm_medium=video_ad&utm_campaign=vv-' + (c.geo || 'us') + '-' + (c.role || 'infeed') + '&utm_content=yt-' + c.videoId;

    var opts = {
      adName: c.adName,
      finalUrl: finalUrl,
      businessName: DEFAULT_BUSINESS_NAME,
      logoAsset: logoAsset,
      shortHeadline: shortHeadline,
      longHeadline: longHeadline.slice(0, 90),
      description: description.slice(0, 70),
      videoAsset: asset,
      includeCta: c.role === 'rescue',
    };

    var res = buildResponsiveVideoAdOp(agc, opts);
    if (!res.isSuccessful() && !opts.includeCta) {
      var errText = res.getErrors().join('; ');
      if (/callToAction|headline/i.test(errText)) {
        opts.includeCta = true;
        res = buildResponsiveVideoAdOp(agc, opts);
      }
    }
    if (!res.isSuccessful()) throw new Error('createVideoAd failed: ' + res.getErrors().join('; '));
    var created = res.getResult();
    out.adId = String(created.getId());
    if (c.status === 'PAUSED') created.pause();
    out.ok = true;
    return out;
  }

  throw new Error('unknown op: ' + c.op);
}

// ----------------------------------------------------------------------
// HTTP
// ----------------------------------------------------------------------

function post(path, body) {
  var res = UrlFetchApp.fetch(SERVER + path, {
    method: 'post',
    contentType: 'application/json',
    headers: { 'X-YTADS-Key': KEY },
    payload: JSON.stringify(body),
    muteHttpExceptions: true,
  });
  var code = res.getResponseCode();
  var text = res.getContentText();
  if (code < 200 || code >= 300) throw new Error('HTTP ' + code + ': ' + text.slice(0, 300));
  return JSON.parse(text);
}

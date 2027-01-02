'use strict';
const assert = require('assert');
const vv = require('./video-views.js');

const NOW = new Date('2026-12-15T18:00:00Z');
const H = 3600e3;

const BASE_COPY = {
  headlines: ['Calorie Counts For 3 Common Snacks', 'High Protein Snack Swaps', 'Daniel Rose Breaks Down Snacks'],
  longHeadlines: ['Daniel Rose compares calories in three common snacks with high protein foods.'],
  descriptions: ['A breakdown of calories in trail mix, dried fruit, and coconut water.'],
};

const TAME_COPY = {
  headlines: ['Snack Calorie Breakdown', 'Protein Food Comparison', 'Nutrition Label Walkthrough'],
  longHeadlines: ['Daniel Rose reviews calorie counts on three everyday snack labels.'],
  descriptions: ['Calorie comparison for trail mix, dried fruit, and coconut water.'],
};

function makeSnapshot(ads = [], overrides = {}) {
  return {
    today: '2026-12-15',
    hourOfDay: 14,
    campaigns: [
      {
        id: '1001', name: '[1.2K VIEWS] [VIDEO IN-FEED] US ONLY | $20/day', status: 'ENABLED',
        budgetUsd: 20, todaySpendUsd: overrides.usSpend ?? 2,
        adGroups: [
          { id: '2001', name: 'Warm YT Viewers | In-Feed', status: 'ENABLED', cpvBidUsd: overrides.usWarmBid ?? 0.06 },
          { id: '2002', name: 'High-Intent Fitness Men | In-Feed', status: 'ENABLED', cpvBidUsd: overrides.usFitBid ?? 0.05 },
          { id: '2003', name: 'Last-Resort In-Stream Rescue (48h <500)', status: overrides.usRescueAgStatus ?? 'PAUSED', cpvBidUsd: 0.05 },
        ],
      },
      {
        id: '1002', name: '[1.2K VIEWS] [VIDEO IN-FEED] Tier 1 | $20/day', status: 'ENABLED',
        budgetUsd: 20, todaySpendUsd: overrides.t1Spend ?? 2,
        adGroups: [
          { id: '3001', name: 'Warm YT Viewers | In-Feed', status: 'ENABLED', cpvBidUsd: overrides.t1WarmBid ?? 0.06 },
          { id: '3002', name: 'High-Intent Fitness Men | In-Feed', status: 'ENABLED', cpvBidUsd: overrides.t1FitBid ?? 0.05 },
          { id: '3003', name: 'Last-Resort In-Stream Rescue (48h <500)', status: overrides.t1RescueAgStatus ?? 'PAUSED', cpvBidUsd: 0.05 },
        ],
      },
    ],
    ads,
  };
}

// 1. In-Feed ONLY before 48h: new video (<48h) creates In-Feed ads only; Rescue stays PAUSED
{
  const videos = [
    { id: 'vidNew11111', title: '3 Healthy Foods That Made Me Fat', description: '', published: new Date(NOW - 5 * H).toISOString(), isShort: false },
    { id: 'vidShrt2222', title: 'Quick Short', description: '', published: new Date(NOW - 2 * H).toISOString(), isShort: true },
    { id: 'vidDrug3333', title: 'Zepbound Protein Guide', description: '', published: new Date(NOW - 1 * H).toISOString(), isShort: false },
  ];
  const ytStats = new Map([['vidNew11111', { viewCount: 40, publishedAt: videos[0].published, title: videos[0].title }]]);
  const res = vv.planVideoViews({
    snapshot: makeSnapshot([]),
    videos,
    ytStats,
    copyByVideo: new Map([['vidNew11111', BASE_COPY]]),
    now: NOW,
  });
  assert.strictEqual(res.report.spotlight.videoId, 'vidNew11111');
  assert.strictEqual(res.report.rescueActive, false);
  const creates = res.commands.filter(c => c.op === 'createVideoAd');
  assert.strictEqual(creates.length, 4); // 2 US in-feed + 2 Tier1 in-feed; NO rescue
  assert.ok(creates.every(c => c.role !== 'rescue'));
}

// 2. Last-resort In-Stream Rescue triggers ONLY at >= 48h AND < 500 views
{
  const pub50h = new Date(NOW - 50 * H).toISOString();
  const videos = [{ id: 'vidSlow1111', title: 'Slow Video', description: '', published: pub50h, isShort: false }];
  const ytStats = new Map([['vidSlow1111', { viewCount: 420, publishedAt: pub50h, title: 'Slow Video' }]]);
  const existing = [
    { campaignId: '1001', adGroupId: '2001', adId: '11', name: 'VV · Slow · yt:vidSlow1111 · us-warm · 2026-12-13', status: 'ENABLED', approval: 'APPROVED', videoId: 'vidSlow1111', costUsd: 5, views: 80 },
    { campaignId: '1001', adGroupId: '2002', adId: '12', name: 'VV · Slow · yt:vidSlow1111 · us-fitness · 2026-12-13', status: 'ENABLED', approval: 'APPROVED', videoId: 'vidSlow1111', costUsd: 5, views: 80 },
    { campaignId: '1002', adGroupId: '3001', adId: '13', name: 'VV · Slow · yt:vidSlow1111 · tier1-warm · 2026-12-13', status: 'ENABLED', approval: 'APPROVED', videoId: 'vidSlow1111', costUsd: 5, views: 100 },
    { campaignId: '1002', adGroupId: '3002', adId: '14', name: 'VV · Slow · yt:vidSlow1111 · tier1-fitness · 2026-12-13', status: 'ENABLED', approval: 'APPROVED', videoId: 'vidSlow1111', costUsd: 5, views: 100 },
  ];
  const res = vv.planVideoViews({
    snapshot: makeSnapshot(existing),
    videos,
    ytStats,
    copyByVideo: new Map([['vidSlow1111', BASE_COPY]]),
    now: NOW,
  });
  assert.strictEqual(res.report.rescueActive, true);
  assert.deepStrictEqual(res.commands.filter(c => c.op === 'enableAdGroup').map(c => c.adGroupId).sort(), ['2003', '3003']);
  assert.deepStrictEqual(res.commands.filter(c => c.op === 'createVideoAd').map(c => c.adGroupId).sort(), ['2003', '3003']);
}

// 3. >= 48h with >= 500 views does NOT trigger In-Stream Rescue (stays In-Feed only!)
{
  const pub50h = new Date(NOW - 50 * H).toISOString();
  const videos = [{ id: 'vidOk111111', title: 'Ok Video', description: '', published: pub50h, isShort: false }];
  const ytStats = new Map([['vidOk111111', { viewCount: 550, publishedAt: pub50h, title: 'Ok Video' }]]);
  const res = vv.planVideoViews({
    snapshot: makeSnapshot([], { usRescueAgStatus: 'ENABLED' }),
    videos,
    ytStats,
    copyByVideo: new Map([['vidOk111111', BASE_COPY]]),
    now: NOW,
  });
  assert.strictEqual(res.report.rescueActive, false);
  assert.ok(res.commands.some(c => c.op === 'pauseAdGroup' && c.adGroupId === '2003'));
}

// 4. Hard stop at 1,200 views + auto-rotate to next backlog video + reset bumped CPV bids
{
  const pubNew = new Date(NOW - 30 * H).toISOString();
  const pubBack = new Date(NOW - 60 * H).toISOString();
  const videos = [
    { id: 'vidDone1111', title: 'Done Video', description: '', published: pubNew, isShort: false },
    { id: 'vidBack2222', title: 'Backlog Video', description: '', published: pubBack, isShort: false },
  ];
  const ytStats = new Map([
    ['vidDone1111', { viewCount: 1205, publishedAt: pubNew, title: 'Done Video' }],
    ['vidBack2222', { viewCount: 535, publishedAt: pubBack, title: 'Backlog Video' }],
  ]);
  const existing = [
    { campaignId: '1001', adGroupId: '2001', adId: '21', name: 'VV · Done · yt:vidDone1111 · us-warm · 2026-12-14', status: 'ENABLED', approval: 'APPROVED', videoId: 'vidDone1111', costUsd: 15, views: 300 },
    { campaignId: '1001', adGroupId: '2001', adId: '22', name: 'VV · Back · yt:vidBack2222 · us-warm · 2026-12-12', status: 'PAUSED',  approval: 'APPROVED', videoId: 'vidBack2222', costUsd: 0,  views: 0 },
  ];
  const res = vv.planVideoViews({
    snapshot: makeSnapshot(existing, { usWarmBid: 0.09, usFitBid: 0.08 }),
    videos,
    ytStats,
    copyByVideo: new Map([['vidBack2222', BASE_COPY]]),
    state: { lastSpotlightByGeo: { us: 'vidDone1111', tier1: 'vidDone1111' } },
    now: NOW,
  });
  assert.strictEqual(res.report.spotlight.videoId, 'vidBack2222');
  assert.ok(res.commands.some(c => c.op === 'pauseAd' && c.adId === '21'));
  assert.ok(res.commands.some(c => c.op === 'enableAd' && c.adId === '22'));
  assert.ok(res.commands.some(c => c.op === 'setAdGroupCpv' && c.adGroupId === '2001' && c.cpvUsd === 0.06));
  assert.ok(res.commands.some(c => c.op === 'setAdGroupCpv' && c.adGroupId === '2002' && c.cpvUsd === 0.05));
}

// 5. Auto-heal APPROVED_LIMITED (CLICKBAIT) ad with r2 tame copy; CPV pacing bump on healthy underspending ad
{
  const pub12h = new Date(NOW - 12 * H).toISOString();
  const videos = [{ id: 'vidFlag1111', title: 'Flagged Video', description: '', published: pub12h, isShort: false }];
  const ytStats = new Map([['vidFlag1111', { viewCount: 50, publishedAt: pub12h, title: 'Flagged Video' }]]);
  const existing = [
    { campaignId: '1001', adGroupId: '2001', adId: '31', name: 'VV · Flagged · yt:vidFlag1111 · us-warm · 2026-12-15', status: 'ENABLED', approval: 'APPROVED_LIMITED', topics: ['CLICKBAIT'], videoId: 'vidFlag1111', costUsd: 1, views: 2 },
    { campaignId: '1001', adGroupId: '2002', adId: '32', name: 'VV · Flagged · yt:vidFlag1111 · us-fitness · 2026-12-15', status: 'ENABLED', approval: 'APPROVED', topics: [], videoId: 'vidFlag1111', costUsd: 1, views: 15 },
  ];
  const res = vv.planVideoViews({
    snapshot: makeSnapshot(existing, { usSpend: 1.0, usWarmBid: 0.06, usFitBid: 0.05 }),
    videos,
    ytStats,
    copyByVideo: new Map([['vidFlag1111', BASE_COPY]]),
    tameCopyByVideo: new Map([['vidFlag1111', TAME_COPY]]),
    state: { lastSpotlightByGeo: { us: 'vidFlag1111', tier1: 'vidFlag1111' }, lastBumpAtByAdGroup: {} },
    now: NOW,
  });
  assert.ok(res.commands.some(c => c.op === 'pauseAd' && c.adId === '31'));
  assert.ok(res.commands.some(c => c.op === 'createVideoAd' && c.adGroupId === '2001' && c.adName.includes('· r2 ·')));
  // Healthy underspending ad group 2002 bumps $0.05 -> $0.06; healing ad group 2001 waits for r2 before bumping
  assert.ok(res.commands.some(c => c.op === 'setAdGroupCpv' && c.adGroupId === '2002' && c.cpvUsd === 0.06));
}

// 6. Campaign-level In-Stream Rescue handoff keeps spend strictly $20 US + $20 Tier 1 = $40/day
{
  const pub50h = new Date(NOW - 50 * H).toISOString();
  const videos = [{ id: 'vidSlow9999', title: 'Slow Video 99', description: '', published: pub50h, isShort: false }];
  const ytStats = new Map([['vidSlow9999', { viewCount: 380, publishedAt: pub50h, title: 'Slow Video 99' }]]);
  const snap = {
    today: '2026-12-15',
    hourOfDay: 14,
    campaigns: [
      { id: '1001', name: '[1.2K VIEWS] [VIDEO IN-FEED] US ONLY | $20/day', status: 'ENABLED', budgetUsd: 20, todaySpendUsd: 5,
        adGroups: [{ id: '2001', name: 'Warm YT Viewers | In-Feed', status: 'ENABLED', cpvBidUsd: 0.06 }] },
      { id: '1003', name: '[1.2K VIEWS] [VIDEO RESCUE IN-STREAM] US ONLY | $20/day', status: 'PAUSED', budgetUsd: 20, todaySpendUsd: 0,
        adGroups: [{ id: '4001', name: 'Last-Resort In-Stream Rescue', status: 'ENABLED', cpvBidUsd: 0.05 }] },
    ],
    ads: [],
  };
  const res = vv.planVideoViews({ snapshot: snap, videos, ytStats, copyByVideo: new Map([['vidSlow9999', BASE_COPY]]), now: NOW });
  assert.strictEqual(res.report.rescueActive, true);
  assert.ok(res.commands.some(c => c.op === 'pauseCampaign' && c.campaignId === '1001'));
  assert.ok(res.commands.some(c => c.op === 'enableCampaign' && c.campaignId === '1003'));
  assert.ok(res.commands.some(c => c.op === 'createVideoAd' && c.adGroupId === '4001'));
  assert.ok(!res.commands.some(c => c.op === 'createVideoAd' && c.adGroupId === '2001'));
}

// 7. REST API createVideoAd builder includes businessName + logoImages, and adds CTA only for rescue
{
  const infeedOp = vv.buildVideoResponsiveAdOp({
    cid: '3427170837',
    videoAssetRn: 'customers/3427170837/assets/999',
    cmd: { adGroupId: '202897296636', adName: 'VV test', videoId: '4a55jDzpPL0', geo: 'us', role: 'fitness', copy: BASE_COPY },
  });
  const vra = infeedOp.adGroupAdOperation.create.ad.videoResponsiveAd;
  assert.strictEqual(vra.businessName.text, 'SixPackAbs.com');
  assert.strictEqual(vra.logoImages[0].asset, 'customers/3427170837/assets/447257134735');
  assert.strictEqual(vra.callToActions, undefined);

  const rescueOp = vv.buildVideoResponsiveAdOp({
    cid: '3427170837',
    videoAssetRn: 'customers/3427170837/assets/999',
    cmd: { adGroupId: '202868845597', adName: 'VV rescue', videoId: '4a55jDzpPL0', geo: 'us', role: 'rescue', copy: BASE_COPY },
  });
  const vraR = rescueOp.adGroupAdOperation.create.ad.videoResponsiveAd;
  assert.strictEqual(vraR.callToActions[0].text, 'Watch now');
  assert.ok(vraR.headlines[0].text.length <= 15);
}

// 8. Backlog video (>48h old, <500 views) runs In-Feed first when entering spotlight, and only triggers rescue after 48h in spotlight
{
  const pub197h = new Date(NOW - 197 * H).toISOString();
  const videos = [{ id: 'qvNGMIko6qQ', title: 'Getting Abs At 40 vs 25', description: '', published: pub197h, isShort: false }];
  const ytStats = new Map([['qvNGMIko6qQ', { viewCount: 178, publishedAt: pub197h, title: 'Getting Abs At 40 vs 25' }]]);

  // First entering spotlight: spotlightSinceByVideo has no entry yet -> In-Feed ONLY (rescueActive = false)
  const firstRun = vv.planVideoViews({
    snapshot: makeSnapshot([]),
    videos,
    ytStats,
    copyByVideo: new Map([['qvNGMIko6qQ', BASE_COPY]]),
    state: { lastSpotlightByGeo: {}, spotlightSinceByVideo: {}, lastBumpAtByAdGroup: {} },
    now: NOW,
  });
  assert.strictEqual(firstRun.report.rescueActive, false);
  assert.strictEqual(firstRun.report.spotlight.spotlightHours, 0);
  assert.ok(firstRun.commands.some(c => c.op === 'createVideoAd' && c.role === 'fitness'));
  assert.ok(!firstRun.commands.some(c => c.op === 'createVideoAd' && c.role === 'rescue'));

  // Still <500 views after 49h IN spotlight -> triggers In-Stream Rescue
  const after49h = vv.planVideoViews({
    snapshot: makeSnapshot([]),
    videos,
    ytStats,
    copyByVideo: new Map([['qvNGMIko6qQ', BASE_COPY]]),
    state: {
      lastSpotlightByGeo: { us: 'qvNGMIko6qQ', tier1: 'qvNGMIko6qQ' },
      spotlightSinceByVideo: { qvNGMIko6qQ: new Date(NOW - 49 * H).toISOString() },
      lastBumpAtByAdGroup: {},
    },
    now: NOW,
  });
  assert.strictEqual(after49h.report.rescueActive, true);
  assert.ok(after49h.commands.some(c => c.op === 'createVideoAd' && c.role === 'rescue'));
}

// 9. Fail-open when live YouTube stats are unavailable (e.g. API quota 403): never pause enabled ads
{
  const pub10h = new Date(NOW - 10 * H).toISOString();
  const videos = [{ id: 'V8yYbySumJs', title: 'What Every Body Fat Percentage Looks Like (On Me)', description: '', published: pub10h, isShort: false }];
  const existing = [
    { campaignId: '1001', adGroupId: '2001', adId: '51', name: 'VV · Body Fat · yt:V8yYbySumJs · us-warm · 2026-12-30', status: 'ENABLED', approval: 'APPROVED', videoId: 'V8yYbySumJs', costUsd: 0, views: 0 },
    { campaignId: '1001', adGroupId: '2002', adId: '52', name: 'VV · Body Fat · yt:V8yYbySumJs · us-fitness · 2026-12-30', status: 'ENABLED', approval: 'APPROVED', videoId: 'V8yYbySumJs', costUsd: 0, views: 0 },
  ];
  const res = vv.planVideoViews({
    snapshot: makeSnapshot(existing),
    videos,
    ytStats: new Map(),
    ytStatsUnavailable: true,
    now: NOW,
  });
  assert.strictEqual(res.commands.length, 0, 'must not pause or mutate ads when YouTube stats fail');
  assert.ok(res.warnings.some(w => /fail-open/i.test(w)));
}

// 10. Forced/active In-Stream Rescue stays active past 500 views until 1,200 views, then auto-pauses
{
  const pub30h = new Date(NOW - 30 * H).toISOString();
  const videos = [{ id: 'V8yYbySumJs', title: 'What Every Body Fat Percentage Looks Like (On Me)', description: '', published: pub30h, isShort: false }];
  const snap = {
    today: '2026-12-31',
    hourOfDay: 20,
    campaigns: [
      { id: '1001', name: '[1.2K VIEWS] [VIDEO IN-FEED] US ONLY | $20/day', status: 'PAUSED', budgetUsd: 20, todaySpendUsd: 0,
        adGroups: [{ id: '2001', name: 'High-Intent Fitness Men | In-Feed', status: 'ENABLED', cpvBidUsd: 0.09 }] },
      { id: '1003', name: '[1.2K VIEWS] [VIDEO RESCUE IN-STREAM] US ONLY | $20/day', status: 'ENABLED', budgetUsd: 20, todaySpendUsd: 10,
        adGroups: [{ id: '4001', name: 'Last-Resort In-Stream Rescue', status: 'ENABLED', cpvBidUsd: 0.07 }] },
    ],
    ads: [{ campaignId: '1003', adGroupId: '4001', adId: '901', name: 'VV · Body Fat · yt:V8yYbySumJs · us-rescue · 2026-12-31', status: 'ENABLED', approval: 'APPROVED', videoId: 'V8yYbySumJs', costUsd: 10, views: 200 }],
  };
  const at700 = vv.planVideoViews({
    snapshot: snap, videos,
    ytStats: new Map([['V8yYbySumJs', { viewCount: 700, publishedAt: pub30h, title: videos[0].title }]]),
    state: { rescueForcedVideoIds: ['V8yYbySumJs'] },
    now: NOW,
  });
  assert.strictEqual(at700.report.rescueActive, true);
  assert.ok(!at700.commands.some(c => c.op === 'pauseCampaign' && c.campaignId === '1003'));

  const at1210 = vv.planVideoViews({
    snapshot: snap, videos,
    ytStats: new Map([['V8yYbySumJs', { viewCount: 1210, publishedAt: pub30h, title: videos[0].title }]]),
    state: { rescueForcedVideoIds: ['V8yYbySumJs'] },
    now: NOW,
  });
  assert.strictEqual(at1210.report.rescueActive, false);
  assert.ok(at1210.commands.some(c => c.op === 'pauseCampaign' && c.campaignId === '1003'));
  assert.ok(at1210.commands.some(c => c.op === 'pauseAd' && c.adId === '901'));
}

// 11. Faster paid-views auto-pause guard: pause immediately when Google Ads paid views >= 1,200 even if YouTube public counter lags at 450
{
  const pub8h = new Date(NOW - 8 * H).toISOString();
  const videos = [{ id: 'vidFast1111', title: 'Fast Video', description: '', published: pub8h, isShort: false }];
  const ytStats = new Map([['vidFast1111', { viewCount: 450, publishedAt: pub8h, title: 'Fast Video' }]]);
  const existing = [
    { campaignId: '1001', adGroupId: '2002', adId: '701', name: 'VV · Fast · yt:vidFast1111 · us-fitness · 2027-01-02', status: 'ENABLED', approval: 'APPROVED', videoId: 'vidFast1111', costUsd: 10, views: 640 },
    { campaignId: '1002', adGroupId: '3002', adId: '702', name: 'VV · Fast · yt:vidFast1111 · tier1-fitness · 2027-01-02', status: 'ENABLED', approval: 'APPROVED', videoId: 'vidFast1111', costUsd: 7, views: 610 },
  ];
  const res = vv.planVideoViews({ snapshot: makeSnapshot(existing), videos, ytStats, now: NOW });
  assert.strictEqual(res.report.spotlight, null);
  assert.strictEqual(res.report.candidates[0].slaStatus, 'HIT_1200');
  assert.strictEqual(res.report.candidates[0].paidViews, 1250);
  const pausedIds = res.commands.filter(c => c.op === 'pauseAd').map(c => c.adId).sort();
  assert.deepStrictEqual(pausedIds, ['701', '702']);
  assert.ok(res.commands.some(c => c.op === 'pauseAd' && /paid_views>=1200/.test(c.reason)));
}

// 12. Paid views >= 500 blocks premature In-Stream Rescue even if YouTube public counter lags < 500 at 50h
{
  const pub50h = new Date(NOW - 50 * H).toISOString();
  const videos = [{ id: 'vidLag11111', title: 'Lagging YT Counter Video', description: '', published: pub50h, isShort: false }];
  const ytStats = new Map([['vidLag11111', { viewCount: 300, publishedAt: pub50h, title: 'Lagging YT Counter Video' }]]);
  const existing = [
    { campaignId: '1001', adGroupId: '2002', adId: '711', name: 'VV · Lag · yt:vidLag11111 · us-fitness · 2027-01-02', status: 'ENABLED', approval: 'APPROVED', videoId: 'vidLag11111', costUsd: 6, views: 320 },
    { campaignId: '1002', adGroupId: '3002', adId: '712', name: 'VV · Lag · yt:vidLag11111 · tier1-fitness · 2027-01-02', status: 'ENABLED', approval: 'APPROVED', videoId: 'vidLag11111', costUsd: 4, views: 280 },
  ];
  const res = vv.planVideoViews({ snapshot: makeSnapshot(existing), videos, ytStats, copyByVideo: new Map([['vidLag11111', BASE_COPY]]), now: NOW });
  assert.strictEqual(res.report.rescueActive, false);
  assert.strictEqual(res.report.spotlight.effectiveViews, 600);
}

// 13. Even when YouTube Data API fails (fail-open), paid views >= 1,200 still pauses runaway ads
{
  const pub10h = new Date(NOW - 10 * H).toISOString();
  const videos = [{ id: 'vidQuota111', title: 'Quota Outage Video', description: '', published: pub10h, isShort: false }];
  const existing = [
    { campaignId: '1001', adGroupId: '2002', adId: '721', name: 'VV · Quota · yt:vidQuota111 · us-fitness · 2027-01-02', status: 'ENABLED', approval: 'APPROVED', videoId: 'vidQuota111', costUsd: 12, views: 700 },
    { campaignId: '1002', adGroupId: '3002', adId: '722', name: 'VV · Quota · yt:vidQuota111 · tier1-fitness · 2027-01-02', status: 'ENABLED', approval: 'APPROVED', videoId: 'vidQuota111', costUsd: 9, views: 580 },
  ];
  const res = vv.planVideoViews({ snapshot: makeSnapshot(existing), videos, ytStats: new Map(), ytStatsUnavailable: true, now: NOW });
  const pausedIds = res.commands.filter(c => c.op === 'pauseAd').map(c => c.adId).sort();
  assert.deepStrictEqual(pausedIds, ['721', '722']);
}

console.log('ALL VIDEO VIEWS PACING TESTS PASSED');

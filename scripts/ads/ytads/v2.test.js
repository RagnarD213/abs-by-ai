'use strict';
const assert = require('assert');
const v2 = require('./v2.js');

const NOW = new Date('2026-12-09T18:00:00Z');
const H = 3600e3;
const D = 24 * H;

// 1. Threshold constants locked to Dan's 2026-12-09 instructions
assert.strictEqual(v2.VIEW_THRESHOLD, 1200);
assert.strictEqual(v2.RESCUE_HOURS, 48);
assert.strictEqual(v2.SPEND_LIMIT, 10);
assert.strictEqual(v2.MAX_AGE_DAYS, 60);
assert.strictEqual(v2.TOP_N, 3);

// 2. Auto-add routing: long-form -> all 5; Short -> only subs-us & subs-tier1; GLP-1 skipped
{
  const videos = [
    { id: 'long1111111', title: 'Best Ab Routine', description: 'Workouts', published: new Date(NOW - 2 * H).toISOString(), isShort: false },
    { id: 'shrt2222222', title: 'Quick Core Tip', description: 'Abs', published: new Date(NOW - 1 * H).toISOString(), isShort: true },
    { id: 'drug3333333', title: 'How Much Protein On A GLP-1', description: '', published: new Date(NOW - 1 * H).toISOString(), isShort: true },
  ];
  const adds = v2.planAdds({ videos, existing: new Set(['views-us:long1111111']), now: NOW, startDate: '2026-12-01', skiplist: { videoIds: [], titlePatterns: [] } });
  assert.strictEqual(adds.length, 2);
  assert.deepStrictEqual(adds[0].keys, ['views-tier1', 'views-tier2', 'subs-us', 'subs-tier1']);
  assert.deepStrictEqual(adds[1].keys, ['subs-us', 'subs-tier1']);
  assert.strictEqual(v2.TARGETS['views-tier2'].startPaused, true);
  assert.strictEqual(v2.finalUrlFor('views-us', 'long1111111'),
    'https://sixpackabs.com/?utm_source=google&utm_medium=video_ad&utm_campaign=dgen-views-us&utm_content=yt-long1111111');
}

// 3. Video Views — Newest-First Spotlight (1 video at a time per campaign, 1,200 pause, 48h Tier 2)
{
  const ads = [
    // views-us: newest under-1200 (v_young, 24h) should be sole enabled; v_hit1200 and older v_old paused; disapproved skipped
    { key: 'views-us',    adGroupId: 'g1', adId: '1', name: 'Hit1200', status: 'ENABLED', approval: 'APPROVED',    videoId: 'v_hit1200' },
    { key: 'views-us',    adGroupId: 'g1', adId: '2', name: 'Old',     status: 'ENABLED', approval: 'APPROVED',    videoId: 'v_old' },
    { key: 'views-us',    adGroupId: 'g1', adId: '3', name: 'Young',   status: 'PAUSED',  approval: 'APPROVED',    videoId: 'v_young' },
    { key: 'views-us',    adGroupId: 'g1', adId: '4', name: 'Disapp',  status: 'ENABLED', approval: 'DISAPPROVED', videoId: 'v_newest_disapp' },
    // views-tier2: v_young (<48h) ineligible, v_old (>=48h, <1200) takes Tier 2 spotlight, v_older paused
    { key: 'views-tier2', adGroupId: 'g3', adId: '5', name: 'Young',   status: 'PAUSED',  approval: 'APPROVED',    videoId: 'v_young' },
    { key: 'views-tier2', adGroupId: 'g3', adId: '6', name: 'Old',     status: 'PAUSED',  approval: 'APPROVED',    videoId: 'v_old' },
    { key: 'views-tier2', adGroupId: 'g3', adId: '7', name: 'Older',   status: 'ENABLED', approval: 'APPROVED',    videoId: 'v_older' },
  ];
  const ytStats = new Map([
    ['v_newest_disapp', { viewCount: 50,   publishedAt: new Date(NOW - 2 * H).toISOString() }],
    ['v_young',         { viewCount: 200,  publishedAt: new Date(NOW - 24 * H).toISOString() }],
    ['v_old',           { viewCount: 1199, publishedAt: new Date(NOW - 49 * H).toISOString() }],
    ['v_hit1200',       { viewCount: 1200, publishedAt: new Date(NOW - 60 * H).toISOString() }],
    ['v_older',         { viewCount: 500,  publishedAt: new Date(NOW - 96 * H).toISOString() }],
  ]);
  const res = v2.planViews({ ads, ytStats, now: NOW, earlyRescueIds: new Set() });
  assert.strictEqual(res.spotlight['views-us'].videoId, 'v_young');
  assert.strictEqual(res.spotlight['views-tier2'].videoId, 'v_old');
  assert.deepStrictEqual(res.enable.map(a => a.adId).sort(), ['3', '6']);
  assert.deepStrictEqual(res.pause.map(a => a.adId).sort(), ['1', '2', '4', '7']);
}

// 3b. Early rescue override puts a <48h video straight into views-tier2 spotlight
{
  const ads = [
    { key: 'views-tier2', adGroupId: 'g3', adId: '10', name: 'Early', status: 'PAUSED',  approval: 'APPROVED', videoId: 'JcHZYuqyn0M' },
    { key: 'views-tier2', adGroupId: 'g3', adId: '11', name: 'Older', status: 'ENABLED', approval: 'APPROVED', videoId: 'v_older' },
  ];
  const ytStats = new Map([
    ['JcHZYuqyn0M', { viewCount: 33,  publishedAt: new Date(NOW - 33 * H).toISOString() }],
    ['v_older',     { viewCount: 500, publishedAt: new Date(NOW - 96 * H).toISOString() }],
  ]);
  const res = v2.planViews({ ads, ytStats, now: NOW });
  assert.strictEqual(res.spotlight['views-tier2'].videoId, 'JcHZYuqyn0M');
  assert.deepStrictEqual(res.enable.map(a => a.adId), ['10']);
  assert.deepStrictEqual(res.pause.map(a => a.adId), ['11']);
}

// 4. Subscriber Acquisition: Top 3 lowest CPA (>= $10) stay on; #4 (>= $10) paused;
//    < $10 & < 60d stay on; < $10 & >= 60d paused; seeded older winner protected by ad date
{
  const ads = [
    { key: 'subs-us', adId: '10', videoId: 'w1', status: 'ENABLED', approval: 'APPROVED', cost: 20, conversions: 50, publishedAt: new Date(NOW - 90 * D).toISOString(), name: 'W1 · 2026-10-01' }, // $0.40 -> #1
    { key: 'subs-us', adId: '11', videoId: 'w2', status: 'ENABLED', approval: 'APPROVED', cost: 15, conversions: 30, publishedAt: new Date(NOW - 80 * D).toISOString(), name: 'W2 · 2026-10-01' }, // $0.50 -> #2
    { key: 'subs-us', adId: '12', videoId: 'w3', status: 'ENABLED', approval: 'APPROVED', cost: 12, conversions: 20, publishedAt: new Date(NOW - 70 * D).toISOString(), name: 'W3 · 2026-10-01' }, // $0.60 -> #3
    { key: 'subs-us', adId: '13', videoId: 'w4', status: 'ENABLED', approval: 'APPROVED', cost: 10.5, conversions: 15, publishedAt: new Date(NOW - 10 * D).toISOString(), name: 'W4 · 2026-11-29' }, // $0.70 -> #4 PAUSE
    { key: 'subs-us', adId: '14', videoId: 'w5', status: 'ENABLED', approval: 'APPROVED', cost: 10, conversions: 0, publishedAt: new Date(NOW - 5 * D).toISOString(), name: 'ZeroConv · 2026-12-04' }, // $10, 0 conv -> PAUSE
    { key: 'subs-us', adId: '15', videoId: 'w6', status: 'ENABLED', approval: 'APPROVED', cost: 4.5, conversions: 2, publishedAt: new Date(NOW - 20 * D).toISOString(), name: 'Testing · 2026-11-19' }, // <$10 & <60d -> KEEP
    { key: 'subs-us', adId: '16', videoId: 'w7', status: 'ENABLED', approval: 'APPROVED', cost: 2.0, conversions: 1, publishedAt: new Date(NOW - 65 * D).toISOString(), name: 'Stale · 2026-10-05' }, // >=60d -> PAUSE
    { key: 'subs-us', adId: '17', videoId: 'w8', status: 'ENABLED', approval: 'APPROVED', cost: 0.0, conversions: 0, publishedAt: new Date(NOW - 64 * D).toISOString(), name: 'SeededWinner · 2026-12-09' }, // seeded today -> KEEP
  ];
  const res = v2.planSubs({ ads, now: NOW });
  assert.deepStrictEqual(res.top3.map(c => c.adId), ['10', '11', '12']);
  assert.deepStrictEqual(res.pause.map(a => a.adId).sort(), ['13', '14', '16']);
  assert.deepStrictEqual(res.keep.map(a => a.adId).sort(), ['10', '11', '12', '15', '17']);
}

console.log('ALL YTADS V2 TESTS PASSED');

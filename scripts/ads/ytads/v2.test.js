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

// 3. Video Views: pause at >= 1,200 views, keep < 1,200, rescue Tier 2 at >= 48h & < 1,200
{
  const ads = [
    { key: 'views-us',    adGroupId: 'g1', adId: '1', name: 'A', status: 'ENABLED', videoId: 'v_hit1200' },
    { key: 'views-tier1', adGroupId: 'g2', adId: '2', name: 'A', status: 'ENABLED', videoId: 'v_hit1200' },
    { key: 'views-tier2', adGroupId: 'g3', adId: '3', name: 'A', status: 'PAUSED',  videoId: 'v_hit1200' },
    { key: 'views-us',    adGroupId: 'g1', adId: '4', name: 'B', status: 'ENABLED', videoId: 'v_1199_old' },
    { key: 'views-tier2', adGroupId: 'g3', adId: '5', name: 'B', status: 'PAUSED',  videoId: 'v_1199_old' },
    { key: 'views-tier2', adGroupId: 'g3', adId: '6', name: 'C', status: 'PAUSED',  videoId: 'v_young' },
    { key: 'views-tier2', adGroupId: 'g3', adId: '7', name: 'D', status: 'PAUSED',  videoId: 'v_already_rescued' },
  ];
  const ytStats = new Map([
    ['v_hit1200',         { viewCount: 1200, publishedAt: new Date(NOW - 60 * H).toISOString() }],
    ['v_1199_old',        { viewCount: 1199, publishedAt: new Date(NOW - 49 * H).toISOString() }],
    ['v_young',           { viewCount: 200,  publishedAt: new Date(NOW - 24 * H).toISOString() }],
    ['v_already_rescued', { viewCount: 500,  publishedAt: new Date(NOW - 72 * H).toISOString() }],
  ]);
  const res = v2.planViews({ ads, ytStats, rescuedSet: new Set(['v_already_rescued']), now: NOW });
  assert.deepStrictEqual(res.pause.map(a => a.adId), ['1', '2']);
  assert.deepStrictEqual(res.enableTier2.map(a => a.adId), ['5']);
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

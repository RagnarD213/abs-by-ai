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

// 2. Auto-add routing (2026-12-13): Demand Gen v2 owns subs-us & subs-tier1 only (1.2K views moved to Video Views Target CPV); GLP-1 skipped
{
  const videos = [
    { id: 'long1111111', title: 'Best Ab Routine', description: 'Workouts', published: new Date(NOW - 2 * H).toISOString(), isShort: false },
    { id: 'shrt2222222', title: 'Quick Core Tip', description: 'Abs', published: new Date(NOW - 1 * H).toISOString(), isShort: true },
    { id: 'drug3333333', title: 'How Much Protein On A GLP-1', description: '', published: new Date(NOW - 1 * H).toISOString(), isShort: true },
  ];
  const adds = v2.planAdds({ videos, existing: new Set(['subs-us:long1111111']), now: NOW, startDate: '2026-12-01', skiplist: { videoIds: [], titlePatterns: [] } });
  assert.strictEqual(adds.length, 2);
  assert.deepStrictEqual(adds[0].keys, ['subs-tier1']);
  assert.deepStrictEqual(adds[1].keys, ['subs-us', 'subs-tier1']);
  assert.strictEqual(v2.TARGETS['views-us'], undefined);
  assert.strictEqual(v2.TARGETS['views-tier1'], undefined);
  assert.strictEqual(v2.TARGETS['views-tier2'], undefined);
  assert.strictEqual(v2.finalUrlFor('subs-us', 'long1111111'),
    'https://sixpackabs.com/?utm_source=google&utm_medium=video_ad&utm_campaign=dgen-subs-us&utm_content=yt-long1111111');
}

// 3. Policy self-healing (2026-12-13): APPROVED_LIMITED or DISAPPROVED enabled ads heal once; healed/paused/approved skipped
{
  const ads = [
    { key: 'subs-us',    adId: '100', videoId: 'v1', status: 'ENABLED', approval: 'APPROVED_LIMITED', topics: ['CLICKBAIT'] },
    { key: 'subs-tier1', adId: '101', videoId: 'v1', status: 'ENABLED', approval: 'DISAPPROVED',      topics: ['CLICKBAIT'] },
    { key: 'subs-us',    adId: '102', videoId: 'v2', status: 'ENABLED', approval: 'APPROVED_LIMITED', topics: ['CLICKBAIT'] },
    { key: 'subs-us',    adId: '103', videoId: 'v3', status: 'PAUSED',  approval: 'APPROVED_LIMITED', topics: ['CLICKBAIT'] },
    { key: 'subs-us',    adId: '104', videoId: 'v4', status: 'ENABLED', approval: 'APPROVED',         topics: [] },
  ];
  const todo = v2.planPolicyHeals({ ads, healedAdIds: new Set(['102']) });
  assert.deepStrictEqual(todo.map(a => a.adId), ['100', '101']);

  // Also verify new lint.js clickbait rules catch the exact Dec 13 phrases
  const { lintLine } = require('./lint.js');
  assert.strictEqual(lintLine("3 Snacks I Cut - Here's Why", 'headline').ok, false);
  assert.strictEqual(lintLine("What I Snack On Instead", 'headline').ok, false);
  assert.strictEqual(lintLine("3 snacks sold as health foods. See why.", 'longHeadline').ok, false);
  assert.strictEqual(lintLine("Calorie Counts For 3 Common Snacks", 'headline').ok, true);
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

// 5. Scheduled budget ramp (Dec 26, 2026 CT -> $20/day each across Views + Subscribers, runs once)
{
  // 2026-12-25 23:59 CT = 2026-12-26T05:59:00Z -> NOT due yet
  const before = new Date('2026-12-26T05:59:00Z');
  assert.strictEqual(v2.centralDateStr(before), '2026-12-25');
  assert.deepStrictEqual(v2.dueBudgetRamps({ now: before, doneIds: new Set() }), []);

  // 2026-12-26 00:01 CT = 2026-12-26T06:01:00Z -> DUE
  const after = new Date('2026-12-26T06:01:00Z');
  assert.strictEqual(v2.centralDateStr(after), '2026-12-26');
  const due = v2.dueBudgetRamps({ now: after, doneIds: new Set() });
  assert.strictEqual(due.length, 1);
  assert.strictEqual(due[0].id, 'budget_ramp_20261226');
  assert.strictEqual(due[0].budgets.length, 6);
  assert.ok(due[0].budgets.every(b => b.amount === 20));

  // Once recorded in Postgres -> NOT due again
  assert.deepStrictEqual(v2.dueBudgetRamps({ now: after, doneIds: new Set(['budget_ramp_20261226']) }), []);
}

// 6. Ghost-slot fix (2027-01-02): paused Top 3 winners auto-reenable; skipped or APPROVED_LIMITED ads cannot hold Top 3 slots
{
  const ads = [
    { key: 'subs-us', adId: '201', videoId: 'skip1111111', status: 'PAUSED',  approval: 'APPROVED',         cost: 20, conversions: 100, publishedAt: new Date(NOW - 20 * D).toISOString(), name: 'Skipped · yt:skip1111111 · 2026-12-09' }, // $0.20 but skipped -> excluded
    { key: 'subs-us', adId: '202', videoId: 'lim22222222', status: 'PAUSED',  approval: 'APPROVED_LIMITED', cost: 20, conversions: 80,  publishedAt: new Date(NOW - 20 * D).toISOString(), name: 'Limited · yt:lim22222222 · 2026-12-09' }, // $0.25 but limited -> excluded
    { key: 'subs-us', adId: '203', videoId: 'win11111111', status: 'PAUSED',  approval: 'APPROVED',         cost: 49, conversions: 114, publishedAt: new Date(NOW - 20 * D).toISOString(), name: 'Ab Wheel · yt:win11111111 · 2026-12-09' }, // $0.43 -> #1 RE-ENABLE
    { key: 'subs-us', adId: '204', videoId: 'win22222222', status: 'PAUSED',  approval: 'APPROVED',         cost: 20, conversions: 46,  publishedAt: new Date(NOW - 20 * D).toISOString(), name: 'Martial Art · yt:win22222222 · 2026-12-09' }, // $0.435 -> #2 RE-ENABLE
    { key: 'subs-us', adId: '205', videoId: 'win33333333', status: 'ENABLED', approval: 'APPROVED',         cost: 12, conversions: 22,  publishedAt: new Date(NOW - 20 * D).toISOString(), name: 'Millionaire · yt:win33333333 · 2026-12-10' }, // $0.545 -> #3 KEEP
    { key: 'subs-us', adId: '206', videoId: 'los44444444', status: 'ENABLED', approval: 'APPROVED',         cost: 15, conversions: 20,  publishedAt: new Date(NOW - 10 * D).toISOString(), name: 'Fourth · yt:los44444444 · 2026-12-11' }, // $0.75 -> #4 PAUSE
  ];
  const res = v2.planSubs({ ads, now: NOW, skiplist: { videoIds: ['skip1111111'], titlePatterns: [] } });
  assert.deepStrictEqual(res.top3.map(c => c.adId), ['203', '204', '205']);
  assert.deepStrictEqual(res.enable.map(a => a.adId), ['203', '204']);
  assert.deepStrictEqual(res.keep.map(a => a.adId), ['205']);
  assert.deepStrictEqual(res.pause.map(a => a.adId), ['206']);
}

console.log('ALL YTADS V2 TESTS PASSED');

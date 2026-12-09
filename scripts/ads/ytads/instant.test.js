'use strict';
// node scripts/ads/ytads/instant.test.js — every new video must reach all seven targets (Dan 2026-10-18; US 2026-11-03; US remarketing 2026-11-07).
const assert = require('assert');
const { missing, keyFor, createOp, finalUrlFor, TARGETS, newAdStatus } = require('./instant.js');

assert.deepStrictEqual(Object.keys(TARGETS), ['tier2', 'tier1', 'us', 'rmktg-site', 'rmktg-yt', 'us-rmktg-site', 'us-rmktg-yt']);
assert.strictEqual(keyFor('24437265255', '201297112505'), 'us-rmktg-site');
assert.strictEqual(keyFor('24437265255', '197223280930'), 'us-rmktg-yt');
assert.strictEqual(keyFor('24316408288', '200887799219'), 'rmktg-site');
assert.strictEqual(keyFor('24316408288', '209156230708'), 'rmktg-yt');
assert.strictEqual(keyFor('24163535721', '206274722584'), 'tier1');
assert.strictEqual(keyFor('24422704023', '201123318425'), 'us');
assert.strictEqual(keyFor('24169507109', '203082125721'), null, 'old paused remarketing campaign is not a target');

const now = new Date('2026-10-25T15:00:00Z');
const v = { id: 'tnzIUH6RW7g', title: "I'm 41. I'm Top 1%.", published: '2026-10-25T14:00:45Z' };
const got = missing({ videos: [v], existing: new Set(['tier2:tnzIUH6RW7g', 'tier1:tnzIUH6RW7g']), now, startDate: '2026-09-03', skiplist: [] });
assert.deepStrictEqual(got[0].keys, ['us', 'rmktg-site', 'rmktg-yt', 'us-rmktg-site', 'us-rmktg-yt']);

const op = createOp({ cid: '1', adGroupId: '2', name: 'n', set: { headlines: ['h'], longHeadlines: ['l'], descriptions: ['d'] },
  template: { businessName: 'SixPackAbs.com', finalUrls: ['u'], logoImages: ['a'], callToActions: ['c'] }, videoAsset: 'x', isShort: false, status: 'PAUSED',
  finalUrls: [finalUrlFor('us', 'tnzIUH6RW7g')] });
assert.strictEqual(op.adGroupAdOperation.create.status, 'PAUSED');
assert.deepStrictEqual(op.adGroupAdOperation.create.ad.finalUrls, ['https://sixpackabs.com/?utm_source=google&utm_medium=video_ad&utm_campaign=dgen-engagement-us&utm_content=yt-tnzIUH6RW7g']);
assert.deepStrictEqual(op.adGroupAdOperation.create.ad.demandGenVideoResponsiveAd.callToActions, [{ asset: 'c' }]);
const release = { id: 'ro28test001', title: 'Got Abs? You need to see this.', published: '2026-11-19T16:00:00Z' };
const onRelease = new Date('2026-11-19T16:01:00Z');
const inputs = { now: onRelease, startDate: '2026-09-03', skiplist: [], existing: new Set() };
assert.deepStrictEqual(missing({ ...inputs, videos: [release] }), []);
assert.strictEqual(missing({ ...inputs, videos: [{ ...release, title: 'Rear Delt Flys' }] }).length, 1);
assert.strictEqual(newAdStatus(new Date('2026-11-19T06:00:00Z')), 'PAUSED');
assert.strictEqual(newAdStatus(onRelease), 'PAUSED');
assert.strictEqual(newAdStatus(new Date('2026-11-21T18:00:00Z')), 'ENABLED');
console.log('instant.test.js: ok');

#!/usr/bin/env node
/* eslint-disable no-console */
'use strict';
/**
 * Unit + Server Integration Tests for New Long-Form YouTube Video Email Broadcaster
 *
 * Covers:
 *   1. Master gate OFF by default & fail-closed when YT_EMAIL_START_DATE is missing
 *   2. Strict video filtering: Shorts (>180s & /shorts/), unlisted/private/upcoming,
 *      back-catalog (< startDate), 20-minute minimum delay, 48-hour max window
 *   3. Recipient hygiene: internal/test exclusions, suppression across users+subscribers,
 *      case-insensitive dedup, `all` vs `subscribers_only` audience modes
 *   4. Zero em-dash/en-dash sanitization & hard lint rejection checks
 *   5. Thumbnail HTTP 200 verification & fallback
 *   6. Postgres deduplication (no double sends) & partial-failure resume
 *   7. Live Express server.js integration: GET/POST /api/unsubscribe upserts suppression
 *      rows for app-only (`users`) contacts and removes them permanently from broadcasts;
 *      /api/yt-email-broadcast/status is dashboard-gated and leaks no addresses.
 *
 * RUN: node scripts/email/yt-broadcast.test.js
 */

const crypto = require('crypto');
const path = require('path');
const { newDb } = require('pg-mem');
const yt = require('./yt-broadcast');

let pass = 0;
let fail = 0;
function check(name, cond, extra) {
  if (cond) {
    pass++;
    console.log(`  ✓ ${name}`);
  } else {
    fail++;
    console.log(`  ✗ ${name}${extra !== undefined ? ' — ' + JSON.stringify(extra) : ''}`);
  }
}

function makeTestPool() {
  const mem = newDb();
  const Pool = mem.adapters.createPg().Pool;
  return new Pool();
}

async function seedTables(pool) {
  await pool.query(`
    CREATE TABLE IF NOT EXISTS subscribers (
      email TEXT PRIMARY KEY,
      subscribed_at TIMESTAMPTZ,
      device_id TEXT,
      source TEXT,
      synced BOOLEAN,
      welcome_step INTEGER,
      welcome_next_at TIMESTAMPTZ,
      welcome_sent_at JSONB,
      unsubscribed BOOLEAN,
      unsubscribed_at TIMESTAMPTZ,
      excluded BOOLEAN,
      deleted_account BOOLEAN,
      extra JSONB NOT NULL DEFAULT '{}',
      updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
    );
    CREATE TABLE IF NOT EXISTS users (
      id SERIAL PRIMARY KEY,
      email TEXT UNIQUE NOT NULL,
      password_hash TEXT NOT NULL DEFAULT 'hash',
      device_id TEXT NOT NULL DEFAULT 'dev',
      created_at TIMESTAMPTZ NOT NULL DEFAULT now()
    );
  `);
  await yt.ensureSchema(pool);
}

function makeYtVideo({
  id = '4a55jDzpPL0',
  title = 'What To Cut To Afford Getting In Shape',
  description = "You're not broke. You're spending your money on the wrong things. Here is what to cut so you can invest in your health.\n\nSee what you'd look like with a six-pack, free:\nhttps://absbyai.com/\n\n1. Bars and clubs\n2. Restaurants\n\nChapters:\n0:00 Intro\n\nWhat would you cut from your budget to make room for your health?\n\n#Fitness #AbsByAI",
  publishedAt = '2026-12-12T15:00:00Z',
  duration = 'PT9M29S',
  privacyStatus = 'public',
  liveBroadcastContent = 'none',
  uploadStatus = 'processed',
} = {}) {
  return {
    id,
    snippet: {
      title,
      description,
      publishedAt,
      liveBroadcastContent,
      thumbnails: {
        maxres: { url: `https://i.ytimg.com/vi/${id}/maxresdefault.jpg` },
        high: { url: `https://i.ytimg.com/vi/${id}/hqdefault.jpg` },
      },
    },
    contentDetails: { duration },
    status: { privacyStatus, uploadStatus },
  };
}

async function runUnitTests() {
  console.log('\n1. Eligibility filtering (Shorts, unlisted, back-catalog, 20m delay, 48h window)');
  const startDateMs = Date.parse('2026-12-12T14:00:00Z');
  const nowMs = Date.parse('2026-12-12T15:25:00Z'); // 25 min after 15:00Z

  const good = makeYtVideo({ publishedAt: '2026-12-12T15:00:00Z', duration: 'PT9M29S', privacyStatus: 'public' });
  check('public long-form video 25m old after startDate is eligible',
    yt.isEligibleVideo(good, { nowMs, startDateMs }).eligible === true);

  const tooNew = makeYtVideo({ publishedAt: '2026-12-12T15:10:00Z' }); // 15 min old
  const rTooNew = yt.isEligibleVideo(tooNew, { nowMs, startDateMs });
  check('video only 15m old is blocked by 20-minute delay', !rTooNew.eligible && rTooNew.reason === 'too_new', rTooNew);

  const exact20 = makeYtVideo({ publishedAt: '2026-12-12T15:05:00Z' }); // 20 min old
  check('video exactly 20m old is eligible',
    yt.isEligibleVideo(exact20, { nowMs, startDateMs }).eligible === true);

  const tooOld = makeYtVideo({ publishedAt: '2026-12-10T15:00:00Z' }); // 48h25m old
  const rTooOld = yt.isEligibleVideo(tooOld, { nowMs, startDateMs: Date.parse('2026-12-01T00:00:00Z') });
  check('video > 48 hours old is blocked', !rTooOld.eligible && rTooOld.reason === 'too_old', rTooOld);

  const backCatalog = makeYtVideo({ publishedAt: '2026-12-12T13:59:59Z' });
  const rBack = yt.isEligibleVideo(backCatalog, { nowMs, startDateMs });
  check('video published before YT_EMAIL_START_DATE is blocked', !rBack.eligible && rBack.reason === 'before_start_date', rBack);

  const short59 = makeYtVideo({ duration: 'PT59S' });
  const rShort59 = yt.isEligibleVideo(short59, { nowMs, startDateMs });
  check('59-second Short is excluded', !rShort59.eligible && rShort59.reason === 'is_short_or_unknown_duration', rShort59);

  const short180 = makeYtVideo({ duration: 'PT3M' });
  const rShort180 = yt.isEligibleVideo(short180, { nowMs, startDateMs });
  check('180-second Short boundary is excluded', !rShort180.eligible && rShort180.reason === 'is_short_or_unknown_duration', rShort180);

  const shortFeed = makeYtVideo({ duration: 'PT5M' });
  const rShortFeed = yt.isEligibleVideo(shortFeed, {
    feedItem: { id: shortFeed.id, url: `https://www.youtube.com/shorts/${shortFeed.id}`, isShort: true },
    nowMs,
    startDateMs,
  });
  check('feed item flagged as /shorts/ is excluded', !rShortFeed.eligible && rShortFeed.reason === 'is_short_feed', rShortFeed);

  const unlisted = makeYtVideo({ privacyStatus: 'unlisted' });
  const rUnlisted = yt.isEligibleVideo(unlisted, { nowMs, startDateMs });
  check('unlisted ad video is excluded', !rUnlisted.eligible && rUnlisted.reason === 'privacy_unlisted', rUnlisted);

  const priv = makeYtVideo({ privacyStatus: 'private' });
  const rPriv = yt.isEligibleVideo(priv, { nowMs, startDateMs });
  check('private video is excluded', !rPriv.eligible && rPriv.reason === 'privacy_private', rPriv);

  const upcoming = makeYtVideo({ liveBroadcastContent: 'upcoming' });
  const rUpcoming = yt.isEligibleVideo(upcoming, { nowMs, startDateMs });
  check('upcoming premiere is excluded', !rUpcoming.eligible && rUpcoming.reason === 'broadcast_upcoming', rUpcoming);

  console.log('\n2. Email copy generation, zero em-dash lint, and Dan voice hygiene');
  const videoWithDashes = {
    id: '4a55jDzpPL0',
    title: 'Cut This — Save $300–500 Every Month',
    description: "You're not broke — you're spending money on the wrong things. Save $300–500 a month and put it toward your health.\n\nSee what you'd look like:\nhttps://absbyai.com\n\nWhat would you cut first?\n\n#Fitness",
  };
  const built = yt.buildBroadcastEmail({
    video: videoWithDashes,
    thumbnailUrl: 'https://i.ytimg.com/vi/4a55jDzpPL0/maxresdefault.jpg',
    recipientEmail: 'reader@gmail.com',
    siteUrl: 'https://absbyai.com',
    unsubSecret: 'unit-secret',
  });
  const lintBuilt = yt.lintBroadcastEmail(built);
  check('generated email passes lint after sanitizing em/en dashes', lintBuilt.ok, lintBuilt.errors);
  check('numeric range en-dash becomes plain hyphen (300-500)', built.subject.includes('300-500'), built.subject);
  check('zero em/en dashes in subject, html, textBody',
    !/[\u2014\u2013]/.test(built.subject + built.previewText + built.html + built.textBody));
  check('topic question extracted into comment invitation',
    built.textBody.includes('What would you cut first?'), built.textBody);
  check('clickable thumbnail and direct watch URL present',
    built.html.includes('href="https://www.youtube.com/watch?v=4a55jDzpPL0"') &&
    built.html.includes('src="https://i.ytimg.com/vi/4a55jDzpPL0/maxresdefault.jpg"'));
  check('List-Unsubscribe headers set for RFC 8058 1-click',
    built.headers['List-Unsubscribe'] === `<${built.unsubUrl}>` &&
    built.headers['List-Unsubscribe-Post'] === 'List-Unsubscribe=One-Click');

  const badEmDash = yt.lintBroadcastEmail({ ...built, textBody: built.textBody + ' — oops' });
  check('lint rejects Unicode em dash', !badEmDash.ok && badEmDash.errors.some(e => /em dash/i.test(e)));
  const badEnDash = yt.lintBroadcastEmail({ ...built, html: built.html + ' – oops' });
  check('lint rejects Unicode en dash', !badEnDash.ok && badEnDash.errors.some(e => /em dash/i.test(e)));
  const badPhrase = yt.lintBroadcastEmail({ ...built, textBody: "Let's be honest, this is good. " + built.textBody });
  check('lint rejects banned AI phrase ("Let\'s be honest")', !badPhrase.ok && badPhrase.errors.some(e => /banned phrase/i.test(e)));
  const badShortsUrl = yt.lintBroadcastEmail({ ...built, watchUrl: 'https://www.youtube.com/shorts/4a55jDzpPL0' });
  check('lint rejects Shorts URL', !badShortsUrl.ok);

  console.log('\n3. Recipient hygiene & audience modes (subscribers + users)');
  const pool = makeTestPool();
  await seedTables(pool);
  await pool.query(`
    INSERT INTO subscribers (email, unsubscribed, excluded, deleted_account) VALUES
      ('sub1@gmail.com', false, false, false),
      ('overlap@gmail.com', false, false, false),
      ('unsub-both@gmail.com', true, false, false),
      ('excluded@gmail.com', false, true, false),
      ('deleted@gmail.com', false, false, true),
      ('fake@example.com', false, false, false),
      ('qa.test@gmail.com', false, false, false),
      ('danrrose@gmail.com', false, false, false),
      ('dan@absbyai.com', false, false, false),
      ('info@sixpackabs.com', false, false, false),
      ('danielrose99@gmail.com', false, false, false),
      ('dan@otherdomain.com', false, false, false)
  `);
  await pool.query(`
    INSERT INTO users (email) VALUES
      ('OVERLAP@gmail.com'),
      ('user-only@gmail.com'),
      ('unsub-both@gmail.com'),
      ('excluded@gmail.com'),
      ('deleted@gmail.com'),
      ('mytestuser@yahoo.com'),
      ('danrrose+app@gmail.com')
  `);

  const aud = await yt.computeAudience(pool);
  check('all audience has exact 3 clean unique recipients',
    JSON.stringify(aud.all) === JSON.stringify(['overlap@gmail.com', 'sub1@gmail.com', 'user-only@gmail.com']), aud.all);
  check('subscribers_only audience has exact 2 clean recipients',
    JSON.stringify(aud.subscribersOnly) === JSON.stringify(['overlap@gmail.com', 'sub1@gmail.com']), aud.subscribersOnly);
  check('unsubscribed/excluded/deleted in subscribers also suppresses matching users row',
    !aud.all.includes('unsub-both@gmail.com') && !aud.all.includes('excluded@gmail.com') && !aud.all.includes('deleted@gmail.com'));
  check('counts report 3 total, 2 subscribersOnly, 1 usersOnly, 1 overlap, 3 suppressed',
    aud.counts.all === 3 && aud.counts.subscribersOnly === 2 && aud.counts.usersOnly === 1 && aud.counts.overlap === 1 && aud.counts.suppressed === 3,
    aud.counts);

  check('resolveBroadcastApiKey picks GAT_RESEND_API_KEY for @sixpackabs.com sender',
    yt.resolveBroadcastApiKey({ RESEND_API_KEY: 're_abs', GAT_RESEND_API_KEY: 're_spa' }, 'Dan Rose <dan@sixpackabs.com>') === 're_spa');
  check('resolveBroadcastApiKey picks YT_EMAIL_RESEND_API_KEY override when set',
    yt.resolveBroadcastApiKey({ RESEND_API_KEY: 're_abs', GAT_RESEND_API_KEY: 're_spa', YT_EMAIL_RESEND_API_KEY: 're_yt' }, 'Dan Rose <dan@sixpackabs.com>') === 're_yt');
  check('resolveBroadcastApiKey picks RESEND_API_KEY for @absbyai.com sender',
    yt.resolveBroadcastApiKey({ RESEND_API_KEY: 're_abs', GAT_RESEND_API_KEY: 're_spa' }, 'Dan from Abs by AI <dan@absbyai.com>') === 're_abs');

  console.log('\n4. Master gate, deduplication, partial retry recovery, and thumbnail fallback');
  let sentCalls = [];
  let failSecondOnce = true;
  const mockFetch = async (url, opts = {}) => {
    const u = String(url);
    if (u.includes('maxresdefault.jpg')) return { ok: false, status: 404, headers: { get: () => '0' } };
    if (u.includes('sddefault.jpg')) return { ok: true, status: 200, headers: { get: () => '45123' } };
    if (u === 'https://api.resend.com/emails') {
      const body = JSON.parse(opts.body);
      const to = body.to[0];
      if (to === 'sub1@gmail.com' && failSecondOnce) {
        failSecondOnce = false;
        return { ok: false, status: 500, text: async () => 'transient error' };
      }
      sentCalls.push({ to, subject: body.subject, idempotencyKey: opts.headers['Idempotency-Key'], body });
      return { ok: true, status: 200, json: async () => ({ id: `re_${sentCalls.length}` }) };
    }
    return { ok: false, status: 404, text: async () => 'not found' };
  };

  const eligibleVid = makeYtVideo({ id: 'AbCdEfGhIjK', publishedAt: '2026-12-12T15:00:00Z' });
  const shortVid = makeYtVideo({ id: 'ShOrTvId123', duration: 'PT45S', publishedAt: '2026-12-12T15:00:00Z' });
  const unlistedVid = makeYtVideo({ id: 'UnLiStEd123', privacyStatus: 'unlisted', publishedAt: '2026-12-12T15:00:00Z' });

  const envDisabled = { YT_EMAIL_BROADCAST_ENABLED: 'false', YT_EMAIL_START_DATE: '2026-12-12T14:00:00Z' };
  const bOff = yt.createYouTubeEmailBroadcaster({
    pool, fetch: mockFetch, env: envDisabled, apiKey: 're_test', sendDelayMs: 0,
    now: () => nowMs,
    fetchFeedVideos: async () => [{ id: eligibleVid.id, isShort: false, url: `https://www.youtube.com/watch?v=${eligibleVid.id}` }],
    fetchLiveVideos: async () => [eligibleVid],
    log: { log() {}, warn() {}, error() {} },
  });
  const offRes = await bOff.sweep();
  check('master gate OFF skips sweep completely', offRes.skipped === true && offRes.reason === 'disabled' && sentCalls.length === 0, offRes);

  const envNoStart = { YT_EMAIL_BROADCAST_ENABLED: 'true' };
  const bNoStart = yt.createYouTubeEmailBroadcaster({
    pool, fetch: mockFetch, env: envNoStart, apiKey: 're_test', sendDelayMs: 0,
    now: () => nowMs,
    fetchFeedVideos: async () => [{ id: eligibleVid.id, isShort: false }],
    fetchLiveVideos: async () => [eligibleVid],
    log: { log() {}, warn() {}, error() {} },
  });
  const noStartRes = await bNoStart.sweep();
  check('enabled without YT_EMAIL_START_DATE fails closed', noStartRes.skipped === true && noStartRes.reason === 'missing_start_date' && sentCalls.length === 0, noStartRes);

  const envOn = {
    YT_EMAIL_BROADCAST_ENABLED: 'true',
    YT_EMAIL_START_DATE: '2026-12-12T14:00:00Z',
    YT_EMAIL_AUDIENCE: 'all',
  };
  const bOn = yt.createYouTubeEmailBroadcaster({
    pool, fetch: mockFetch, env: envOn, apiKey: 're_test', sendDelayMs: 0,
    now: () => nowMs,
    fetchFeedVideos: async () => [
      { id: eligibleVid.id, isShort: false, url: `https://www.youtube.com/watch?v=${eligibleVid.id}` },
      { id: shortVid.id, isShort: false, url: `https://www.youtube.com/watch?v=${shortVid.id}` },
      { id: unlistedVid.id, isShort: false, url: `https://www.youtube.com/watch?v=${unlistedVid.id}` },
    ],
    fetchLiveVideos: async () => [eligibleVid, shortVid, unlistedVid],
    log: { log() {}, warn() {}, error() {} },
  });

  // Pass 1: 2 succeed, 1 fails transiently -> status='partial'
  const r1 = await bOn.sweep();
  check('sweep filters out Short and unlisted, broadcasts only eligible long-form',
    r1.eligible === 1 && r1.results.length === 1 && r1.results[0].videoId === eligibleVid.id, r1);
  check('thumbnail fallback picks HTTP 200 sddefault.jpg when maxresdefault 404s',
    sentCalls.every(c => c.body.html.includes('sddefault.jpg')));
  check('partial failure leaves broadcast partial with 2 sent and 1 failed',
    r1.results[0].status === 'partial' && r1.results[0].sentCount === 2 && r1.results[0].failed === 1, r1.results[0]);

  // Pass 2: resumes ONLY the 1 failed recipient, NEVER re-sends to the first 2!
  const r2 = await bOn.sweep();
  check('second sweep retries ONLY the failed recipient and marks completed',
    r2.results[0].status === 'completed' && r2.results[0].newlySent === 1 && r2.results[0].sentCount === 3, r2.results[0]);
  check('total Resend sends across both passes is exactly 3 (zero duplicates)',
    sentCalls.length === 3 && new Set(sentCalls.map(c => c.to)).size === 3, sentCalls.map(c => c.to));
  check('every send includes Resend Idempotency-Key',
    sentCalls.every(c => /^yt-broadcast\/AbCdEfGhIjK\/[0-9a-f]{24}$/.test(c.idempotencyKey)));

  // Pass 3: already completed -> zero sends
  const r3 = await bOn.sweep();
  check('third sweep skips completed broadcast with zero sends',
    r3.results[0].status === 'already_completed' && sentCalls.length === 3, r3.results[0]);

  // Verify DB tables recorded deliveries cleanly
  const delRows = (await pool.query('SELECT email, resend_id, sent_at, error FROM yt_email_deliveries WHERE video_id = $1 ORDER BY email', [eligibleVid.id])).rows;
  check('yt_email_deliveries has 3 rows, all with resend_id, sent_at, and null error',
    delRows.length === 3 && delRows.every(r => r.resend_id && r.sent_at && r.error === null), delRows);
}

async function runServerIntegrationTests() {
  console.log('\n5. Server integration: /api/unsubscribe upsert for app-only users + gated status endpoint');
  process.env.DATABASE_URL = 'pgmem://yt-broadcast-int';
  process.env.DASH_SECRET = 'yt-test-dash-secret';
  process.env.UNSUBSCRIBE_SECRET = 'yt-test-unsub-secret';
  process.env.RESEND_API_KEY = 're_test_stub';
  process.env.GEMINI_API_KEY = 'dummy';
  process.env.ANTHROPIC_API_KEY = 'dummy';
  process.env.SITE_URL = 'https://absbyai.com';
  process.env.PORT = '3568';
  delete process.env.YT_EMAIL_BROADCAST_ENABLED;
  delete process.env.WELCOME_ENABLED;

  const Module = require('module');
  const realFetch = global.fetch;
  const stubFetch = async (url, opts) => {
    const u = String(url);
    if (u.startsWith('http://localhost') || u.startsWith('http://127.0.0.1')) return realFetch(url, opts);
    return { ok: false, status: 404, json: async () => ({}), text: async () => '' };
  };
  global.fetch = stubFetch;
  const realLoad = Module._load;
  Module._load = function (request) {
    if (request === 'node-fetch') return stubFetch;
    return realLoad.apply(this, arguments);
  };

  const realLog = console.log;
  const realWarn = console.warn;
  console.log = () => {};
  console.warn = () => {};

  const server = require(path.join(process.cwd(), 'server.js'));
  const BASE = `http://localhost:${process.env.PORT}`;

  try {
    for (let i = 0; i < 80; i++) {
      try {
        await server.db.query('SELECT 1 FROM users LIMIT 1');
        const h = await realFetch(BASE + '/health');
        if (h.ok) break;
      } catch (_) {
        await new Promise(r => setTimeout(r, 100));
      }
    }
    await server.subscribersReady;

    // Seed two app-only users (NOT in subscribers)
    await server.db.query(
      "INSERT INTO users (email, password_hash, device_id) VALUES ('apponly1@realmail.org', 'h', 'd1'), ('apponly2@realmail.org', 'h', 'd2')"
    );

    const beforeAud = await yt.computeAudience(server.db);
    console.log = realLog;
    console.warn = realWarn;

    check('app-only users appear in broadcast audience before unsubscribe',
      beforeAud.all.includes('apponly1@realmail.org') && beforeAud.all.includes('apponly2@realmail.org'), beforeAud.all);

    const tok1 = crypto.createHmac('sha256', process.env.UNSUBSCRIBE_SECRET).update('apponly1@realmail.org').digest('hex');
    const rGet = await realFetch(`${BASE}/api/unsubscribe?email=apponly1@realmail.org&token=${tok1}`);
    const htmlGet = await rGet.text();
    check('GET /api/unsubscribe for app-only user returns 200 with zero em dashes',
      rGet.status === 200 && !/[\u2014\u2013]/.test(htmlGet), rGet.status);

    const tok2 = crypto.createHmac('sha256', process.env.UNSUBSCRIBE_SECRET).update('apponly2@realmail.org').digest('hex');
    const rPost = await realFetch(`${BASE}/api/unsubscribe?email=apponly2@realmail.org&token=${tok2}`, { method: 'POST' });
    check('POST /api/unsubscribe (RFC 8058 1-click) for app-only user returns 200', rPost.status === 200, rPost.status);

    const rows = (await server.db.query(
      "SELECT email, unsubscribed, welcome_step, source FROM subscribers WHERE email IN ('apponly1@realmail.org', 'apponly2@realmail.org') ORDER BY email"
    )).rows;
    check('both app-only users were upserted into subscribers with unsubscribed=true',
      rows.length === 2 && rows.every(r => r.unsubscribed === true && r.welcome_step === 5 && r.source === 'unsubscribe'), rows);

    const afterAud = await yt.computeAudience(server.db);
    check('both unsubscribed app-only users are permanently removed from broadcast audience',
      !afterAud.all.includes('apponly1@realmail.org') && !afterAud.all.includes('apponly2@realmail.org'), afterAud.all);

    const statusUnauth = await realFetch(`${BASE}/api/yt-email-broadcast/status`);
    check('/api/yt-email-broadcast/status without X-Dash-Key returns 401', statusUnauth.status === 401, statusUnauth.status);

    const statusAuth = await realFetch(`${BASE}/api/yt-email-broadcast/status`, {
      headers: { 'X-Dash-Key': process.env.DASH_SECRET },
    });
    const statusJson = await statusAuth.json();
    check('/api/yt-email-broadcast/status with X-Dash-Key returns 200, enabled=false, dan@sixpackabs.com sender, zero leaked recipient emails',
      statusAuth.status === 200 && statusJson.ok === true && statusJson.enabled === false
      && statusJson.from === 'Dan Rose <dan@sixpackabs.com>' && statusJson.replyTo === 'dan@sixpackabs.com'
      && !/realmail\.org|apponly/i.test(JSON.stringify(statusJson)),
      statusJson);
  } finally {
    console.log = realLog;
    console.warn = realWarn;
  }
}

(async () => {
  await runUnitTests();
  await runServerIntegrationTests();
  console.log(`\n${fail === 0 ? '✅' : '❌'} ${pass} passed, ${fail} failed`);
  process.exit(fail === 0 ? 0 : 1);
})().catch(e => {
  console.error('TEST HARNESS ERROR:', e && e.stack || e);
  process.exit(1);
});

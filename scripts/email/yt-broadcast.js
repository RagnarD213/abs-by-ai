#!/usr/bin/env node
'use strict';
/**
 * Automated New Long-Form YouTube Video Email Broadcaster (Railway / Resend)
 *
 * Polls Dan's public YouTube uploads every 5 minutes (when YT_EMAIL_BROADCAST_ENABLED=true),
 * verifies each candidate against the live YouTube Data API (public, >180s long-form,
 * publishedAt >= YT_EMAIL_START_DATE, age 20 minutes to 48 hours), verifies the thumbnail
 * returns HTTP 200, lints the email copy (zero em/en dashes, zero banned AI phrases), and
 * sends a short Dan-voice launch email via Resend with Postgres + Resend idempotency.
 *
 * Master gate is OFF by default (`YT_EMAIL_BROADCAST_ENABLED !== 'true'`).
 *
 * CLI usage:
 *   node scripts/email/yt-broadcast.js --preview latest
 *   node scripts/email/yt-broadcast.js --preview <videoId> [--html-out /tmp/preview.html]
 *   node scripts/email/yt-broadcast.js --test-to <email> [--video <videoId>]
 *   node scripts/email/yt-broadcast.js --audience-count
 */

const crypto = require('crypto');
const fs = require('fs');
const { execSync } = require('child_process');
const { fetchVideos: defaultFetchFeedVideos } = require('../ads/ytads/feed');
const { parseIsoDuration } = require('../sixpackabs/feed');

const POLL_INTERVAL_MS = 5 * 60 * 1000;
const MIN_AGE_MS = 20 * 60 * 1000;
const MAX_AGE_MS = 48 * 60 * 60 * 1000;
const SHORT_MAX_SECONDS = 180;
const ADVISORY_LOCK_KEY = 71631221;
const DEFAULT_SEND_DELAY_MS = 600;
const UPSTREAM_TIMEOUT_MS = 20 * 1000;

const TOKEN_URL = 'https://oauth2.googleapis.com/token';
const YT_API = 'https://www.googleapis.com/youtube/v3';
const RESEND_API = 'https://api.resend.com/emails';

const DEFAULT_SITE_URL = 'https://absbyai.com';
const DEFAULT_FROM = 'Dan Rose <dan@sixpackabs.com>';
const DEFAULT_REPLY_TO = 'dan@sixpackabs.com';
const DEFAULT_ADDRESS = 'Abs By AI<br>3520 Cavu Rd.<br>Georgetown, TX 78628';

// Hard phrases Dan cuts from drafts (mirrors scripts/voice/voice_check.py).
const BANNED_PHRASE_PATTERNS = [
  /let'?s be honest/i,
  /here(?:'s| is) the uncomfortable truth/i,
  /honest answer\./i,
  /this is that video/i,
  /quote[ ,-]+unquote/i,
  /\bmy wife\b/i,
  /today we(?:'re| are) talking about/i,
  /to be fair,/i,
  /i know how that sounds/i,
];

function escapeHtml(s) {
  return String(s || '').replace(/[&<>"']/g, c => ({
    '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;',
  }[c]));
}

function normalizeEmail(email) {
  return String(email || '').trim().toLowerCase();
}

function isValidEmail(email) {
  return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(normalizeEmail(email));
}

// Exclude internal/test addresses per standing broadcast hygiene rules.
function isInternalOrTestEmail(email) {
  const s = normalizeEmail(email);
  if (!isValidEmail(s)) return true;
  return /@example\.(com|net|org)$/i.test(s)
    || /test/i.test(s)
    || /^danrrose/i.test(s)
    || /absbyai\.com$/i.test(s)
    || /sixpackabs\.com$/i.test(s)
    || /^danielrose/i.test(s)
    || /^dan@/i.test(s);
}

function normalizeAudience(value) {
  return String(value || 'all').trim().toLowerCase() === 'subscribers_only'
    ? 'subscribers_only'
    : 'all';
}

function unsubToken(email, secret) {
  return crypto.createHmac('sha256', String(secret || 'absbyai-unsub'))
    .update(normalizeEmail(email))
    .digest('hex');
}

function buildUnsubscribeUrl(email, { siteUrl = DEFAULT_SITE_URL, unsubSecret = 'absbyai-unsub' } = {}) {
  const clean = normalizeEmail(email);
  return `${siteUrl.replace(/\/$/, '')}/api/unsubscribe?email=${encodeURIComponent(clean)}&token=${unsubToken(clean, unsubSecret)}`;
}

// Remove any Unicode em dash (\u2014) or en dash (\u2013) without faking it.
// Numeric ranges use a plain hyphen; prose pauses become a comma.
function sanitizeNoDashes(text) {
  let out = String(text || '');
  // Numeric ranges like 300–500 -> 300-500
  out = out.replace(/(\d)\s*[\u2013\u2014]\s*(\d)/g, '$1-$2');
  // Spaced or unspaced em/en dashes in prose -> comma + space
  out = out.replace(/\s*[\u2014\u2013]\s*/g, ', ');
  // Clean up doubled punctuation created by replacement
  out = out.replace(/,\s*,/g, ', ').replace(/:\s*,/g, ': ').replace(/\s{2,}/g, ' ');
  return out.trim();
}

function addressToPlainText(addressHtml) {
  return sanitizeNoDashes(
    String(addressHtml || DEFAULT_ADDRESS)
      .replace(/<br\s*\/?>/gi, '\n')
      .replace(/<[^>]+>/g, '')
  ).split('\n').map(l => l.trim()).filter(Boolean).join('\n');
}

function addressToHtml(addressHtml) {
  return sanitizeNoDashes(
    String(addressHtml || DEFAULT_ADDRESS)
      .replace(/\r?\n/g, '<br>')
  );
}

function isBoilerplateParagraph(p) {
  const s = p.trim();
  if (!s) return true;
  if (/^https?:\/\//i.test(s)) return true;
  if (/https?:\/\//i.test(s) && s.length < 220) return true;
  if (/^see what you'?d look like/i.test(s)) return true;
  if (/^chapters?:/i.test(s)) return true;
  if (/^\d{1,2}:\d{2}\b/.test(s)) return true;
  if (/^this video contains ai/i.test(s)) return true;
  if (/^#[a-z0-9_]+/i.test(s)) return true;
  if (/^part \d+:/i.test(s)) return true;
  if (/^\d+\.\s/.test(s)) return true;
  return false;
}

function trimToSentenceBudget(text, maxChars = 340) {
  const clean = String(text || '').replace(/\s+/g, ' ').trim();
  if (clean.length <= maxChars) return clean;
  const sentences = clean.match(/[^.!?]+[.!?]+/g) || [clean];
  let acc = '';
  for (const s of sentences) {
    const next = acc ? `${acc} ${s.trim()}` : s.trim();
    if (next.length > maxChars && acc) break;
    acc = next;
  }
  if (acc.length <= maxChars) return acc;
  return clean.slice(0, maxChars - 3).replace(/\s+\S*$/, '') + '...';
}

function extractHookFromDescription(description, title) {
  const paras = String(description || '')
    .replace(/\r\n/g, '\n')
    .split(/\n\s*\n/)
    .map(p => p.trim())
    .filter(Boolean);

  for (const raw of paras) {
    if (isBoilerplateParagraph(raw)) continue;
    // Strip inline URLs or hashtags if any slipped into the first paragraph
    const cleaned = sanitizeNoDashes(
      raw
        .replace(/https?:\/\/\S+/g, '')
        .replace(/#[A-Za-z0-9_]+/g, '')
        .replace(/\s+/g, ' ')
        .trim()
    );
    if (cleaned.length >= 25) {
      return trimToSentenceBudget(cleaned, 340);
    }
  }
  const cleanTitle = sanitizeNoDashes(title || '');
  return `I just put up a new video on YouTube: "${cleanTitle}".`;
}

function extractQuestionFromDescription(description) {
  const paras = String(description || '')
    .replace(/\r\n/g, '\n')
    .split(/\n\s*\n/)
    .map(p => p.trim())
    .filter(Boolean);

  for (let i = paras.length - 1; i >= 0; i--) {
    const p = paras[i];
    if (isBoilerplateParagraph(p)) continue;
    if (!/\?/.test(p)) continue;
    const singleLine = sanitizeNoDashes(p.replace(/\s+/g, ' ').trim());
    if (singleLine.length >= 15 && singleLine.length <= 180 && singleLine.endsWith('?')) {
      return singleLine;
    }
  }
  return null;
}

function firstSentence(text, maxChars = 135) {
  const clean = sanitizeNoDashes(String(text || '').replace(/\s+/g, ' ').trim());
  if (!clean) return '';
  const sentences = clean.match(/[^.!?]+[.!?]+/g) || [clean];
  let acc = sentences[0].trim();
  for (let i = 1; i < sentences.length && acc.length < 55; i++) {
    const next = `${acc} ${sentences[i].trim()}`;
    if (next.length > maxChars) break;
    acc = next;
  }
  if (acc.length <= maxChars) return acc;
  return acc.slice(0, maxChars - 3).replace(/\s+\S*$/, '') + '...';
}

function buildBroadcastEmail({
  video,
  thumbnailUrl,
  recipientEmail,
  siteUrl = DEFAULT_SITE_URL,
  unsubSecret = 'absbyai-unsub',
  address = DEFAULT_ADDRESS,
}) {
  const videoId = String(video && video.id || '').trim();
  const watchUrl = `https://www.youtube.com/watch?v=${videoId}`;
  const cleanTitle = sanitizeNoDashes(String(video && video.title || '').trim());
  const subject = cleanTitle;
  const hook = extractHookFromDescription(video && video.description, cleanTitle);
  const previewText = firstSentence(hook, 135) || `New YouTube video: ${cleanTitle}`;
  const question = extractQuestionFromDescription(video && video.description);
  const commentLine = question
    ? `When you watch it, leave a comment on YouTube and tell me: ${question} I read the comments.`
    : 'When you watch it, leave a comment on YouTube and let me know what you think. I read the comments.';

  const unsubUrl = buildUnsubscribeUrl(recipientEmail, { siteUrl, unsubSecret });
  const addrHtml = addressToHtml(address);
  const addrText = addressToPlainText(address);

  const html = `<!doctype html>
<html>
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head>
<body style="margin:0;padding:0;background:#ffffff;color:#111111">
<div style="display:none;max-height:0;overflow:hidden;opacity:0;mso-hide:all">${escapeHtml(previewText)}</div>
<div style="font-family:-apple-system,Segoe UI,Roboto,Helvetica,Arial,sans-serif;font-size:16px;line-height:1.55;color:#111111;max-width:560px;margin:0 auto;padding:24px 16px">
<p style="margin:0 0 16px">Hey,</p>
<p style="margin:0 0 16px">I just posted a new video on YouTube.</p>
<p style="margin:0 0 20px">${escapeHtml(hook)}</p>
<div style="margin:20px 0 14px">
  <a href="${escapeHtml(watchUrl)}" style="text-decoration:none;display:block">
    <img src="${escapeHtml(thumbnailUrl)}" alt="${escapeHtml(cleanTitle)}" width="560" style="width:100%;max-width:560px;height:auto;border-radius:10px;display:block;border:1px solid #e5e5e5">
  </a>
</div>
<p style="margin:0 0 20px"><a href="${escapeHtml(watchUrl)}" style="color:#111111;font-weight:700;text-decoration:underline">Watch "${escapeHtml(cleanTitle)}" on YouTube</a></p>
<p style="margin:0 0 18px">${escapeHtml(commentLine)}</p>
<p style="margin:0 0 8px">Talk soon,<br>Dan</p>
<hr style="border:none;border-top:1px solid #e5e5e5;margin:28px 0 14px">
<p style="font-size:12px;color:#777777;line-height:1.5;margin:0">
You're receiving this because you signed up at absbyai.com or sixpackabs.com.<br>
<a href="${escapeHtml(unsubUrl)}" style="color:#777777">Unsubscribe</a> from these emails at any time.<br>
${addrHtml}
</p>
</div>
</body>
</html>`;

  const textBody = [
    'Hey,',
    '',
    'I just posted a new video on YouTube.',
    '',
    hook,
    '',
    `Watch "${cleanTitle}" on YouTube:`,
    watchUrl,
    '',
    commentLine,
    '',
    'Talk soon,',
    'Dan',
    '',
    '---',
    "You're receiving this because you signed up at absbyai.com or sixpackabs.com.",
    `Unsubscribe: ${unsubUrl}`,
    addrText,
  ].join('\n');

  return {
    videoId,
    title: cleanTitle,
    subject,
    previewText,
    hook,
    question,
    watchUrl,
    thumbnailUrl,
    unsubUrl,
    html,
    textBody,
    headers: {
      'List-Unsubscribe': `<${unsubUrl}>`,
      'List-Unsubscribe-Post': 'List-Unsubscribe=One-Click',
    },
  };
}

function lintBroadcastEmail(emailObj) {
  const errors = [];
  const { subject, previewText, watchUrl, thumbnailUrl, html, textBody, unsubUrl } = emailObj || {};

  if (!subject || !String(subject).trim()) errors.push('subject is empty');
  if (!html || !String(html).trim()) errors.push('html is empty');
  if (!textBody || !String(textBody).trim()) errors.push('textBody is empty');

  const dashFields = [
    ['subject', subject],
    ['previewText', previewText],
    ['html', html],
    ['textBody', textBody],
  ];
  for (const [field, val] of dashFields) {
    if (/[\u2014\u2013]/.test(String(val || ''))) {
      errors.push(`${field} contains a Unicode em dash or en dash`);
    }
  }

  for (const rx of BANNED_PHRASE_PATTERNS) {
    for (const [field, val] of [['subject', subject], ['previewText', previewText], ['textBody', textBody]]) {
      if (rx.test(String(val || ''))) {
        errors.push(`${field} contains banned phrase matching ${rx}`);
      }
    }
  }

  if (!/^https:\/\/www\.youtube\.com\/watch\?v=[A-Za-z0-9_-]{11}$/.test(String(watchUrl || ''))) {
    errors.push(`invalid YouTube watch URL: ${watchUrl}`);
  }
  if (/\/shorts\//i.test(String(watchUrl || ''))) {
    errors.push('watchUrl must never point to YouTube Shorts');
  }
  if (!/^https:\/\/\S+$/.test(String(thumbnailUrl || ''))) {
    errors.push(`invalid thumbnail URL: ${thumbnailUrl}`);
  } else if (!String(html || '').includes(thumbnailUrl)) {
    errors.push('thumbnailUrl is missing from html');
  }

  if (!unsubUrl || !String(html || '').includes(escapeHtml(unsubUrl)) || !String(textBody || '').includes(unsubUrl)) {
    errors.push('unsubscribe URL missing from html or textBody');
  }
  if (!/Georgetown,\s*TX/i.test(String(html || '')) || !/Georgetown,\s*TX/i.test(String(textBody || ''))) {
    if (!/\d+\s+\S+/.test(String(textBody || ''))) {
      errors.push('physical address missing from email');
    }
  }

  return { ok: errors.length === 0, errors };
}

// Strict eligibility check on a live YouTube Data API video resource.
function isEligibleVideo(ytVideo, {
  feedItem = null,
  nowMs = Date.now(),
  startDateMs,
  minAgeMs = MIN_AGE_MS,
  maxAgeMs = MAX_AGE_MS,
} = {}) {
  if (!ytVideo || !ytVideo.id) return { eligible: false, reason: 'missing_video' };
  const status = ytVideo.status || {};
  const snippet = ytVideo.snippet || {};
  const contentDetails = ytVideo.contentDetails || {};

  if (status.privacyStatus !== 'public') {
    return { eligible: false, reason: `privacy_${status.privacyStatus || 'unknown'}` };
  }
  if (snippet.liveBroadcastContent === 'upcoming' || snippet.liveBroadcastContent === 'live') {
    return { eligible: false, reason: `broadcast_${snippet.liveBroadcastContent}` };
  }
  if (['deleted', 'failed', 'rejected'].includes(status.uploadStatus)) {
    return { eligible: false, reason: `upload_${status.uploadStatus}` };
  }
  if (feedItem && (feedItem.isShort || /\/shorts\//i.test(String(feedItem.url || '')))) {
    return { eligible: false, reason: 'is_short_feed' };
  }

  const durationSeconds = parseIsoDuration(contentDetails.duration);
  if (!(durationSeconds > SHORT_MAX_SECONDS)) {
    return { eligible: false, reason: 'is_short_or_unknown_duration', durationSeconds };
  }

  const publishedAt = snippet.publishedAt || null;
  const pubMs = Date.parse(publishedAt || '');
  if (!Number.isFinite(pubMs)) {
    return { eligible: false, reason: 'missing_published_at' };
  }
  if (!Number.isFinite(startDateMs)) {
    return { eligible: false, reason: 'missing_start_date' };
  }
  if (pubMs < startDateMs) {
    return { eligible: false, reason: 'before_start_date', publishedAt };
  }

  const ageMs = nowMs - pubMs;
  if (ageMs < minAgeMs) {
    return { eligible: false, reason: 'too_new', ageMs, publishedAt };
  }
  if (ageMs >= maxAgeMs) {
    return { eligible: false, reason: 'too_old', ageMs, publishedAt };
  }

  return { eligible: true, durationSeconds, publishedAt, ageMs };
}

async function ensureSchema(pool) {
  if (!pool) throw new Error('no database pool');
  const existing = new Set(
    (await pool.query(
      `SELECT table_name FROM information_schema.tables
       WHERE table_schema = 'public'
         AND table_name IN ('yt_email_broadcasts', 'yt_email_deliveries')`
    )).rows.map(r => r.table_name)
  );
  if (!existing.has('yt_email_broadcasts')) {
    await pool.query(`
      CREATE TABLE IF NOT EXISTS yt_email_broadcasts (
        video_id     TEXT PRIMARY KEY,
        title        TEXT NOT NULL,
        published_at TIMESTAMPTZ,
        subject      TEXT NOT NULL,
        html         TEXT NOT NULL,
        text_body    TEXT NOT NULL,
        status       TEXT NOT NULL DEFAULT 'sending',
        sent_count   INTEGER NOT NULL DEFAULT 0,
        created_at   TIMESTAMPTZ NOT NULL DEFAULT now(),
        completed_at TIMESTAMPTZ
      )
    `);
  }
  if (!existing.has('yt_email_deliveries')) {
    await pool.query(`
      CREATE TABLE IF NOT EXISTS yt_email_deliveries (
        video_id  TEXT NOT NULL,
        email     TEXT NOT NULL,
        resend_id TEXT,
        sent_at   TIMESTAMPTZ,
        error     TEXT,
        PRIMARY KEY (video_id, email)
      )
    `);
  }
}

async function computeAudience(pool) {
  if (!pool) throw new Error('no database pool');
  const subRows = (await pool.query(
    'SELECT email, unsubscribed, excluded, deleted_account FROM subscribers'
  )).rows;

  const suppressed = new Set();
  const activeSubscribers = new Set();

  for (const r of subRows) {
    const email = normalizeEmail(r.email);
    if (!email) continue;
    if (r.unsubscribed === true || r.excluded === true || r.deleted_account === true) {
      suppressed.add(email);
      continue;
    }
    if (isInternalOrTestEmail(email)) continue;
    activeSubscribers.add(email);
  }

  let userRows = [];
  try {
    userRows = (await pool.query('SELECT email FROM users')).rows;
  } catch (e) {
    // Allow subscribers-only schemas in minimal tests if users table absent
    if (!/does not exist/i.test(e.message)) throw e;
  }

  const activeUsers = new Set();
  for (const r of userRows) {
    const email = normalizeEmail(r.email);
    if (!email || suppressed.has(email) || isInternalOrTestEmail(email)) continue;
    activeUsers.add(email);
  }

  const combined = new Set([...activeSubscribers, ...activeUsers]);
  let overlap = 0;
  for (const e of activeUsers) if (activeSubscribers.has(e)) overlap++;

  return {
    all: [...combined].sort(),
    subscribersOnly: [...activeSubscribers].sort(),
    counts: {
      all: combined.size,
      subscribersOnly: activeSubscribers.size,
      usersActive: activeUsers.size,
      usersOnly: activeUsers.size - overlap,
      overlap,
      suppressed: suppressed.size,
    },
  };
}

async function getRecipients(pool, { audience = 'all' } = {}) {
  const aud = await computeAudience(pool);
  return normalizeAudience(audience) === 'subscribers_only' ? aud.subscribersOnly : aud.all;
}

function resolveBroadcastApiKey(env, fromAddress) {
  if (env.YT_EMAIL_RESEND_API_KEY) return env.YT_EMAIL_RESEND_API_KEY;
  if (/@sixpackabs\.com\b/i.test(String(fromAddress || '')) && env.GAT_RESEND_API_KEY) {
    return env.GAT_RESEND_API_KEY;
  }
  return env.RESEND_API_KEY;
}

function createYouTubeEmailBroadcaster({
  pool,
  fetch: fetchImpl = global.fetch,
  env = process.env,
  from = env.YT_EMAIL_FROM || DEFAULT_FROM,
  replyTo = env.YT_EMAIL_REPLY_TO || DEFAULT_REPLY_TO,
  siteUrl = env.SITE_URL || DEFAULT_SITE_URL,
  unsubSecret = env.UNSUBSCRIBE_SECRET || env.STRIPE_WEBHOOK_SECRET || env.GITHUB_TOKEN || 'absbyai-unsub',
  address = env.MARKETING_ADDRESS || DEFAULT_ADDRESS,
  apiKey = resolveBroadcastApiKey(env, from),
  now = () => Date.now(),
  sleep = (ms) => new Promise(r => setTimeout(r, ms)),
  sendDelayMs = DEFAULT_SEND_DELAY_MS,
  fetchFeedVideos = null,
  fetchLiveVideos = null,
  log = console,
} = {}) {
  let schemaPromise = null;
  let ytToken = null;
  let ytTokenExpiry = 0;
  let inFlight = false;

  async function requestWithTimeout(url, opts = {}) {
    const ctrl = new AbortController();
    const timer = setTimeout(() => ctrl.abort(), UPSTREAM_TIMEOUT_MS);
    try {
      return await fetchImpl(url, { ...opts, signal: ctrl.signal });
    } finally {
      clearTimeout(timer);
    }
  }

  async function ensureTables() {
    if (!pool) throw new Error('no database pool');
    if (!schemaPromise) {
      schemaPromise = ensureSchema(pool).catch(e => {
        schemaPromise = null;
        throw e;
      });
    }
    return schemaPromise;
  }

  async function getYoutubeAccessToken() {
    if (ytToken && now() < ytTokenExpiry) return ytToken;
    if (!env.GOOGLE_CLIENT_ID || !env.GOOGLE_CLIENT_SECRET || !env.YOUTUBE_REFRESH_TOKEN) {
      throw new Error('YouTube OAuth env vars missing (GOOGLE_CLIENT_ID / GOOGLE_CLIENT_SECRET / YOUTUBE_REFRESH_TOKEN)');
    }
    const res = await requestWithTimeout(TOKEN_URL, {
      method: 'POST',
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
      body: new URLSearchParams({
        client_id: env.GOOGLE_CLIENT_ID,
        client_secret: env.GOOGLE_CLIENT_SECRET,
        refresh_token: env.YOUTUBE_REFRESH_TOKEN,
        grant_type: 'refresh_token',
      }).toString(),
    });
    if (!res.ok) {
      throw new Error(`YouTube OAuth HTTP ${res.status}: ${(await res.text()).slice(0, 200)}`);
    }
    const data = await res.json();
    if (!data.access_token) throw new Error('YouTube token refresh returned no access_token');
    ytToken = data.access_token;
    ytTokenExpiry = now() + (Math.max(120, Number(data.expires_in) || 3600) - 60) * 1000;
    return ytToken;
  }

  async function defaultFetchLiveVideos(videoIds) {
    const ids = [...new Set((videoIds || []).filter(Boolean))];
    if (!ids.length) return [];
    const token = await getYoutubeAccessToken();
    const out = [];
    for (let i = 0; i < ids.length; i += 50) {
      const q = new URLSearchParams({
        part: 'snippet,contentDetails,status',
        id: ids.slice(i, i + 50).join(','),
        maxResults: '50',
      });
      const res = await requestWithTimeout(`${YT_API}/videos?${q}`, {
        headers: { Authorization: `Bearer ${token}` },
      });
      if (!res.ok) {
        throw new Error(`YouTube videos.list HTTP ${res.status}: ${(await res.text()).slice(0, 200)}`);
      }
      const data = await res.json();
      out.push(...(data.items || []));
    }
    return out;
  }

  const loadFeed = fetchFeedVideos || (() => defaultFetchFeedVideos({ fetchImpl, log }));
  const loadLiveVideos = fetchLiveVideos || defaultFetchLiveVideos;

  async function verifyThumbnailUrl(videoId, ytVideo) {
    const thumbs = (ytVideo && ytVideo.snippet && ytVideo.snippet.thumbnails) || {};
    const candidates = [...new Set([
      `https://i.ytimg.com/vi/${videoId}/maxresdefault.jpg`,
      thumbs.maxres && thumbs.maxres.url,
      `https://i.ytimg.com/vi/${videoId}/sddefault.jpg`,
      thumbs.standard && thumbs.standard.url,
      `https://i.ytimg.com/vi/${videoId}/hqdefault.jpg`,
      thumbs.high && thumbs.high.url,
    ].filter(Boolean))];

    for (const url of candidates) {
      try {
        let res = await requestWithTimeout(url, { method: 'HEAD' });
        if (res.status === 405) {
          res = await requestWithTimeout(url, { method: 'GET' });
        }
        if (res.ok) {
          const cl = res.headers && res.headers.get ? Number(res.headers.get('content-length') || '1') : 1;
          if (!Number.isFinite(cl) || cl > 0) return url;
        }
      } catch (_) {
        // Try next candidate
      }
    }
    throw new Error(`No valid HTTP 200 thumbnail found for video ${videoId}`);
  }

  async function withAdvisoryLock(fn) {
    if (!pool || typeof pool.connect !== 'function') return fn();
    let client;
    try {
      client = await pool.connect();
    } catch (_) {
      return fn();
    }
    let locked = false;
    try {
      try {
        const r = await client.query('SELECT pg_try_advisory_lock($1) AS ok', [ADVISORY_LOCK_KEY]);
        locked = !!(r.rows[0] && r.rows[0].ok);
        if (!locked) return { skipped: true, reason: 'locked' };
      } catch (e) {
        // pg-mem does not implement pg_try_advisory_lock; fall through in tests only.
        if (/pg_try_advisory_lock|does not exist/i.test(e.message)) {
          return await fn();
        }
        throw e;
      }
      return await fn();
    } finally {
      if (locked) {
        await client.query('SELECT pg_advisory_unlock($1)', [ADVISORY_LOCK_KEY]).catch(() => {});
      }
      client.release();
    }
  }

  async function sendOneViaResend({ email, rendered, idempotencyKey }) {
    if (!apiKey) throw new Error('RESEND_API_KEY not set');
    const payload = {
      from,
      to: [email],
      reply_to: replyTo,
      subject: rendered.subject,
      html: rendered.html,
      text: rendered.textBody,
      headers: rendered.headers,
    };
    const headers = {
      Authorization: `Bearer ${apiKey}`,
      'Content-Type': 'application/json',
    };
    if (idempotencyKey) headers['Idempotency-Key'] = idempotencyKey;

    let res = await requestWithTimeout(RESEND_API, {
      method: 'POST',
      headers,
      body: JSON.stringify(payload),
    });
    if (res.status === 429) {
      await sleep(1500);
      res = await requestWithTimeout(RESEND_API, {
        method: 'POST',
        headers,
        body: JSON.stringify(payload),
      });
    }
    if (!res.ok) {
      const txt = await res.text().catch(() => '');
      throw new Error(`Resend HTTP ${res.status}: ${txt.slice(0, 240)}`);
    }
    const data = await res.json();
    if (!data || !data.id) throw new Error('Resend returned no email id');
    return data.id;
  }

  async function broadcastVideo(ytVideo, { audience = normalizeAudience(env.YT_EMAIL_AUDIENCE) } = {}) {
    await ensureTables();
    const videoId = ytVideo.id;
    const existing = (await pool.query(
      'SELECT video_id, status, sent_count FROM yt_email_broadcasts WHERE video_id = $1',
      [videoId]
    )).rows[0];

    if (existing && existing.status === 'completed') {
      return { videoId, status: 'already_completed', sentCount: existing.sent_count, skipped: true };
    }

    const thumbnailUrl = await verifyThumbnailUrl(videoId, ytVideo);
    const video = {
      id: videoId,
      title: (ytVideo.snippet && ytVideo.snippet.title) || '',
      description: (ytVideo.snippet && ytVideo.snippet.description) || '',
      publishedAt: (ytVideo.snippet && ytVideo.snippet.publishedAt) || null,
    };

    // Build and lint canonical template before touching the DB or sending.
    const templateRender = buildBroadcastEmail({
      video,
      thumbnailUrl,
      recipientEmail: 'subscriber@placeholder.invalid',
      siteUrl,
      unsubSecret,
      address,
    });
    const templateLint = lintBroadcastEmail(templateRender);
    if (!templateLint.ok) {
      throw new Error(`Broadcast email failed lint for ${videoId}: ${templateLint.errors.join('; ')}`);
    }

    const recipients = await getRecipients(pool, { audience });

    await pool.query(
      `INSERT INTO yt_email_broadcasts (video_id, title, published_at, subject, html, text_body, status, sent_count)
       VALUES ($1, $2, $3, $4, $5, $6, 'sending', 0)
       ON CONFLICT (video_id) DO NOTHING`,
      [videoId, video.title, video.publishedAt, templateRender.subject, templateRender.html, templateRender.textBody]
    );

    // Load already-delivered emails so a resumed run never double-sends.
    const sentRows = (await pool.query(
      'SELECT email FROM yt_email_deliveries WHERE video_id = $1 AND sent_at IS NOT NULL',
      [videoId]
    )).rows;
    const alreadySent = new Set(sentRows.map(r => normalizeEmail(r.email)));

    let newlySent = 0;
    let failed = 0;

    for (const email of recipients) {
      if (alreadySent.has(email)) continue;

      await pool.query(
        `INSERT INTO yt_email_deliveries (video_id, email)
         VALUES ($1, $2)
         ON CONFLICT (video_id, email) DO NOTHING`,
        [videoId, email]
      );

      const rendered = buildBroadcastEmail({
        video,
        thumbnailUrl,
        recipientEmail: email,
        siteUrl,
        unsubSecret,
        address,
      });
      const lint = lintBroadcastEmail(rendered);
      if (!lint.ok) {
        const msg = `lint failed: ${lint.errors.join('; ')}`;
        await pool.query(
          'UPDATE yt_email_deliveries SET error = $3 WHERE video_id = $1 AND email = $2',
          [videoId, email, msg]
        );
        failed++;
        continue;
      }

      const emailHash = crypto.createHash('sha256').update(email).digest('hex').slice(0, 24);
      const idempotencyKey = `yt-broadcast/${videoId}/${emailHash}`;

      try {
        const resendId = await sendOneViaResend({ email, rendered, idempotencyKey });
        await pool.query(
          `UPDATE yt_email_deliveries
             SET resend_id = $3, sent_at = now(), error = NULL
           WHERE video_id = $1 AND email = $2`,
          [videoId, email, resendId]
        );
        alreadySent.add(email);
        newlySent++;
      } catch (e) {
        await pool.query(
          'UPDATE yt_email_deliveries SET error = $3 WHERE video_id = $1 AND email = $2',
          [videoId, email, String(e.message || e).slice(0, 500)]
        );
        log.error(`yt-email-broadcast send failed (${videoId}):`, e.message);
        failed++;
      }

      if (sendDelayMs > 0) await sleep(sendDelayMs);
    }

    const totalSent = Number((await pool.query(
      'SELECT COUNT(*) AS n FROM yt_email_deliveries WHERE video_id = $1 AND sent_at IS NOT NULL',
      [videoId]
    )).rows[0].n);

    if (failed === 0) {
      await pool.query(
        `UPDATE yt_email_broadcasts
           SET status = 'completed', sent_count = $2, completed_at = now()
         WHERE video_id = $1`,
        [videoId, totalSent]
      );
      log.log(`yt-email-broadcast completed ${videoId}: ${totalSent} sent (${audience})`);
      return { videoId, status: 'completed', sentCount: totalSent, newlySent, failed: 0 };
    }

    await pool.query(
      `UPDATE yt_email_broadcasts SET status = 'partial', sent_count = $2 WHERE video_id = $1`,
      [videoId, totalSent]
    );
    log.warn(`yt-email-broadcast partial ${videoId}: ${totalSent} sent, ${failed} failed`);
    return { videoId, status: 'partial', sentCount: totalSent, newlySent, failed };
  }

  async function sweep() {
    if (env.YT_EMAIL_BROADCAST_ENABLED !== 'true') {
      return { skipped: true, reason: 'disabled' };
    }
    if (!pool) return { skipped: true, reason: 'no_database' };
    if (!apiKey) {
      log.warn('yt-email-broadcast: RESEND_API_KEY not set; skipping sweep');
      return { skipped: true, reason: 'no_api_key' };
    }
    const startDateMs = Date.parse(env.YT_EMAIL_START_DATE || '');
    if (!Number.isFinite(startDateMs)) {
      log.warn('yt-email-broadcast: YT_EMAIL_START_DATE not set or invalid; skipping sweep to prevent back-catalog sends');
      return { skipped: true, reason: 'missing_start_date' };
    }
    if (inFlight) return { skipped: true, reason: 'in_flight' };
    inFlight = true;

    try {
      return await withAdvisoryLock(async () => {
        await ensureTables();
        const feedVideos = await loadFeed();
        const feedById = new Map();
        const candidateIds = [];

        for (const fv of (feedVideos || [])) {
          if (!fv || !fv.id) continue;
          feedById.set(fv.id, fv);
          if (fv.isShort || /\/shorts\//i.test(String(fv.url || ''))) continue;
          candidateIds.push(fv.id);
        }

        if (!candidateIds.length) return { skipped: false, checked: 0, broadcasted: [] };

        const liveVideos = await loadLiveVideos(candidateIds);
        const nowMs = now();
        const eligible = [];
        const skippedReasons = {};

        for (const ytVideo of (liveVideos || [])) {
          const check = isEligibleVideo(ytVideo, {
            feedItem: feedById.get(ytVideo.id) || null,
            nowMs,
            startDateMs,
          });
          if (check.eligible) {
            eligible.push(ytVideo);
          } else {
            skippedReasons[ytVideo.id] = check.reason;
          }
        }

        // Process oldest eligible video first so order is deterministic.
        eligible.sort((a, b) => Date.parse(a.snippet.publishedAt) - Date.parse(b.snippet.publishedAt));

        const results = [];
        for (const ytVideo of eligible) {
          try {
            const res = await broadcastVideo(ytVideo);
            results.push(res);
          } catch (e) {
            log.error(`yt-email-broadcast error for ${ytVideo.id}:`, e.message);
            results.push({ videoId: ytVideo.id, status: 'error', error: e.message });
          }
        }

        return { skipped: false, checked: liveVideos.length, eligible: eligible.length, skippedReasons, results };
      });
    } finally {
      inFlight = false;
    }
  }

  async function preview({ videoId = 'latest', recipientEmail = 'preview@example.com' } = {}) {
    let targetVideo = null;

    if (videoId === 'latest') {
      // Prefer the server's public channel feed (or RSS + live YouTube API)
      const feedVideos = await loadFeed();
      const nonShorts = (feedVideos || []).filter(v => v && v.id && !v.isShort && !/\/shorts\//i.test(v.url || ''));
      if (!nonShorts.length) throw new Error('No public long-form videos found in channel feed');
      if (env.GOOGLE_CLIENT_ID && env.GOOGLE_CLIENT_SECRET && env.YOUTUBE_REFRESH_TOKEN) {
        const live = await loadLiveVideos(nonShorts.slice(0, 10).map(v => v.id));
        const longLive = live
          .filter(v => v.status && v.status.privacyStatus === 'public' && parseIsoDuration(v.contentDetails && v.contentDetails.duration) > SHORT_MAX_SECONDS)
          .sort((a, b) => Date.parse(b.snippet.publishedAt) - Date.parse(a.snippet.publishedAt));
        targetVideo = longLive[0] || null;
      }
      if (!targetVideo) {
        // Fallback to public channel.json feed metadata when OAuth vars aren't loaded locally
        const chRes = await requestWithTimeout(`${siteUrl.replace(/\/$/, '')}/api/sixpackabs/channel.json`);
        if (!chRes.ok) throw new Error(`Failed to fetch public channel feed: HTTP ${chRes.status}`);
        const chData = await chRes.json();
        const newest = (chData.videos || []).find(v => v.type === 'long');
        if (!newest) throw new Error('No long-form video found in channel.json');
        targetVideo = {
          id: newest.id,
          snippet: {
            title: newest.title,
            description: newest.description,
            publishedAt: newest.publishedAt,
            thumbnails: { maxres: { url: newest.thumbnails && newest.thumbnails.maxres } },
          },
          contentDetails: { duration: `PT${newest.durationSeconds}S` },
          status: { privacyStatus: 'public' },
        };
      }
    } else if (env.GOOGLE_CLIENT_ID && env.GOOGLE_CLIENT_SECRET && env.YOUTUBE_REFRESH_TOKEN) {
      const live = await loadLiveVideos([videoId]);
      targetVideo = live[0] || null;
      if (!targetVideo) throw new Error(`Video ${videoId} not found via YouTube Data API`);
    } else {
      const chRes = await requestWithTimeout(`${siteUrl.replace(/\/$/, '')}/api/sixpackabs/channel.json`);
      if (!chRes.ok) throw new Error(`Failed to fetch public channel feed: HTTP ${chRes.status}`);
      const chData = await chRes.json();
      const hit = (chData.videos || []).find(v => v.id === videoId);
      if (!hit) throw new Error(`Video ${videoId} not found in public channel feed`);
      targetVideo = {
        id: hit.id,
        snippet: {
          title: hit.title,
          description: hit.description,
          publishedAt: hit.publishedAt,
          thumbnails: { maxres: { url: hit.thumbnails && hit.thumbnails.maxres } },
        },
        contentDetails: { duration: `PT${hit.durationSeconds}S` },
        status: { privacyStatus: 'public' },
      };
    }

    const thumbnailUrl = await verifyThumbnailUrl(targetVideo.id, targetVideo);
    const video = {
      id: targetVideo.id,
      title: (targetVideo.snippet && targetVideo.snippet.title) || '',
      description: (targetVideo.snippet && targetVideo.snippet.description) || '',
      publishedAt: (targetVideo.snippet && targetVideo.snippet.publishedAt) || null,
      durationSeconds: parseIsoDuration(targetVideo.contentDetails && targetVideo.contentDetails.duration),
      privacyStatus: (targetVideo.status && targetVideo.status.privacyStatus) || 'unknown',
    };
    const rendered = buildBroadcastEmail({
      video,
      thumbnailUrl,
      recipientEmail,
      siteUrl,
      unsubSecret,
      address,
    });
    const lint = lintBroadcastEmail(rendered);
    const audienceCounts = pool ? (await computeAudience(pool)).counts : null;

    return { video, rendered, lint, audienceCounts };
  }

  async function sendTest({ videoId = 'latest', toEmail }) {
    const clean = normalizeEmail(toEmail);
    if (!isValidEmail(clean)) throw new Error(`Invalid test recipient email: ${toEmail}`);
    const result = await preview({ videoId, recipientEmail: clean });
    if (!result.lint.ok) {
      throw new Error(`Test email failed lint: ${result.lint.errors.join('; ')}`);
    }
    const resendId = await sendOneViaResend({ email: clean, rendered: result.rendered });
    return { ...result, toEmail: clean, resendId };
  }

  async function status() {
    const enabled = env.YT_EMAIL_BROADCAST_ENABLED === 'true';
    const audience = normalizeAudience(env.YT_EMAIL_AUDIENCE);
    const startDate = env.YT_EMAIL_START_DATE || null;
    let recentBroadcasts = [];
    let audienceCounts = null;
    if (pool) {
      await ensureTables();
      recentBroadcasts = (await pool.query(
        `SELECT video_id, title, published_at, status, sent_count, created_at, completed_at
         FROM yt_email_broadcasts
         ORDER BY created_at DESC LIMIT 10`
      )).rows;
      audienceCounts = (await computeAudience(pool)).counts;
    }
    return { enabled, audience, startDate, from, replyTo, audienceCounts, recentBroadcasts };
  }

  return {
    ensureTables,
    sweep,
    broadcastVideo,
    preview,
    sendTest,
    status,
    verifyThumbnailUrl,
  };
}

// ── CLI Runner ──────────────────────────────────────────────────────────
function loadRailwayEnvFallback() {
  const merged = { ...process.env };
  try {
    const appVars = JSON.parse(execSync('railway variables --json', { encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'] }));
    for (const [k, v] of Object.entries(appVars)) {
      if (!merged[k] && v !== undefined && v !== null) merged[k] = String(v);
    }
  } catch (_) {}
  if (!merged.DATABASE_URL || /railway\.internal/.test(merged.DATABASE_URL)) {
    try {
      const pgVars = JSON.parse(execSync('railway variables --service Postgres --json', { encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'] }));
      if (pgVars.DATABASE_PUBLIC_URL) merged.DATABASE_URL = pgVars.DATABASE_PUBLIC_URL;
    } catch (_) {}
  }
  return merged;
}

async function runCli(argv) {
  const args = argv.slice(2);
  let previewId = null;
  let testTo = null;
  let videoArg = 'latest';
  let htmlOut = null;
  let audienceCountOnly = false;
  let useRailwayEnv = false;

  for (let i = 0; i < args.length; i++) {
    const a = args[i];
    if (a === '--preview') {
      previewId = (args[i + 1] && !args[i + 1].startsWith('--')) ? args[++i] : 'latest';
    } else if (a === '--test-to') {
      testTo = args[++i];
    } else if (a === '--video') {
      videoArg = args[++i];
    } else if (a === '--html-out') {
      htmlOut = args[++i];
    } else if (a === '--audience-count') {
      audienceCountOnly = true;
    } else if (a === '--railway-env') {
      useRailwayEnv = true;
    }
  }

  if (!previewId && !testTo && !audienceCountOnly) {
    console.log([
      'Usage:',
      '  node scripts/email/yt-broadcast.js --preview [latest|<videoId>] [--html-out <file>] [--railway-env]',
      '  node scripts/email/yt-broadcast.js --test-to <email> [--video latest|<videoId>] [--railway-env]',
      '  node scripts/email/yt-broadcast.js --audience-count [--railway-env]',
    ].join('\n'));
    process.exit(1);
  }

  const env = (useRailwayEnv || !process.env.DATABASE_URL) ? loadRailwayEnvFallback() : { ...process.env };
  let pool = null;
  if (env.DATABASE_URL) {
    const { Pool } = require('pg');
    pool = new Pool({
      connectionString: env.DATABASE_URL,
      ssl: /localhost|127\.0\.0\.1|railway\.internal/.test(env.DATABASE_URL)
        ? false
        : { rejectUnauthorized: false },
    });
  }

  try {
    if (audienceCountOnly) {
      if (!pool) throw new Error('DATABASE_URL not available');
      const { counts } = await computeAudience(pool);
      console.log(JSON.stringify({ audienceCounts: counts }, null, 2));
      return;
    }

    const broadcaster = createYouTubeEmailBroadcaster({ pool, env });

    if (testTo) {
      const res = await broadcaster.sendTest({ videoId: videoArg, toEmail: testTo });
      console.log(`Test email sent to ${res.toEmail} (Resend id: ${res.resendId})`);
      console.log(`Video: ${res.video.id} | ${res.video.title}`);
      console.log(`Subject: ${res.rendered.subject}`);
      return;
    }

    const res = await broadcaster.preview({ videoId: previewId });
    if (htmlOut) {
      fs.writeFileSync(htmlOut, res.rendered.html, 'utf8');
    }

    console.log('=== YOUTUBE LONG-FORM EMAIL PREVIEW ===');
    console.log(`Video ID:        ${res.video.id}`);
    console.log(`Title:           ${res.video.title}`);
    console.log(`Published At:    ${res.video.publishedAt}`);
    console.log(`Duration:        ${res.video.durationSeconds}s`);
    console.log(`Privacy:         ${res.video.privacyStatus}`);
    console.log(`From:            ${env.YT_EMAIL_FROM || DEFAULT_FROM}`);
    console.log(`Reply-To:        ${env.YT_EMAIL_REPLY_TO || DEFAULT_REPLY_TO}`);
    console.log(`Subject:         ${res.rendered.subject}`);
    console.log(`Preview Text:    ${res.rendered.previewText}`);
    console.log(`Thumbnail (200): ${res.rendered.thumbnailUrl}`);
    console.log(`Watch URL:       ${res.rendered.watchUrl}`);
    console.log(`Lint Passed:     ${res.lint.ok}${res.lint.errors.length ? ' (' + res.lint.errors.join('; ') + ')' : ''}`);
    if (res.audienceCounts) {
      console.log(`Audience (all):  ${res.audienceCounts.all} unique external recipients (${res.audienceCounts.subscribersOnly} active subscribers + ${res.audienceCounts.usersOnly} app-only users; ${res.audienceCounts.overlap} overlap; ${res.audienceCounts.suppressed} suppressed)`);
    }
    if (htmlOut) {
      console.log(`HTML saved to:   ${htmlOut}`);
    }
    console.log('\n--- PLAIN TEXT BODY ---');
    console.log(res.rendered.textBody);
    console.log('\n--- HTML BODY ---');
    console.log(res.rendered.html);
  } finally {
    if (pool) await pool.end();
  }
}

if (require.main === module) {
  runCli(process.argv).catch(e => {
    console.error('ERROR:', e.message);
    process.exit(1);
  });
}

module.exports = {
  POLL_INTERVAL_MS,
  MIN_AGE_MS,
  MAX_AGE_MS,
  SHORT_MAX_SECONDS,
  ADVISORY_LOCK_KEY,
  normalizeEmail,
  isValidEmail,
  isInternalOrTestEmail,
  normalizeAudience,
  unsubToken,
  buildUnsubscribeUrl,
  sanitizeNoDashes,
  extractHookFromDescription,
  extractQuestionFromDescription,
  buildBroadcastEmail,
  lintBroadcastEmail,
  isEligibleVideo,
  ensureSchema,
  computeAudience,
  getRecipients,
  resolveBroadcastApiKey,
  createYouTubeEmailBroadcaster,
};

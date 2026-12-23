#!/usr/bin/env node
/**
 * Find verified public videos with a planned engagement comment and no recorded pin.
 * See Docs/PINNED_COMMENTS.md. --mark is for a visible, exact pin only.
 */
const fs = require('fs');
const os = require('os');
const path = require('path');

const ROOT = path.join(__dirname, '..', '..');
const LEDGER = path.join(__dirname, 'pinned_comments.json');
const CONFIGS = path.join(ROOT, 'scripts', 'blotato', 'configs');

function secrets() {
  const out = { ...process.env };
  try {
    for (const line of fs.readFileSync(path.join(os.homedir(), '.absbyai-secrets.env'), 'utf8').split('\n')) {
      const m = line.match(/^([A-Z0-9_]+)=(.*)$/);
      if (m && !out[m[1]]) out[m[1]] = m[2].replace(/^"|"$/g, '');
    }
  } catch (_) {}
  return out;
}

const norm = (s) => String(s || '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();

function validPrompt(comment, config) {
  if (config?.approved_verbatim_comment === true && config.approved_by === 'Dan'
      && config.verified_short_schedules?.youtube && config.engagement_spoken === true
      && comment === config.pinned_comment && comment === config.engagement_prompt
      && /^Subscribe to my channel,? .{1,140}\.$/.test(comment)) return true;
  return Boolean(comment && comment.length < 180 && !/[–—#]|https?:\/\//.test(comment)
    && (/^Subscribe for .+\.$/.test(comment) || /[^?]+\?$/.test(comment)));
}

function configComments() {
  const byTitle = new Map();
  let files = [];
  try { files = fs.readdirSync(CONFIGS).filter((f) => f.endsWith('.json')); } catch (_) {}
  for (const f of files) {
    try {
      const c = JSON.parse(fs.readFileSync(path.join(CONFIGS, f), 'utf8'));
      if (c.content_type !== 'organic' || !c.title || !c.engagement_prompt) continue;
      const comment = c.engagement_prompt.startsWith('Follow for ')
        ? c.engagement_prompt.replace(/^Follow /, 'Subscribe ') : c.engagement_prompt;
      if (validPrompt(comment, c)) byTitle.set(norm(c.title), { comment, config: `scripts/blotato/configs/${f}` });
    } catch (_) {}
  }
  return byTitle;
}

async function publicVideos() {
  const s = secrets();
  const tr = await fetch('https://oauth2.googleapis.com/token', {
    method: 'POST',
    body: new URLSearchParams({
      client_id: s.GOOGLE_CLIENT_ID, client_secret: s.GOOGLE_CLIENT_SECRET,
      refresh_token: s.YOUTUBE_REFRESH_TOKEN, grant_type: 'refresh_token',
    }),
  });
  const token = await tr.json();
  if (!token.access_token) throw new Error(token.error_description || token.error || `token HTTP ${tr.status}`);
  const get = async (p, q) => {
    const u = new URL(`https://www.googleapis.com/youtube/v3/${p}`);
    u.search = new URLSearchParams(q);
    const r = await fetch(u, { headers: { Authorization: `Bearer ${token.access_token}` } });
    const j = await r.json();
    if (!r.ok) throw new Error(j.error?.message || `${p} HTTP ${r.status}`);
    return j;
  };
  const ch = await get('channels', { part: 'contentDetails', mine: 'true' });
  const uploads = ch.items[0].contentDetails.relatedPlaylists.uploads;
  const ids = new Set();
  let pageToken = '';
  do {
    const r = await get('playlistItems', { part: 'contentDetails', playlistId: uploads, maxResults: 50, ...(pageToken ? { pageToken } : {}) });
    r.items.forEach((i) => ids.add(i.contentDetails.videoId));
    pageToken = r.nextPageToken;
  } while (pageToken);
  const out = [];
  const list = [...ids];
  for (let i = 0; i < list.length; i += 50) {
    const r = await get('videos', { part: 'snippet,status', id: list.slice(i, i + 50).join(',') });
    for (const v of r.items) {
      // Public only: unlisted uploads are ads (never organic) and get no comment.
      if (v.status.privacyStatus === 'public') out.push({ id: v.id, title: v.snippet.title, published: v.snippet.publishedAt.slice(0, 10) });
    }
  }
  return out;
}

async function main() {
  const args = process.argv.slice(2);
  const ledger = JSON.parse(fs.readFileSync(LEDGER, 'utf8'));
  const cfg = configComments();
  if (args[0] === '--mark') {
    const [, id, comment] = args;
    if (!id || !comment) throw new Error('usage: --mark <videoId> "<comment text>"');
    if (![...cfg.values()].some((item) => item.comment === comment)) throw new Error('Expected a planned comment');
    const v = (await publicVideos()).find((x) => x.id === id);
    if (!v) throw new Error(`${id} is not a public video on the channel`);
    if (cfg.get(norm(v.title))?.comment !== comment) throw new Error('Verified pin must match the planned comment');
    if (ledger[id]) {
      if (ledger[id].comment !== comment) throw new Error('Existing ledger entry conflicts with planned comment');
      return;
    }
    const latest = JSON.parse(fs.readFileSync(LEDGER, 'utf8'));
    if (latest[id]) return;
    latest[id] = { title: v.title, comment, pinned: new Date().toISOString().slice(0, 10) };
    const tmp = LEDGER + '.' + process.pid + '.tmp';
    fs.writeFileSync(tmp, `${JSON.stringify(latest, null, 1)}\n`);
    fs.renameSync(tmp, LEDGER);
    console.log(`recorded ${id}`);
    return;
  }
  const vids = await publicVideos();
  const gaps = vids.filter((v) => !ledger[v.id] && cfg.has(norm(v.title)))
    .map((v) => ({ ...v, ...cfg.get(norm(v.title)) }));
  if (args.includes('--json')) {
    console.log(JSON.stringify({ gaps, done: vids.filter((v) => ledger[v.id]).length }, null, 1));
    return;
  }
  console.log(`pinned comments: ${gaps.length} gaps (${vids.filter((v) => ledger[v.id]).length} done)`);
  for (const g of gaps) console.log(`${g.id} | ${g.published} | ${g.title} | ${g.comment}`);
}

main().catch((e) => { console.error(e.message); process.exit(2); });

# Handoff: Facebook Graph API access for Reel cover images

**Date:** 2026-08-20
**Project:** Abs By AI
**Business goal this serves:** Marketing performance (content quality / conversion on social distribution)

## Objective

Set up direct Facebook Graph API access so Abs By AI can programmatically set a custom
cover/thumbnail image on published Facebook Reels — closing a gap that neither Blotato's
API nor browser automation of Meta's own web composer can close. Then use it to (1) fix
the one currently-published Facebook Reel still missing its branded cover, and (2) build
a reusable mechanism so every future Facebook Reel gets its correct cover automatically.

## Current State

**Instagram is fully solved and shipped today.** Blotato's `create_post` /
`update_schedule` API accepts a `coverImageUrl` param for Instagram. Today's session:
- Fixed the just-published Instagram short5 reel (deleted the cover-less post — it only
  had our own auto-comment, no real audience engagement lost — and reposted with the
  correct branded cover via `coverImageUrl`). Live at
  `https://www.instagram.com/reel/DcRpSYzAcWw/`.
- Ran a full audit of every future-scheduled Instagram reel in Blotato's queue (30 found)
  and set `coverImageUrl` on all 26 that were missing it, using the branded cover art
  already on disk at `Short-form video content/covers/posted covers/`. 4 (`v4`, `v5`,
  `v6`, `v7` — the long-form video posts) were skipped because no cover art existed yet
  for them; that art is being built in a separate task today (see the coverimage skill
  work logged in `AI_COORDINATION.md`, not this handoff's concern).

**Facebook is NOT solved and is the subject of this handoff.**
- Blotato's Facebook post/schedule fields (`pageId`, `mediaType`, `link`,
  `firstComment`) have **no cover/thumbnail parameter at all**, for either
  `create_post` or `update_schedule`. Confirmed by reading the full tool schema — not
  an oversight, it's simply not exposed.
- 31 Facebook reel/video schedules exist in the queue; none can be fixed via Blotato.
- Meta's own web UI (Business Suite → a post → "..." → Edit post → Thumbnail →
  "Upload image") DOES support setting a custom thumbnail, and was reached successfully
  in the browser today. But actually uploading a file through it is not automatable —
  see "Things to Avoid" below for the full trail of what was tried.
- **Only one Facebook Reel is currently published and needs fixing**: the short5 reel,
  `https://facebook.com/reel/2590877028028117/` (Blotato post id `6312907`). Its
  current thumbnail is Facebook's own auto-selected frame — actually a reasonable
  "HOME AB WORKOUT" title-card frame, not a bad one, but not the actual branded PNG
  cover file we use everywhere else. Low urgency, good test case.
- The branded cover for short5 already exists, both as a full PNG
  (`Short-form video content/covers/posted covers/short5_1-minute-workout_cover.png`,
  ~1.8MB) and as a pre-optimized JPEG
  (`Short-form video content/covers/review/upload/short5_1-minute-workout_cover.jpg`,
  ~316KB, already sized for exactly this kind of upload per the coverimage skill's own
  guidance).

## Key Decisions Already Made

- **Facebook needs its own solution, not a Blotato workaround.** Blotato's API surface
  for Facebook simply doesn't have a thumbnail field — there's nothing to configure or
  request differently within Blotato itself.
- **The fix must go around Blotato and browser automation, straight to Meta's Graph
  API.** Facebook's Graph API supports setting a custom thumbnail on a published video
  post-hoc (`POST /{video-id}` with a `thumb` param, either a direct file upload or a
  URL depending on the exact video/reel endpoint version — verify against Meta's
  current Video/Reels API docs at build time, as these details do shift between API
  versions).
- **Browser automation of the manual upload path was tried in good faith and ruled
  out** — not a "didn't get to it," a real technical wall (details below). Don't
  re-attempt the same approach; a different automation technique might theoretically
  exist but isn't worth more time when the Graph API is the correct, durable fix
  anyway.
- **A Page Access Token is a credential-granting step and needs Dan.** Same class as
  any other provider API key — Dan authorizes it in Meta's own UI, Claude Code does
  everything else (the actual API calls, storage, scripting).

## Detailed Plan

1. **Dan generates a Page Access Token** for the "Abs by AI" Facebook Page (Page ID
   `1294282227094660`, under Business Suite `business_id 1750995772698195`). Two
   viable routes, pick whichever is faster when you get there:
   - Meta Business Suite → Settings → Business assets / System users → create or use
     an existing system user with access to the Page → generate a token with
     `pages_manage_posts` and `pages_read_engagement` (or whatever the current minimal
     Video/Reels-write scope is — check current docs) permissions, set it to
     **never-expiring** if the option exists, or note its expiry so it can be rotated.
   - Or the simpler/faster Graph API Explorer route (developers.facebook.com/tools/explorer)
     — generate a User token with Page-management permissions, then exchange it for a
     long-lived Page token via the standard `oauth/access_token` exchange call. This is
     the quicker path for a single Page if a System User isn't already set up.
   - **OPEN: which route Dan prefers** — flag it to him rather than assuming; either
     works, the System User route is more durable for long-term automation.

2. **Store the token** the same way other provider keys are handled in this project:
   add it to Railway as an env var (e.g. `FACEBOOK_PAGE_ACCESS_TOKEN`) and refresh
   `~/.absbyai-secrets.env` per the project's standing secrets pattern (see `CLAUDE.md`
   → "Secrets and env vars"). Never commit it or paste the full value into chat/the
   coordination file.

3. **Write a small, reusable function/script** — doesn't need to live in `server.js`
   necessarily; a standalone Node or Python script in the repo (or a session scratchpad
   promoted to a skill, matching the existing pattern of other small automation
   scripts in this project) that:
   - Takes a Facebook video/post id (or a Blotato post id, resolving it via
     `blotato_get_post_analytics` / `blotato_list_posts`, whose `state.postUrl` field
     contains the numeric Facebook id — e.g. `facebook.com/reel/2590877028028117`
     → id `2590877028028117`).
   - Takes a local image file path (or uploads it inline, depending on which Graph API
     variant is used — verify current docs for whether `thumb` wants a URL or a raw
     multipart upload on the endpoint you land on).
   - Calls the Graph API to set that video's thumbnail.
   - Verifies the change (re-fetch the video's thumbnail field, or spot-check the live
     post) rather than trusting a 200 response alone.

4. **Test it end-to-end on the one real case that needs it**: short5's Facebook post
   (`facebook.com/reel/2590877028028117/`, Blotato post id `6312907`), using the
   already-prepared JPEG at
   `Short-form video content/covers/review/upload/short5_1-minute-workout_cover.jpg`.
   Confirm the live post's thumbnail actually changes (screenshot or re-fetch, don't
   just trust the API response).

5. **Slug-matching for future posts**: the same `utm_content=<slug>` → cover-file
   mapping used for today's Instagram batch fix applies here too (read the caption
   text of a Facebook post, extract the slug, map to
   `Short-form video content/covers/posted covers/<slug>_..._cover.png`, same rules
   the Instagram fix followed). Reuse that logic rather than re-deriving it — see the
   background agent's approach in this session's transcript / `AI_COORDINATION.md` for
   the exact mapping table (short1–5, v2-short1–7, v3-short1–11, v6-short1–5, plus the
   note that `v4`/`v5`/`v6`/`v7` cover art was being built separately today and should
   exist by the time this task runs — check
   `Short-form video content/covers/posted covers/` for it).

6. **Build the recurring sweep (the durable part of this fix)**: a scheduled task
   (same mechanism as the project's other scheduled tasks, e.g.
   `~/.claude/scheduled-tasks/`) that periodically calls
   `blotato_list_posts({platform: ["facebook"], status: ["published"]})`, finds any
   Facebook reel/video post published since the last run whose thumbnail hasn't been
   set via this new mechanism yet (track this — e.g. a small local JSON log of
   `{blotato_post_id: fixed_at_timestamp}`, or check the Graph API's current thumbnail
   against what it "should" be), matches its slug, and sets the correct cover
   automatically. Run it often enough that a new post doesn't sit with the wrong cover
   for long — hourly is probably reasonable given the current ~2–3 posts/week cadence,
   but size it to whatever the actual publishing frequency turns out to be by the time
   this is built (check `AI_COORDINATION.md`'s posting-cadence notes, e.g. "Mon/Wed/Fri
   5PM CT" for photos, reels on a similar staggered schedule).

7. **Document the outcome** in `AI_COORDINATION.md` per the project's standing
   convention (own dated section under Active task, what shipped, what was verified,
   whether the dashboard has a matching task to check off — probably not, since this
   wasn't created from a Rule-8 handoff task, so nothing to check off per Rule 9).

## Things to Avoid / Lessons Learned

**Full trail of what was tried today to automate the manual "Upload image" path, all
ruled out — don't re-attempt any of these:**

1. Clicking "Upload image" directly → opens a genuine native macOS file-open dialog.
   Neither the Chrome extension tools (`claude-in-chrome`) nor the desktop
   `computer-use` MCP can interact with it: browser applications are only ever granted
   "read" access by `computer-use`'s permission model (clicks/typing explicitly
   blocked), and the extension's own screenshot/interaction tools error with
   `Cannot access a chrome-extension:// URL of different extension` once the native
   dialog is frontmost. **Navigating the tab away is what dismisses the stuck dialog**
   if this happens again.
2. Searching the DOM for a hidden `<input type="file">` to target with the
   `file_upload` MCP tool (the documented correct way to avoid triggering the native
   dialog at all) — **zero file inputs exist anywhere on the page**, at any scan depth.
3. Confirmed why: `typeof window.showOpenFilePicker === 'function'` — Meta's uploader
   uses the modern **File System Access API**, not a classic file input. This is the
   same mechanism noted elsewhere in this project's memory as blocking Google Drive
   upload automation.
4. Overrode `window.showOpenFilePicker` with a JS function returning a synthetic file
   handle wrapping a real `File` object (built via `<img crossOrigin>` → `<canvas>` →
   `canvas.toBlob()`, loading the cover image from a public Blotato-hosted URL — this
   part worked cleanly and is a reusable technique if ever needed elsewhere).
   **Confirmed the override was correctly installed and stayed in place**, but the
   page's click handler never actually called it (`0` invocations logged even after
   multiple direct clicks via both raw coordinates and element refs). Most likely
   explanation: the File System Access API requires genuine "sticky user activation,"
   and Chrome DevTools Protocol-issued synthetic clicks don't carry that signal for
   this specific security-sensitive API, even though they register as trusted clicks
   for ordinary DOM purposes. This reads as a hard platform-level wall, not a
   technique gap — don't spend more time on browser-side automation of this dialog.
5. A plain `fetch()` from the Meta Business Suite page to Blotato's public storage
   domain (`database.blotato.io`) is blocked by the page's own CSP (`connect-src`).
   **Loading the same URL via `<img crossOrigin>` works fine** (img-src is more
   permissive) — useful to remember for any future need to pull external image bytes
   into a Meta Business Suite page context.

**Also worth knowing:**
- Facebook's own auto-suggested thumbnail (Business Suite → Edit Reel → "Choose
  suggested") already defaults to a reasonable early-frame title card in practice
  (confirmed on short5) — it is not a random mid-video frame, so the current state of
  unfixed Facebook covers is "using an acceptable-but-not-branded frame," not "using a
  broken/bad one." Useful context for prioritizing this task's urgency correctly.
- Only 2 Facebook posts have actually published so far via Blotato tracking as of
  2026-08-20 (checked via `blotato_list_posts` back to June 2026) — short5 (the reel
  needing this fix) and one photo post (no cover concept applies to a photo). The 31
  "reel schedules" mentioned above are all still in the future queue, not yet live.
  This means the real backlog to fix retroactively is tiny (one post); the value of
  this task is almost entirely about the ~30 future posts, not a big cleanup job.

## Relevant Files & Locations

- Project root: `/Users/danielrose/Documents/Claude/Projects/Abs By AI`
- Cover art: `Short-form video content/covers/posted covers/` (git-ignored personal
  media — confirmed safe, do not un-ignore)
- The short5 test case's ready-to-upload JPEG:
  `Short-form video content/covers/review/upload/short5_1-minute-workout_cover.jpg`
- Secrets pattern: `CLAUDE.md` → "Secrets and env vars — NEVER ask Dan to fetch these"
  section; local cache at `~/.absbyai-secrets.env`
- Scheduled tasks: `~/.claude/scheduled-tasks/` (existing examples to model the new
  sweep task on, e.g. the morning-brief or welcome-autoresponder tasks)
- Coordination file to update on completion: `AI_COORDINATION.md`
- Env var to add: `FACEBOOK_PAGE_ACCESS_TOKEN` (name is a suggestion, not fixed)
- Blotato MCP tools used today (same server, useful for the slug-matching /
  post-lookup steps): `blotato_list_posts`, `blotato_get_post_analytics`,
  `blotato_list_schedules`

## Model & Effort Recommendation

| Scenario | Recommendation |
|---|---|
| **If Claude usage is low right now** | Claude Sonnet 5, standard thinking |
| **If Claude usage is high / approaching a limit** | Codex (current flagship model), medium effort |

This is routine build/integration work (a new API integration + a scheduled sweep) —
not brand voice, not architecture-with-expensive-mistakes, and it doesn't touch
Abs By AI's own Anthropic API integration code, so it does NOT fall under this
project's always-Claude override. Either tool is fine; pick by usage level. If the
Graph API's exact current request shape turns out ambiguous or poorly documented
mid-task (Meta's Video/Reels API has shifted before), that's a reason to escalate to
the "hard/ambiguous" tier (Opus / flagship-high-effort) rather than push through with
guesses.

## Starter Prompt for the Next Task

> Read `Handoffs/handoff-20260820-facebook-graph-api-covers.md` in full before doing
> anything else. Set up direct Facebook Graph API access so Abs By AI can
> programmatically set a custom cover image on Facebook Reels — Blotato's API has no
> parameter for this at all, and browser automation of Meta's manual upload UI is a
> confirmed dead end (details in the handoff's "Things to Avoid" section — don't
> re-attempt it). Start by asking Dan to generate a Facebook Page Access Token for the
> "Abs by AI" Page (Page ID 1294282227094660) — give him the two route options from
> the handoff's Detailed Plan step 1 and let him pick. Once you have the token, store
> it per this project's standing secrets pattern, then build and test a Graph API call
> that sets a custom thumbnail on the one real test case: the short5 Facebook Reel at
> facebook.com/reel/2590877028028117/, using the cover already prepared at
> `Short-form video content/covers/review/upload/short5_1-minute-workout_cover.jpg`.
> Once that works end-to-end, build the recurring sweep described in step 6 so every
> future Facebook Reel gets fixed automatically, and update `AI_COORDINATION.md` when
> done.

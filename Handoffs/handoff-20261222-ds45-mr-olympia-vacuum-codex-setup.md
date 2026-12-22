CONTENT | Mr. Olympia Shows The Vacuum. Here's How To Do It At Home. (DS-45) | Dedicated Short setup | Codex on M6

# CONTENT | Mr. Olympia Shows The Vacuum. Here's How To Do It At Home. | Dedicated Short setup (DS-45)

Dan starts this separate Codex session on the M6. Use **GPT-6.3 Astra at High effort, Standard speed** (newest GPT model live in `~/.codex/models_cache.json`, fitting both cover design and organic `/video-setup`). Name the session `SFC DS-45 Setup`. **Start now with the blind 8-option reaction cover review, then stop for Dan's pick before any upload or Blotato scheduling.** Keep the approved edit locked.

## Approval and approved files

Dan approved the Round 2 off-the-cuff cut on December 22, 2026:

> Approved. Proceed to setup

Edit Queue status is `finalized` (rev 8, `Handoffs/video-editing/00-MASTER.md` updated). No cover pick, Blotato config, platform schedule, or waitlist entry exists yet for `DS-45` (verified against `Docs/SHORTS_RELEASE_CALENDAR.md`, `Docs/RELEASE_LEDGER.md`, and `scripts/blotato/video_waitlist.json`; note `SL-11 A/B/C` are separate vacuum Shorts from `RO-02`, so do not confuse them with `DS-45`). Check live Blotato and local records for any duplicate before creating anything.

M6 project root: `/Users/danrrose/Projects/Claude/Projects/Abs By AI`

- **Approved Master (M6):** `Short-form video content/Mr Olympia Vacuum - DS-45/Mr Olympia Vacuum SFC R2 - off the cuff.mp4`
  - Bytes: `73,657,298`
  - SHA-256: `076abfaef9814f43e97f1bc7d52dbf63817e3eae2258fb571e2318d37602664e`
- **Approved Subtitles (M6):** `Short-form video content/Mr Olympia Vacuum - DS-45/Mr Olympia Vacuum SFC R2 - off the cuff.srt`
  - Bytes: `3,533`
  - SHA-256: `a020c9749d1b960a0d28245110afb69f433421e38e00b9e6e9d3564ab8949151`
- **Approval receipt:** `Short-form video content/Mr Olympia Vacuum - DS-45/EDIT-APPROVAL.json`
- **Independent review & gate stamps:** adjacent `Mr Olympia Vacuum SFC R2 - off the cuff - independent review.md` (`VERDICT: SHIP`, Opus 5.5 `ra-reviewer`), `.audio_gate.json` (`12/12 PASS`), `.deliver_gate.json` (`36 passed`), `- audio AB.mp4`, `notes-mr-olympia-vacuum-sfc-r2.md`, and `recipe-r2/`.
- **Verified Backups (all 3 copies already completed and hash/byte-verified 2026-12-22):**
  1. Project folder (M6): above.
  2. Extreme drive (M2): `/Volumes/Extreme/Short-form video content/Mr Olympia Vacuum - DS-45/Mr Olympia Vacuum SFC R2 - off the cuff.mp4` (SHA-256 `076abfaef9814f43e97f1bc7d52dbf63817e3eae2258fb571e2318d37602664e`) and `.srt` (SHA-256 `a020c9749d1b960a0d28245110afb69f433421e38e00b9e6e9d3564ab8949151`).
  3. Google Drive (public view-only folder): https://drive.google.com/open?id=1ODSOsesY_1dMBQN8-18wI7n1DgjOJNYM (`73,657,298` bytes `.mp4`, `3,533` bytes `.srt`).
- **Original M2 workdir (reference only, do not re-edit):** `/Users/danielrose/Projects/_edit_work/DS-45/r2/` (contains keyed foregrounds, `C1625` dramatic vacuum frames, and Chris Bumstead source frames if helpful for reaction cover screenshots).

### What is in the approved film
- **Specs:** H.264 Rec.709, `1080x1920`, `30000/1001 fps`, `1,771 frames`, `59.092 s`, `48 kHz` stereo AAC (`-14.60 LUFS`, `-2.30 dBTP`, `LRA 3.6 LU`).
- **Format & Footage:** Standalone dedicated reaction Short (`CONTENT`, `SFC`, locked Bill Maher Codex R5 reaction format + Terry Crews laptop lid). Opens with Chris Bumstead's Classic Physique Mr. Olympia stomach vacuum (`0:00` to `0:11.3` at `1.0x`), then Dan's off-the-cuff breakdown at `1.12x` (`0:11.3` to `0:59.1`) filmed on 10/15 indoor studio green screen (`C1730`), with three real outdoor sunlit poolside vacuum B-roll clips of Dan (`B0429`, `B0732`, and dramatic 8/14 vacuum `C1625` at `0:37.9` to `0:44.7`) and Soft Blue Light lower thirds (`G01` to `G06`).
- **Category & Flags:**
  - `content_type`: `"organic"` (no button/ad CTA; ends cleanly on *"getting that tight waistline and the abs that you want."*).
  - `ai_generated` / YouTube `containsSyntheticMedia`: **`false`** (100% real footage: Chris Bumstead clip plus real Dan studio and pool footage, with zero AI-generated scenes or people, per Dan's 2026-12-18 AI disclosure rule).
  - `kitchen`: **`false`** (10/15 studio green screen + outdoor pool B-roll).
  - `gym`: **`false`** (not an Oct 23 gym Short).
  - Standalone Short (no parent long-form video).
- **Checks already verified on this exact SHA-256:** Audio gate `12/12 PASS`, seamscan `0` join flags, watch pass `0` frozen/black/unexplained/naked splices, `47/47` images + `22/22` boundaries judged clean, `60` compliance frames checked (`0` negative-event findings), independent reviewer `VERDICT: SHIP`. The two automated `gate.py 2.6.3` rows (`framing:hair_top` on `PW` composite where Chris's torso sits behind Dan's hair inside the panel, and `cut:splice_visibility` at `49.52 s` W-to-T zoom cut) were independently verified clean on actual frames. Upload the approved master untouched: no re-edit, transcode, or audio change.

## Setup sequence

1. **Read current rules & verify hashes:** Read `AGENTS.md`, `.claude/skills/_shared/VIDEO-RULES.md`, `Docs/rules/{video-editing,publishing,thumbnails-covers,ai-generation,ads}.md`, `.claude/skills/video-setup/SKILL.md`, `.claude/skills/coverimage/SKILL.md`, `Docs/RELEASE_LEDGER.md`, `Docs/SHORTS_RELEASE_CALENDAR.md`, `Docs/PINNED_COMMENTS.md`, and `scripts/blotato/platform_policy.py`. Verify the M6 master and `.srt` SHA-256 hashes match above. Setup takes no edit slot (`editcap` not required). Keep all automated media checks silent.
2. **First deliverable: Blind 8-option reaction cover review (STOP for Dan's pick):**
   - Follow the **8-option blind cover rule (Dan, 2026-11-29)** + **Reaction cover rule (Dan, 2026-12-06)** + **Title Capitalization rule (Dan, 2026-10-28: capitalize every word, no em dashes)**:
     - **5 Codex designs** (`.claude/skills/_shared/codex-image.sh`, included ChatGPT subscription only, $0 paid APIs): 2 distinct AI images of Dan acting out the topic, 1 real pool or studio photo cutout preserving original pixels, and 2 history-guided choices.
     - **3 Google/Gemini designs** (Google Flow in signed-in Chrome on included subscription credits only, $0 paid APIs).
     - **CRITICAL REACTION COVER REQUIREMENT (Dan, 2026-12-06):** Because `DS-45` is a reaction Short (reacting to Chris Bumstead's Mr. Olympia vacuum), **at least half of the 8 options (4 or more of the 8)** must look like a **real screenshot straight from the video**:
       - Chris Bumstead's vacuum clip filling the background **full-screen** behind Dan (no boxed frames, graphic cards, or split-screen collages).
       - **NEVER** add white keylines, cutout outlines, or sticker borders around Dan on these screenshot-style covers; match his real camera lighting, black tank/glasses, natural soft chroma-keyed edge, and bottom-anchored framing.
       - Give each screenshot-style option a **distinctly different expressive reaction** from Dan (jaw-drop, shock, pointing up, disbelief, skeptical brow) so he can pick the strongest reaction.
     - Show both **YouTube Shorts (9:16)** and **Instagram/Facebook grid-safe** layouts at phone size.
     - Shuffle all 8 via `.claude/skills/_shared/blind-image/blind.py` as neutral `X1` through `X8` labels (no model names in chat, filenames, URLs, or review page; keep source key private).
     - Serve a verified local review page via `_shared/review_server.py` (check free port across both Macs), notify Dan on M6 (`notify_review.py`) and in chat, and **STOP for Dan's pick** before uploading or scheduling. Log the pick with `blind.py pick`.
3. **Metadata & Marketing Copy Boundary (Dan, 2026-12-06):**
   - Codex must **not** write or rewrite marketing copy (titles, hooks, descriptions, platform captions, or pinned engagement prompts).
   - Use the approved title (`Mr. Olympia Shows The Vacuum. Here's How To Do It At Home.`) and any Dan-approved wording verbatim. For any missing outward-facing copy (YouTube description, platform captions, or `engagement_prompt` / pinned comment per `Docs/PINNED_COMMENTS.md`), flag the exact copy gap to Dan (or route through the authorized non-Codex voice owner if Dan asks) while completing all technical setup work. Keep zero em or en dashes in outward-facing text, and link only to `https://absbyai.com` root (never `/start`).
4. **Platform Setup & Guardrails (after Dan picks the cover and approves any new copy):**
   - Check `scripts/blotato/platform_policy.py`: **TikTok (`58181`) is paused by Dan since 2026-12-10**. Queue **YouTube Shorts (Blotato `46963`), Facebook, and Instagram `@danrosefit`** only unless Dan explicitly reopens TikTok.
   - **No YouTube holding upload, no Public upload, no YouTube native scheduling.** Blotato creates the public YouTube Shorts release. Set `"content_type": "organic"`, `"source"` path, `"ai_generated": false`, `"kitchen": false`, `"gym": false`.
   - Run `python3 scripts/blotato/ad_guard.py --scan` and `python3 scripts/blotato/cover_audit.py` before and after queue work.
   - Verify YouTube cover JPEG is `< 2 MB`, download & decode every hosted YouTube/IG cover URL to confirm exact match with Dan's pick, register the Facebook Reel cover in both `scripts/blotato/fb_reel_covers.json` and `~/.absbyai/fb-reel-covers/` (matching exact first caption line), and verify every uploaded media URL byte count and SHA-256.
5. **Queue or Shared Waitlist Placement:**
   - Inspect the live Blotato queue and `scripts/blotato/video_waitlist.json` for duplicates and capacity (`200`-post cap).
   - Write `scripts/blotato/configs/ds45-mr-olympia-vacuum.json`, then run `python3 scripts/blotato/organic_short_queue.py` (dry run first, then `--apply`) for the next eligible Short slot under `scripts/blotato/release_phases.py` (`kitchen=false`, `gym=false`). If Blotato is full, add the verified entry to `scripts/blotato/video_waitlist.json` (do NOT create a one-off scheduled task) and test with `video_topup.py --assume-free 30`. Re-read every saved schedule/entry.
   - Note: Dedicated Shorts do NOT need a `sixpackabs/articles/TBD-*.md` draft at setup (`sixpackabs-article-gap-daily` handles it after release per `video-setup/SKILL.md` Step 6b).
6. **Receipt, Queue & Closeout:**
   - Save setup receipt `Docs/DS45_SETUP_RECEIPT_20261222.md` with exact file hashes, approval quote, verified backup locations/Drive link, chosen cover (`X#`, hash, URLs), metadata/copy, platform IDs/visibility, live schedule or waitlist readback, and outstanding post-release public cover verification note.
   - Update `BLOTATO_QUEUE_PROGRESS.md` (if scheduled) and `Docs/RELEASE_LEDGER.md` (when only scheduled release or waitlist top-up remains), update Edit Queue (`queue.py set DS-45 uploaded` only once Blotato posts exist and read back; otherwise keep accurate stage), remove this handoff from `Handoffs/README.md` OPEN and clean up `AI_COORDINATION.md` (`scripts/board-check.sh`), and push tracked files via `scripts/git/safe-push.sh`.

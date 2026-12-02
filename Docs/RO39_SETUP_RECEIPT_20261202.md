# RO-39 setup receipt, 2026-12-02

**Setup complete and scheduled on all four organic destinations via Blotato. Not yet published.** Live Blotato queue was 193/200 before write, 197/200 after write (no waitlist entry needed). Dan's exact approved R2 visual pass and Round 2 thumbnail `X1` remain unchanged. All four saved schedules were independently re-read, and every saved media URL and cover URL was downloaded in full and SHA-256 verified against the approved local files. Edit Queue `RO-39` is marked `uploaded` (Drive status synced) and `SL-39` is registered for future Shorts.

## Approved files and consent

- **Film approval (2026-12-02):** Dan finalized the R2 visual pass in the "I Crashed My Tesla LFC R2" chat (`"Approved. Give me the Gemini handoff for setup"`). No film or audio edits were made during setup.
- **Exact approved master:** `Codex Content Videos/I Crashed My Tesla - RO-39/I Crashed My Tesla | codex | 16x9 | RO-39.mp4`
  - SHA-256: `04f6aa667e6b8cb852f9a74c155feed7b41de0149afa6cf88e4f2c179979e1df`
  - MD5: `26f56ff2ceb0dd7b0a3c5183675f733d`
  - Size: `328,330,681` bytes (1920x1080, 30000/1001 fps, 9,682 frames, 323.056 s, H.264 / AAC 48 kHz stereo, 15,145 audio packets, ADTS SHA-256 `71c2cfe2379600346a819ca887372b757c3f7c5fd0ad94299feccd871abbb7af`).
- **Exact matching SRT:** `Codex Content Videos/I Crashed My Tesla - RO-39/I Crashed My Tesla | codex | 16x9 | RO-39.srt`
  - SHA-256: `40e4c210362798efc1681b8c38f855dc894b17334be15bff808900cc25befee8`
  - MD5: `7dfc12932a27ceb9af69c0f18346cec2` (`11,346` bytes, 167 cues).
- **Organic classification verified:** Spoken closing line (05:19-05:23) is *"Subscribe to my channel and go to SixPackAbs.com for all my newest videos."* No ad button CTA; organic long-form content.
- **Thumbnail approval (2026-12-02):** Round 1 presented eight blind 16:9 choices (`http://127.0.0.1:10135/`); Dan requested five new intro-clip crying/screaming scenes using the X1 headline style (`"I Crashed My Tesla: Trust FSD"`). Round 2 presented five blind choices (`http://127.0.0.1:10136/`); Dan approved **X1** (`"X1, install X1"`). Logged once via `blind.py pick` (sources kept confidential).
- **FINAL YouTube/Facebook thumbnail (installed from original, never normalized blind copy):**
  - Path: `social media graphics/youtube/thumbnails/I Crashed My Tesla Because I Didn't Trust FSD/I Crashed My Tesla Because I Didn't Trust FSD - thumbnail FINAL.jpg`
  - SHA-256: `5b3700004d25fb355f2229beff4bec590a23b227e6881fd954ab52a75e36b884`
  - MD5: `933c7b5b48e021489e2405bda6cf0c9c` (`285,234` bytes, 1280x720 JPEG, well under YouTube's 2 MB cap).

## Three-way checksummed backups

All three archive locations hold byte-identical copies of the master MP4, matching SRT, and FINAL thumbnail (verified by SHA-256 and MD5):

1. **Project folder:** `Codex Content Videos/I Crashed My Tesla - RO-39/` (plus M2 QA receipts in `qa/` and `youtube-description.md` / `youtube-tags.txt`)
2. **Extreme drive (M2):** `/Volumes/Extreme/Codex Content Videos/I Crashed My Tesla - RO-39/`
3. **Google Drive (anyone-with-link):** https://drive.google.com/open?id=1WbMKgHkBFn42aJfGwvoek_r9sguFjL_5

## Exact-file QA flag disposition (carried forward from handoff)

The M2 `delivery-gate.json` (v2.6.3) returned FAIL on four inherited/uncalibrated checks and left five rows unmeasured. Each row was inspected directly on the approved rendered frames and full 5-second contact sheet before scheduling; no open release blocker exists and Dan's approved master was preserved unchanged:

- `framing:no_wide_level` (0:51.5): Inherited from the approved earlier cut; Dan sits cleanly on the Soft Blue Light field with 50 px verified headroom above his hair.
- `cut:splice_visibility` (0:22-1:22): Inherited purposeful visual cuts across dashcam footage and crash photo inserts; zero glitches or black frames.
- `captions:card_collision` (1:54.7-2:12.6): Optional YouTube sidecar `.srt` cues (not burned into the picture) during the two full-screen comparison cards, both of which leave open dark bottom margins.
- `captions:burned`: Confirmed false positive caused by HyperFrames lower-thirds, data cards, and on-screen disclosure chips (`AI-GENERATED`, `Actual Crash Photo`, `FSD Demonstration`); zero burned captions exist anywhere in the film.
- Five unmeasured rows verified on the full film: `compliance:banned_screen` clear (no app screen shown), `compliance:labels` verified (`AI-GENERATED` present on roadside wreck and cabin clip, `Actual Crash Photo` on real damage, `FSD Demonstration` on Pexels FSD clip), `compliance:negative_events` clear (no shaming body close-ups), `compliance:script_fidelity` matches 167-cue SRT (0 confirmed repeated-take restarts, longest silence 1.02 s), and `watch:pass` cleared independent exact-file review plus Dan's Dec 2 approval. No audible speaker listening pass is claimed by setup; offline audio gate (`-14.50 LUFS`, `-1.20 dBTP`) passed.

## Verified schedule readback (Blotato 197/200)

Takes the open Phase 2 Friday slot on `Docs/LONGFORM_RELEASE_CALENDAR.md` (vacated after RO-09 was rejected Nov 30; fits Phase 2 non-January lifestyle/health-tech cadence while keeping Phase 3 January Blitz pure fat-loss/gym).

| Platform | Account ID | Saved schedule ID | Scheduled release (America/Chicago) | UTC | Saved media bytes & SHA-256 | Cover check |
|---|---|---|---|---|---|---|
| YouTube | `46963` | `7919637` | Fri Dec 18, 2026, 9:00 AM CT | `2026-12-18T15:00:00.000Z` | `328,330,681` B (`04f6aa667e6b...`) | `thumbnailUrl` SHA-256 `5b3700004d25...` OK |
| Facebook | `47105` (page `1294282227094660`) | `7919631` | Sat Dec 19, 2026, 12:00 PM CT | `2026-12-19T18:00:00.000Z` | `328,330,681` B (`04f6aa667e6b...`) | Registered repo/M6/M2 (`ro39-tesla-fsd-X1-FINAL.jpg`) |
| Instagram (`@danrosefit`) | `67203` | `7919634` | Sat Dec 19, 2026, 12:00 PM CT | `2026-12-19T18:00:00.000Z` | `63,776,357` B (`911a83a6ad48...`) | `coverImageUrl` SHA-256 `c784912aa501...` OK |
| TikTok | `58181` | `7919635` | Sat Dec 19, 2026, 12:00 PM CT | `2026-12-19T18:00:00.000Z` | `328,412,002` B (`bdb22e3c0b78...`) | Frame 0 verified (`videoCoverTimestamp: 0`) |

- Config: `scripts/blotato/configs/ro39-tesla-fsd.json`. Full saved readback log: `tmp/ro39-setup/publish/saved-schedule-readback.json`.
- **Release dependency:** Verify YouTube (`7919637`) is public on Friday, Dec 18, 2026 before the Saturday, Dec 19 noon Central FB/IG/TikTok posts release; postpone the three socials if YouTube is not public.
- No retired `@abs.by.ai` mirror, no YouTube Private holding upload, no native YouTube scheduling, and no per-video scheduled task created.

## Media derivatives, covers, and compliance checks

- **YouTube & Facebook video:** Exact byte-for-byte approved master (`328,330,681` B < 400 MB Blotato cap; zero re-encoding).
- **Instagram video (`ro39-instagram.mp4`):** Separate 1080p ~1.8 Mbps VideoToolbox copy (`63,776,357` B, under Instagram's ~300 MB cap), exact 9,682 video frames, exact 15,145 AAC packets with bit-identical ADTS SHA-256 `71c2cfe2379600346a819ca887372b757c3f7c5fd0ad94299feccd871abbb7af`.
- **Instagram portrait cover (`ro39-instagram-cover.jpg`):** 1080x1920 JPEG (`274,666` B, SHA-256 `c784912aa5014d202873bf69d88a16515e0adbef8f53a104091177646eb81370`), full approved 1280x720 X1 artwork centered uncropped inside the 3:4 grid window on a dark real-pixel blur canvas, visually inspected.
- **TikTok cover-first derivative (`ro39-tiktok-cover-first.mp4`):** Lossless 1-frame prepend (`328,412,002` B, 9,683 frames = 1 cover frame + 9,682 stream-copied master frames, 15,145 AAC packets with bit-identical ADTS SHA-256 `71c2cfe2379600346a819ca887372b757c3f7c5fd0ad94299feccd871abbb7af`), full silent decode 0 errors, frame 0 visually inspected with full approved X1 artwork centered uncropped inside TikTok's center 3:4 grid window (`videoCoverTimestamp: 0`).
- **Facebook cover registration:** `scripts/blotato/fb_covers/ro39-tesla-fsd-X1-FINAL.jpg` (SHA-256 `5b3700004d25fb355f2229beff4bec590a23b227e6881fd954ab52a75e36b884`) registered with exact first caption line `"I crashed my Tesla on the highway because I didn't trust Full Self-Driving."` in `scripts/blotato/fb_reel_covers.json`, M6 `~/.absbyai/fb-reel-covers/`, and M2 `~/.absbyai/fb-reel-covers/`.
- **AI disclosure (`ai_generated: true`):** Enabled on YouTube (`containsSyntheticMedia: true`) and TikTok (`isAiGenerated: true`) for the labeled AI roadside reenactment and cabin clip; descriptions accurately distinguish the real dashcam footage and real crash photos.
- **Pre-write and post-write audits:** `ad_guard.py --scan` CLEAN (189 before, 197 after); `cover_audit.py` 0 issues (189 before, 197 after); `tiktok_cover.py` recognizes `7919635` as `done`.

## Metadata, engagement, and SixPackAbs.com article

- **Title:** `I Crashed My Tesla Because I Didn't Trust FSD`
- **YouTube description & chapters:** Filed at `Codex Content Videos/I Crashed My Tesla - RO-39/youtube-description.md` and saved in config. Includes tracked organic root UTM (`https://absbyai.com/?utm_source=youtube&utm_medium=video&utm_campaign=longform&utm_content=ro39-tesla-fsd`), 10 verified chapters matching the final film, real-vs-AI disclosure, required Pexels demonstration credits (`33016018`, `32024439`), and zero em/en dashes.
- **Keyword tags:** Saved in `Codex Content Videos/I Crashed My Tesla - RO-39/youtube-tags.txt` and config (applied in YouTube Studio once the public YouTube ID exists).
- **Engagement prompt / pinned comment:** `"Would you have hit the brake there or trusted Tesla FSD to handle it?"` (69 chars, no links/hashtags/long dashes). Placed in Instagram and Facebook captions and scheduled first comments, TikTok caption, YouTube description, and `pinned_comment` for the shared post-release YouTube pin routine. (Not spoken in the film; caption/comment placement only; not posted or pinned yet.)
- **Article:** `sixpackabs/articles/TBD-ro39-tesla-fsd.md`, 1,148 words, `build.py --check` OK (excerpt 145 chars, `cta_path: /`, 1 `{CTA}` link, 2 verified internal links, 0 em/en dashes). Publishes automatically after release (routine `sixpackabs-article-gap-daily`).

## Shared records and post-release checks

- `Docs/LONGFORM_RELEASE_CALENDAR.md`, `BLOTATO_QUEUE_PROGRESS.md`, `Handoffs/video-editing/00-MASTER.md`, `Handoffs/README.md`, and `AI_COORDINATION.md` updated.
- Edit Queue: `RO-39` set to `uploaded` (Drive status synced; Claude artifact DB mirror pending next Claude sync); `SL-39` (`Handoffs/video-editing/SL-39-i-crashed-my-tesla-shorts.md`) registered as `ready` for future Shorts extraction (no Shorts production launched).
- **Remaining post-release checks (after Fri Dec 18, 2026 release via existing shared routines):**
  1. Confirm YouTube (`7919637`) is public on Dec 18 before Sat Dec 19 noon socials go out.
  2. Visually inspect actual public cover tiles across YouTube, Facebook, Instagram `@danrosefit`, and TikTok.
  3. Upload the filed English `.srt` via YouTube Studio Subtitles (Upload file, never the Languages page) and apply the saved native YouTube keyword tags once the public video ID exists.
  4. Confirm the YouTube pinned comment (`Would you have hit the brake there or trusted Tesla FSD to handle it?`) and automatic SixPackAbs.com article publish (`sixpackabs/articles/gap.py`).

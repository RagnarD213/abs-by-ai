# Celebrity Ozempic Shorts (SL-29): Video Setup Handoff

**OPEN, December 6, 2026. Start now: all three Shorts are finalized and approved.** CONTENT (SFL), organic Shorts/Reels/TikToks. Recommended owner: Gemini in the official Antigravity app (M6), newest Gemini Pro, High effort. Dan starts this session manually (do not auto-launch). Setup does not acquire an edit slot; do not re-edit, re-grade, or re-encode the approved picture/voice.

## Read first and preserve

Read `AGENTS.md`, `.claude/skills/_shared/VIDEO-RULES.md`, `.claude/skills/video-setup/SKILL.md`, `Docs/RO24_SETUP_RECEIPT_20261030.md`, and the live Blotato queue / shared waitlist before making any schedule or upload calls.

## Exact approved media (SHA-256 verified across all three M2 copies)

Dan approved all three Shorts on December 6, 2026 after reviewing Round 2 (`http://127.0.0.1:9832/`):
- **Short 1:** approved at `1.123x` acceleration (`58.84 s`, strictly `< 59.0 s`), keeping the full-bleed vertical Amy Schumer clip + timed upward-looking reaction overlay (`11/13` `C1909`).
- **Short 2:** approved at `1.023x` acceleration (`59.76 s`, strictly `< 60.0 s`), keeping the full-bleed vertical Sharon Osbourne opener + taller `A3` newspaper card with `Dramatization - AI Generated Animation`.
- **Short 3:** approved as-is at `1.000x` (`50.58 s`), exact byte-for-byte Round 2 master.

All three exact finals (with `.audio_gate.json` `AUDIO GATE PASS` stamps) live on M2 at:
- Primary working final: `/Volumes/Extreme/_edit_work/SL-29/final/`
- Extreme backup: `/Volumes/Extreme/Short-form video content/Celebrity Ozempic - SL-29/`
- Expansion project folder: `/Volumes/Expansion/_internal-offload-20261031/Short-form video content/Celebrity Ozempic - SL-29/final/`
- VLC review copies: `/Volumes/Expansion/_internal-offload-20261031/Videos to Review/Celebrity Ozempic SFL FINAL - Short {1,2,3}...mp4`

| Short | Filename | Speed | Duration | Loudness / Peak | SHA-256 | AI clip disclosure |
|---|---|---|---|---|---|---|
| **Short 1 (A)** | `celebrityozempic-short1_why-amy-schumer-quit-ozempic-for-zepbound.mp4` | `1.123x` | `58.84 s` | `-14.8 LUFS` / `-1.3 dBTP` | `c6238532f3cc7643ec7fe3690d73b00928fc4256763f61377bbff1590cfc5e4f` | No AI video clips (real Howard Stern clip, real @amyschumer photo, NEJM 2025 chart) |
| **Short 2 (B)** | `celebrityozempic-short2_how-to-avoid-ozempic-face.mp4` | `1.023x` | `59.76 s` | `-14.1 LUFS` / `-1.2 dBTP` | `5282c782dacbd622c9fe9008efd9a7236ba1ca01e6af2301ff4bd4a618073c1d` | **Contains moving AI clip (`A3` newspaper reader, 0:51.7 to 0:54.7)**: set YouTube `containsSyntheticMedia` / TikTok `isAiGenerated` accurately |
| **Short 3 (C)** | `celebrityozempic-short3_why-stopping-ozempic-brings-the-weight-back.mp4` | `1.000x` | `50.58 s` | `-14.6 LUFS` / `-1.3 dBTP` | `52d9487a3f61d5cf21123b334e5dc3d3ac2682d6eee35baf894e32300473a3e3` | No AI video clips (real Oprah clip, JAMA 2024 graph) |

## Parent and release constraints

- **Parent:** `RO-24` (**Reacting To Celebrity Ozempic Transformations**, SHA-256 `950120846b3b9a3b3d7ad418995a4138a998cefb10deacd281858dfe4703e2d3`). Scheduled release was Nov 15 to 16, 2026 (`Docs/RO24_SETUP_RECEIPT_20261030.md`); verify actual public YouTube visibility before scheduling Shorts.
- **Organic only:** No engagement ads authorized. (If any Short is ever advertised later, remember the standing Nov 18 rule prohibiting Zepbound/Ozempic/GLP-1 terms or imagery in advertised metadata/thumbnails.)

## Setup steps

1. **Back up to Google Drive and verify SHA-256:** Upload the three final MP4s (preserving exact hashes above) into Google Drive under the `Celebrity Ozempic - SL-29` Short-form folder and verify checksum/download parity. Remove the temporary VLC review copies once Drive backups are verified.
2. **Prepare blind 8-option cover choices for each Short (3 Shorts x 8 blind covers):** Follow the standing Nov 29 blind cover mix (`5 Codex` via `.claude/skills/_shared/codex-image.sh` + `3 native Antigravity` via built-in image generator, `$0` paid APIs, code-set headlines, accurate Dan likeness, grid-safe 9:16 framing). Shuffle each Short's 8 covers via `.claude/skills/_shared/blind-image/blind.py` as `X1 to X8`, serve a managed review page via `_shared/review_server.py`, and stop for Dan's picks.
3. **Prepare organic metadata, captions, pinned comments, and platform copies:** Write titles, descriptions, tags, and pinned comments per `/video-setup` (`content_type: organic`), prepare TikTok cover-first media + Facebook cover registry entries, and run `ad_guard.py` and `cover_guard.py`.
4. **Queue on all 4 platforms (YouTube Shorts, Facebook, Instagram `@danrosefit`, TikTok) via Blotato (or shared waitlist if queue is full):** Verify uploaded hashes and saved schedules/waitlist rows, mark `SL-29` as `uploaded` in Edit Queue once live-scheduled (or hold if waitlisted), save `Docs/SL29_SETUP_RECEIPT_<date>.md`, and update `Handoffs/README.md`.

## Ready-to-paste starter prompt

```
Run /video-setup for SL-29 (Celebrity Ozempic Shorts, 3 finalized Shorts) using Handoffs/handoff-20261206-sl29-celebrity-ozempic-shorts-setup.md. Verify the three approved final MP4 hashes on M2, back them up to Google Drive, build the blind 8-cover mix (5 Codex + 3 Antigravity) for each Short on a local review page, and stop for my cover picks before scheduling on YouTube, Facebook, Instagram, and TikTok via Blotato.
```

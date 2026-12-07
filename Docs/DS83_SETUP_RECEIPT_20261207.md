# How To Use The Leg Press Without Wrecking Your Knees (DS-83): Setup Complete, Waiting To Publish

Updated December 7, 2026. CONTENT (dedicated vertical Short, `SFC`), organic Short/Reel/TikTok. Setup owner: Antigravity on M6 (TikTok decode verification on idle M2).

## Status Summary

Dan approved the Round 3 video cut on December 6, 2026 ("Looks good. This is approved. Proceed to setup") and approved the Round 2 cover **R2-X3** on December 7, 2026 ("Let's go with R2X3. Finalize and install R2X3").

All four destinations (YouTube Shorts `46963`, Facebook `47105`, Instagram `@danrosefit` `67203`, and TikTok `58181`) are prepared, full-download SHA-256 verified, checksum-backed up across Expansion, Extreme, and public Google Drive, and recorded once on the shared video waiting list (`scripts/blotato/video_waitlist.json`) behind earlier approved entries.

- **Projected release date (shared waitlist, not a live schedule yet):** **Saturday, February 27, 2027 at 9:00 AM Central** (`2027-02-27T15:00:00.000Z`). Confirmed via `python3 scripts/blotato/video_topup.py --assume-free 1000` after saving the entry.
- **Why waitlisted:** Live Blotato queue holds `167 / 200` (`33` open slots), with earlier approved entries ahead in `scripts/blotato/video_waitlist.json` that claim open capacity in order. Entries never jump the line. No per-video automation was created; the shared top-up routine schedules all four platforms once earlier entries clear. No live Blotato schedule IDs exist yet.
- **Edit Queue:** `DS-83` remains `finalized` with a setup-complete and waitlist note until all four live Blotato schedules exist and read back.
- **Articles:** Handled after release by `sixpackabs-article-gap-daily` if eligible.

## Approved Master, SRT, Cover, and Backups

- **Approved master:** `ds-83_how-to-use-the-leg-press-without-wrecking-your-knees_FINAL.mp4`, `46,754,565` bytes, `63.163 s`, `1,893` frames, `1080x1920`, `29.97` fps, Colour F (Deep And Vivid), Voice A (Natural Warmth), SHA-256 `ed2fde1c25b78db664e6ec48ab5d00f9655a1d748536d2c376cef40a53eb10f9`.
- **Classification and AI flag:** Organic (`content_type: "organic"`, `gym: true`, `kitchen: false`, filmed subscribe and `SixPackAbs.com` close); `ai_generated: false` (100% real camera footage, approved gym footage, and real stock squat clip; zero moving AI scenes; AI cover stills do not set synthetic-video flags).
- **SRT:** `ds-83_how-to-use-the-leg-press-without-wrecking-your-knees_FINAL.srt` (`67` cues, `3,442` bytes, SHA-256 `4085fa17cd404462370ef285eea7302e6d1200e7e46bd4c14395f9f39cfe5ce9`).
- **Approved cover (`R2-X3`, blind pick logged via `blind.py pick`, source not disclosed):**
  - YouTube JPG (`DS83-R2X3-YouTube.jpg`): `343,784` bytes (< 2 MB limit), `1080x1920`, SHA-256 `468212173b931f2c` (full original PNG `2,173,738` bytes, SHA-256 `2eb8aeeadc23f652`).
  - Instagram PNG (`DS83-R2X3-Instagram.png`): `1,799,221` bytes, `1080x1920`, SHA-256 `974e9b0febfe5561`.
  - Facebook JPG (`scripts/blotato/fb_covers/ds83-R2X3-approved.jpg`): `307,179` bytes, `1080x1920`, SHA-256 `999d6b1d358cf84c`.
- **TikTok cover-first derivative (`ds83-how-to-use-the-leg-press-tiktok.mp4`):** `46,935,302` bytes, SHA-256 `eaaf7c5a54fe751743b7fcd1ae3cb83c35fb7e46c53282f74b3b24e6ed650b6b`, frames `1893 -> 1894`, audio packets `2962 -> 2962`, AAC ADTS bit-identical (`405e066521264a68770d698a2908f674ef1a40a574bf01ed8d42ffedf010aaf6`), cover PSNR `43.92 dB`, software and VideoToolbox hardware decode on M2 passed with `0` errors, frame 0 visually inspected.
- **Verified backup locations (13 files identical across all three):**
  1. Project / Expansion folder: `Short-form video content/DS-83 How To Use The Leg Press Without Wrecking Your Knees/` (plus approved covers in `Short-form video content/covers/approved-ds83/`)
  2. M2 Extreme: `/Volumes/Extreme/Short-form video content/DS-83 How To Use The Leg Press Without Wrecking Your Knees/` (plus `/Volumes/Extreme/Short-form video content/covers/approved-ds83/`, SHA-256 parity verified, 0 mismatches)
  3. Public Google Drive folder: https://drive.google.com/open?id=1OM9ABeTzJ5NtYhzKOemOkkCzggcQIDq_

## Blotato Uploads (4/4 Full-Download SHA-256 Verified)

- **Master video:** `https://database.blotato.io/storage/v1/object/public/public_media/a836fa29-cde6-464e-8712-36d8a0de9f32/36cb15d8-52ed-4170-aa2b-4807dabff71d.mp4`
- **TikTok cover-first video:** `https://database.blotato.io/storage/v1/object/public/public_media/a836fa29-cde6-464e-8712-36d8a0de9f32/3e7c89fe-0b5a-44e1-87fc-340348adee89.mp4`
- **Instagram cover PNG:** `https://database.blotato.io/storage/v1/object/public/public_media/a836fa29-cde6-464e-8712-36d8a0de9f32/a065e4bf-113e-4970-8cdd-3f73e47b6d1a.png`
- **YouTube cover JPG:** `https://database.blotato.io/storage/v1/object/public/public_media/a836fa29-cde6-464e-8712-36d8a0de9f32/e0d878a2-57fb-44e7-ae93-c1b278d803c5.jpg`

## Publishing Configuration and Preflight Audits

- **Config:** `scripts/blotato/configs/ds83-how-to-use-the-leg-press.json`
- **Engagement prompt / pinned comment:** `Do you still do barbell squats or have you switched to the leg press?`
- **Dry-run queue preflight (`organic_short_queue.py` without `--apply`):** Passed cleanly across all four platform targets (`facebook 47105`, `instagram 67203`, `tiktok 58181`, `youtube 46963`).
- **Waitlist dry run (`video_topup.py --assume-free 1000`):** Confirmed `DS-83` slots cleanly on `Sat 2027-02-27 09:00 AM Central` (`still waiting: 0`).
- **Ad guard (`python3 scripts/blotato/ad_guard.py --scan`):** `scanned 167 scheduled posts against 69 ads and 87 ad video ids - CLEAN`.
- **Cover audit (`python3 scripts/blotato/cover_audit.py`):** `scheduledPosts: 167`, `issues: []` (0 issues).
- **Facebook live cover registry:** All `232 / 232` entries synced with `0` missing files on both M6 (`~/.absbyai/fb-reel-covers/`) and M2 (`~/.absbyai/fb-reel-covers/`), matching exact first caption line (`Stop doing squats. The leg press machine is way better when you set it up right.`) and SHA-256 `999d6b1d358cf84c`.
- **Paid API cost:** `$0`.

## Open Release-Time Checks (After Publication)

- Public cover tile visual check on YouTube Shorts, Instagram, Facebook, and TikTok once published.
- Post-release YouTube pinned comment check and automatic Short article eligibility check via `sixpackabs-article-gap-daily`.

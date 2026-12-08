# How To Do Leg Raises For Defined Six-Pack Abs (DS-81): Setup Complete, Waiting To Publish

Updated December 8, 2026. CONTENT (dedicated vertical Short, `SFC`), organic Short/Reel/TikTok. Setup owner: Antigravity on M6.

## Status Summary

Dan approved the Round 2 video cut on December 6, 2026 ("Looks good. This is approved. Proceed to setup"), selected Round 2 cover **R2-X3** on December 7, 2026, and approved the Round 3 photographic colour-correction grade **V2** (`R2-X3-V2`, Deep Sculpted Ab Contrast) on December 8, 2026 ("V2: finalize and install V2").

All four destinations (YouTube Shorts `46963`, Facebook `47105`, Instagram `@danrosefit` `67203`, and TikTok `58181`) are prepared, full-download SHA-256 verified, checksum-backed up across Expansion/project, M2 Extreme, and public Google Drive, and recorded once on the shared video waiting list (`scripts/blotato/video_waitlist.json`) behind earlier approved entries.

- **Projected release date (shared waitlist, not a live schedule yet):** **Monday, March 1, 2027 at 9:00 AM Central** (`2027-03-01T15:00:00.000Z`). Confirmed via `python3 scripts/blotato/video_topup.py --assume-free 1000` after saving the entry (`still waiting: 0`).
- **Why waitlisted:** Live Blotato queue holds `159 / 200`, with earlier approved entries ahead in `scripts/blotato/video_waitlist.json` that claim open slots in order. Entries never jump the line. No per-video automation was created; the shared daily top-up routine schedules all four platforms once earlier entries clear. No live Blotato schedule IDs exist yet.
- **Edit Queue:** `DS-81` remains `finalized` with a setup-complete and waitlist note until all four live Blotato schedules exist and read back.
- **Article:** Handled after release by `sixpackabs-article-gap-daily` if eligible; no setup article required.

## Approved Master, SRT, Cover, and Backups

- **Approved master:** `ds-81_how-to-do-leg-raises_FINAL.mp4`, `42,543,074` bytes, `58.892 s`, `1,765` frames, `1080x1920`, `29.97` fps, Colour F (Deep And Vivid), Voice B (Fuller Bass, 13/13 audio gate PASS), Framing 2 (Slightly Closer), SHA-256 `9ea1d5bb30d0a342af4a69c7e2f0a3b811320dbd08e61d96810ff71d99d7162c`.
- **Classification and AI flag:** Organic (`content_type: "organic"`, `gym: true`, `kitchen: false`, filmed subscribe and `SixPackAbs.com` close); `ai_generated: false` (100% real camera footage and real October 23 gym footage `B0584`/`B0585`/`B0586`; zero moving AI scenes; AI cover stills do not set synthetic-video flags).
- **SRT:** `ds-81_how-to-do-leg-raises_FINAL.srt` (`3,362` bytes).
- **Approved cover (`R2-X3-V2`, blind pick logged via `blind.py pick`, source not disclosed):**
  - YouTube JPG (`DS81-R2X3-V2-YouTube.jpg`): `280,281` bytes (< 2 MB limit), `1080x1920`, SHA-256 `bbbe6cef9ef770305f3e670f806aaf80b2fc9d12b11c9f8ec1f6f269cfff9950` (full original PNG `1,993,359` bytes).
  - Instagram PNG (`DS81-R2X3-V2-Instagram.png`): `1,775,851` bytes, `1080x1920`, SHA-256 `00cb103370a78f2f2960ad71fb3195ee2af96ec5e1adb39b0c8621f5db0cbe9c` (JPG `255,855` bytes).
  - Facebook JPG (`scripts/blotato/fb_covers/ds81-R2X3-V2-approved.jpg`): `255,855` bytes, `1080x1920`, SHA-256 `94db59db125824ef`.
- **TikTok cover-first derivative (`ds-81_how-to-do-leg-raises_FINAL-tiktok.mp4`):** `42,679,987` bytes, SHA-256 `b1d9f7f4d3c5285eaa38180b946ad0c3ea1fa2fc6ba5b18fbc7acf0aa63ec24b`, frames `1765 -> 1766`, audio packets `2762 -> 2762`, AAC ADTS bit-identical (`fe35d080f641d950edf840ddcd63bf59ad060dd376b704e8d91874f490a6ce27`), cover PSNR `50.34 dB`, VideoToolbox hardware decode passed with `0` errors, frame 0 visually inspected and matches approved V2.
- **Verified backup locations (all 9 package files identical across all three):**
  1. Project / Expansion folder: `Short-form video content/DS-81 How To Do Leg Raises/` (plus approved covers in `Short-form video content/covers/approved-ds81/`)
  2. M2 Extreme: `/Volumes/Extreme/Short-form video content/DS-81 How To Do Leg Raises/` (plus `/Volumes/Extreme/Short-form video content/covers/approved-ds81/`, SHA-256 verified)
  3. Public Google Drive folder: https://drive.google.com/open?id=1RD3XqhtsNAIPNN4vpvBrMkpP0CDbMJdf (all 9 files byte-count verified via `rclone lsl`)

## Blotato Uploads (4/4 Full-Download SHA-256 Verified)

- **Master video:** `https://database.blotato.io/storage/v1/object/public/public_media/a836fa29-cde6-464e-8712-36d8a0de9f32/7c6719a8-ed6e-4baf-99f5-f6f1523a8483.mp4`
- **TikTok cover-first video:** `https://database.blotato.io/storage/v1/object/public/public_media/a836fa29-cde6-464e-8712-36d8a0de9f32/dd7cfdff-ba9b-4c1b-9085-602fe38163cd.mp4`
- **Instagram cover PNG:** `https://database.blotato.io/storage/v1/object/public/public_media/a836fa29-cde6-464e-8712-36d8a0de9f32/26d3e361-c8a2-4051-b172-47cc5109c5e0.png`
- **YouTube cover JPG:** `https://database.blotato.io/storage/v1/object/public/public_media/a836fa29-cde6-464e-8712-36d8a0de9f32/67e11612-581e-482e-a23b-51e19e328cc4.jpg`

## Publishing Configuration and Preflight Audits

- **Config:** `scripts/blotato/configs/ds81-how-to-do-leg-raises.json`
- **Engagement prompt / YouTube pinned comment:** `Follow for more simple ab exercises and form fixes to help you build defined six-pack abs.` (YouTube uses `Subscribe for ...`; not spoken in film; placed in caption and scheduled first-comment plan).
- **Dry-run queue preflight (`organic_short_queue.py` without `--apply`):** Passed cleanly across all four platform targets (`facebook 47105`, `instagram 67203`, `tiktok 58181`, `youtube 46963`, `2027-03-01T15:00:00.000Z`).
- **Waitlist dry run (`video_topup.py --assume-free 1000`):** Confirmed `DS-81` slots cleanly on `Mon 2027-03-01 09:00 AM Central` (`still waiting: 0`).
- **Ad guard (`python3 scripts/blotato/ad_guard.py --scan`):** `scanned 159 scheduled posts against 70 ads and 87 ad video ids - CLEAN`.
- **Cover audit (`python3 scripts/blotato/cover_audit.py`):** `scheduledPosts: 159`, `issues: []` (`0` issues).
- **Facebook live cover registry:** All `233 / 233` entries synced with `0` missing files on both M6 (`~/.absbyai/fb-reel-covers/`) and M2 (`~/.absbyai/fb-reel-covers/`), matching exact first caption line (`Leg raises are a great ab exercise, but most guys are doing them wrong.`).
- **Status page:** http://127.0.0.1:10994/ (updated to V2 Approved / Setup Complete).
- **Paid API cost:** `$0`.

## Open Release-Time Checks (After Publication)

- Public cover tile visual check on YouTube Shorts, Instagram, Facebook, and TikTok once published.
- Post-release YouTube pinned comment check and automatic Short article eligibility check via `sixpackabs-article-gap-daily`.

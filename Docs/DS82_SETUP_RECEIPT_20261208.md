# The Only 3 Leg Exercises I Do Every Week (DS-82): Setup Complete, Waiting To Publish

Updated December 8, 2026. CONTENT (dedicated vertical Short, `SFC`), organic Short/Reel/TikTok. Setup owner: Antigravity on M6.

## Status Summary

Dan approved the Round 3 video cut on December 6, 2026 ("Looks good. This is approved. Proceed to setup") and approved the Round 3 cover **R3-A** on December 8, 2026 ("Cover: R3-A / Changes: None, queue all 4 platforms").

All four destinations (YouTube Shorts `46963`, Facebook `47105`, Instagram `@danrosefit` `67203`, and TikTok `58181`) are prepared, full-download SHA-256 verified, checksum-backed up across the project folder, M2 Extreme, and public Google Drive, and recorded once on the shared video waiting list (`scripts/blotato/video_waitlist.json`) behind earlier approved entries.

- **Projected release date (shared waitlist, not a live schedule yet):** **Tuesday, March 2, 2027 at 9:00 AM Central** (`2027-03-02T15:00:00.000Z`). Confirmed via `python3 scripts/blotato/video_topup.py --assume-free 1000` after saving the entry (`still waiting: 0`).
- **Why waitlisted:** Live Blotato queue holds `159 / 200` (`41` open slots), with earlier approved entries ahead in `scripts/blotato/video_waitlist.json` (`112` total, `72` waiting) that claim open capacity in order. Entries never jump the line. No per-video automation was created; the shared daily top-up routine schedules all four platforms once earlier entries clear. No live Blotato schedule IDs exist yet.
- **Edit Queue:** `DS-82` remains `finalized` (rev 9) with a setup-complete and waitlist note until all four live Blotato schedules exist and read back.
- **Articles:** Handled after release by `sixpackabs-article-gap-daily` if eligible.

## Approved Master, SRT, Cover, and Backups

- **Approved master:** `ds-82_the-only-3-leg-exercises-i-do-every-week_FINAL.mp4`, `46,568,699` bytes, `62.095 s`, `1,861` frames, `1080x1920`, `29.97` fps, Colour F (Deep And Vivid), Voice B (Fuller Bass), 3-way split intro (Leg Press top, Glute Bridge middle, Hamstring Curls bottom) and 100% active-reps exercise B-roll, SHA-256 `f712796b0e38a3ffa7b65bb32cf08856b6f9758e518156ccbcc8cdc1c973359e`.
- **Classification and AI flag:** Organic (`content_type: "organic"`, `gym: true`, `kitchen: false`, filmed `SixPackAbs.com` close); `ai_generated: false` (100% real camera footage and real gym B-roll; zero moving AI scenes; retouched cover stills do not set synthetic-video flags).
- **SRT:** `ds-82_the-only-3-leg-exercises-i-do-every-week_FINAL.srt` (`66` cues, `3,359` bytes, SHA-256 `8b321f5756df6f620bed2432d26777608bc9b0388c8a3f63cb69d93fd6a67d3b`).
- **Approved cover (`R3-A`, Round 1 blind pick `X2` logged via `blind.py pick`, source not disclosed):**
  - YouTube JPG (`DS-82-R3-A-youtube.jpg`): `492,408` bytes (< 2 MB limit), `1080x1920`, SHA-256 `81f48029afd997b6` (full original PNG `2,583,499` bytes, SHA-256 `87fe8aaa3519463b`).
  - Instagram PNG (`DS-82-R3-A-instagram.png`): `1,842,476` bytes, `1080x1920`, SHA-256 `8f2a8147325082d9` (JPG `422,830` bytes, SHA-256 `c726136d1867fa20`).
  - Facebook JPG (`scripts/blotato/fb_covers/ds82-R3A-approved.jpg`): `492,408` bytes, `1080x1920`, SHA-256 `81f48029afd997b6`.
- **TikTok cover-first derivative (`ds-82_the-only-3-leg-exercises-i-do-every-week_tiktok-cover.mp4`):** `46,866,342` bytes, SHA-256 `9d5bcf5e804644471154d931e2d3621b150a72f4d7862e3f2afd403198a3b280`, frames `1861 -> 1862`, audio packets `2912 -> 2912`, AAC ADTS bit-identical (`289287a7d044b740c8bc9445d2695f144bf5859e2a67768d9327403ebaa59bc9`), cover PSNR `47.23 dB`, VideoToolbox hardware and software decode passed with `0` errors, frame 0 visually inspected against approved `R3-A`.
- **Verified backup locations (13 package files SHA-256 identical across Project and M2 Extreme, 0 mismatches; 8 folder files byte-verified on public Google Drive):**
  1. Project folder: `Short-form video content/DS-82 The Only 3 Leg Exercises I Do Every Week/` (plus approved covers in `Short-form video content/covers/approved-ds82/`)
  2. M2 Extreme: `/Volumes/Extreme/Short-form video content/DS-82 The Only 3 Leg Exercises I Do Every Week/` (plus `/Volumes/Extreme/Short-form video content/covers/approved-ds82/`, SHA-256 parity verified, 0 mismatches)
  3. Public Google Drive folder: https://drive.google.com/open?id=1TxxUAhiu0W1KnAriub-N-l41-FeNCFaa

## Blotato Uploads (4/4 Full-Download SHA-256 Verified)

- **Master video:** `https://database.blotato.io/storage/v1/object/public/public_media/a836fa29-cde6-464e-8712-36d8a0de9f32/22c1be00-ef1b-48a8-b189-e520ed1194c2.mp4`
- **TikTok cover-first video:** `https://database.blotato.io/storage/v1/object/public/public_media/a836fa29-cde6-464e-8712-36d8a0de9f32/67e7db8f-88ce-419b-93c7-634b6bcbf1b2.mp4`
- **Instagram cover PNG:** `https://database.blotato.io/storage/v1/object/public/public_media/a836fa29-cde6-464e-8712-36d8a0de9f32/286cddd6-4235-421b-9fe8-8fa52a5a05e4.png`
- **YouTube cover JPG:** `https://database.blotato.io/storage/v1/object/public/public_media/a836fa29-cde6-464e-8712-36d8a0de9f32/9d67b6c0-77d0-4753-b076-2845f1d2cdf5.jpg`

## Publishing Configuration and Preflight Audits

- **Config:** `scripts/blotato/configs/ds82-the-only-3-leg-exercises-i-do-every-week.json`
- **Engagement prompt / pinned comment:** `Which of these 3 leg machines do you already do, or are you still sticking with squats and deadlifts?`
- **Dry-run queue preflight (`organic_short_queue.py` without `--apply`):** Passed cleanly across all four platform targets (`facebook 47105`, `instagram 67203`, `tiktok 58181`, `youtube 46963`).
- **Waitlist dry run (`video_topup.py --assume-free 1000`):** Confirmed `DS-82` slots cleanly on `Tue 2027-03-02 09:00 AM Central` (`still waiting: 0`).
- **Ad guard (`python3 scripts/blotato/ad_guard.py --scan`):** `scanned 159 scheduled posts against 70 ads and 87 ad video ids - CLEAN`.
- **Cover audit (`python3 scripts/blotato/cover_audit.py`):** `scheduledPosts: 159`, `issues: []` (0 issues).
- **Facebook live cover registry:** All `234 / 234` entries synced with `0` missing files on both M6 (`~/.absbyai/fb-reel-covers/`) and M2 (`~/.absbyai/fb-reel-covers/`), matching exact first caption line (`Stop doing squats and deadlifts. These are the only 3 leg exercises I do every week to build thick legs without the risk of injury.`) and SHA-256 `81f48029afd997b6`.
- **Paid API cost:** `$0`.

## Open Release-Time Checks (After Publication)

- Public cover tile visual check on YouTube Shorts, Instagram, Facebook, and TikTok once published.
- Post-release YouTube pinned comment check and automatic Short article eligibility check via `sixpackabs-article-gap-daily`.

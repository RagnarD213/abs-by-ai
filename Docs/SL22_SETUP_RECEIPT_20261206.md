# What To Buy Shorts (SL-22): Setup Complete, Waiting To Publish

Updated December 6, 2026. CONTENT (SFL), organic Shorts/Reels/TikToks. Setup owner: Antigravity on M6.

Parent long-form video: **RO-20C** (**What To Buy For Your Health At Every Income Level**, config `scripts/blotato/configs/ro20c-what-to-buy.json`, scheduled Wednesday, December 16, 2026 at 9:00 AM Central, kitchen set). Per the dated release phases (`scripts/blotato/release_phases.py`), kitchen Shorts air in Phase 4 (February 2027 onward) and never before their parent long-form is public.

## Status Summary

All three approved Shorts are prepared across all four platforms (YouTube Shorts, Facebook, Instagram `@danrosefit`, and TikTok), backed up with exact checksum verification across Expansion (`Short-form video content/whattobuy SL-22/`), M2 Extreme (`/Volumes/Extreme/Short-form video content/whattobuy SL-22/`), and public Google Drive, and queued on the shared waiting list (`scripts/blotato/video_waitlist.json`) behind earlier approved entries.

- **Projected release dates (shared waitlist, not live schedules yet):**
  - **Short 1 (`SL-22-1`, Buy Salmon Before You Fund Your 401k):** Monday, February 15, 2027 at 9:00 AM Central (`2027-02-15T15:00:00.000Z`). Approved cover **X2**.
  - **Short 2 (`SL-22-2`, Pick The Gym With The Most Ripped People):** Thursday, February 25, 2027 at 9:00 AM Central (`2027-02-25T15:00:00.000Z`). Approved Round 2 cover **X2**.
  - **Short 3 (`SL-22-3`, Healthy Food Is Cheaper Than Junk Food):** Friday, February 26, 2027 at 9:00 AM Central (`2027-02-26T15:00:00.000Z`). Approved Round 2 cover **X3**.
- **Why waitlisted:** Live Blotato queue reads `174 / 200` (`26` open slots), with earlier waiting entries ahead in `scripts/blotato/video_waitlist.json` that claim those open slots in order. Entries never jump the line. No per-video automation was created; the shared top-up routine (`scripts/blotato/video_topup.py`) schedules all three Shorts in order once earlier entries clear and capacity opens. No live Blotato schedule IDs exist yet.
- **Edit Queue:** `SL-22` stays `finalized` with a setup-complete and waitlist note until all twelve live Blotato schedules exist and read back.
- **Articles:** Handled after release by `sixpackabs-article-gap-daily`.

## Approved Masters, SRTs, Covers, and Backups

All three approved Look C + Voice A final MP4s (plus `.audio_gate.json`, `.deliver_gate.json`, `.framing_proof.jpg`, `whattobuy-SHORTS.md`), SRT subtitle files, and all twelve approved cover files (`S1-X2-*`, `S2-R2-X2-*`, `S3-R2-X3-*`, 28 files total) are checksum-verified identical across:
1. Expansion / project folder: `Short-form video content/whattobuy SL-22/` (28 files)
2. M2 Extreme: `/Volumes/Extreme/Short-form video content/whattobuy SL-22/` (28 files, SHA-256 parity verified, 0 mismatches)
3. Public Google Drive folder: https://drive.google.com/open?id=1hNIVsMttXPfIH-Y5MC6pncNnyL3vXBeA (28 files, MD5 parity verified, 0 mismatches)
4. Approved cover originals + approval ledger: `Short-form video content/covers/approved-sl22/` (`picks.json`, blind picks logged via `blind.py pick`, zero paid API spend)

### Short 1: Buy Salmon Before You Fund Your 401k (`SL-22-1`)

- **Approved master:** `whattobuy-short1_buy-salmon-before-you-fund-your-401k.mp4`, `88,051,064` bytes, `56.723 s`, `1,700` frames, SHA-256 `5d026ecf4c581f016b58a1239fe9fcce5a753159ee0924a8647d0ae059e79e37`.
- **Classification & AI flag:** Organic (`content_type: "organic"`, `kitchen: true`); `ai_generated: false` (zero AI video clips).
- **SRT:** `Buy Salmon Before You Fund Your 401k - SL-22-1.srt` (`52` cues, `2,747` bytes).
- **Approved cover (`X2`, approved 2026-12-02, Dan: "X2, finalize and install X2 for short one"):**
  - Instagram PNG (`S1-X2-Instagram.png`): `1,878,743` bytes, SHA-256 `3d49654b934c39c80c6f8c951f36288ffe6d1de30d05bdd50401cdd22849d583`
  - Facebook JPG (`sl22-s1-X2-approved.jpg`): `497,117` bytes, SHA-256 `11a32199a20e037aa8da6681b559da93b04e0269001da1a6b4f3df5bb6606523`
  - YouTube JPG (`S1-X2-YouTube.jpg`): `565,426` bytes (< 2 MB limit), SHA-256 `3d62b8608f9a6011c1734905b5c1161c21fd60e676c8a077f0936e12812caa66`
- **TikTok cover-first derivative (`sl22-short1-tiktok.mp4`):** `88,218,322` bytes, SHA-256 `3f8fdb92b6a24253b61234966a92c8a2ea629108ac06713922a95d96a4745f77`, frames `1700 -> 1701`, cover PSNR `49.78 dB`, AAC ADTS bit-identical (`f6486ba8995e47fa0768e7903bb460935204498a0ed0c5c45eefcf8e3e4f2b8a`), VideoToolbox hardware decode passed with 0 errors, frame 0 visually inspected.
- **Blotato uploads (4/4 full-download SHA-256 verified):**
  - Master video: `https://database.blotato.io/storage/v1/object/public/public_media/a836fa29-cde6-464e-8712-36d8a0de9f32/42bc3002-230f-429a-b79d-30f913061c66.mp4`
  - TikTok video: `https://database.blotato.io/storage/v1/object/public/public_media/a836fa29-cde6-464e-8712-36d8a0de9f32/201c23da-1801-4ff4-a4b7-60b365b62918.mp4`
  - Instagram cover: `https://database.blotato.io/storage/v1/object/public/public_media/a836fa29-cde6-464e-8712-36d8a0de9f32/be335758-edc5-40bf-94a8-8063add95f04.png`
  - YouTube cover: `https://database.blotato.io/storage/v1/object/public/public_media/a836fa29-cde6-464e-8712-36d8a0de9f32/d578afb4-137e-429f-8954-009367bb6087.jpg`
- **Config:** `scripts/blotato/configs/sl22-short1-buy-salmon-before-you-fund-your-401k.json`
- **Engagement prompt / YouTube pinned comment:** `Do you spend more on good food each month or on your retirement account?`

### Short 2: Pick The Gym With The Most Ripped People (`SL-22-2`)

- **Approved master:** `whattobuy-short2_pick-the-gym-with-the-most-ripped-people.mp4`, `91,170,573` bytes, `52.085 s`, `1,561` frames, SHA-256 `84dc641893940fff2aa2d65c6799119cc6286f04b727ce5d5bd96311aca623da`.
- **Classification & AI flag:** Organic (`content_type: "organic"`, `kitchen: true`); `ai_generated: false` (zero AI video clips).
- **SRT:** `Pick The Gym With The Most Ripped People - SL-22-2.srt` (`47` cues, `2,549` bytes).
- **Approved Round 2 cover (`R2-X2`, approved 2026-12-06, Dan: "Let's do X2 for short 2 and X3 for short 3"):**
  - Instagram PNG (`S2-R2-X2-Instagram.png`): `1,878,229` bytes, SHA-256 `f216a4dbd49ca0675463f068803a4f968845180c0f5c53fee150b3693a0e2b07`
  - Facebook JPG (`sl22-s2-X2-approved.jpg`): `502,559` bytes, SHA-256 `d684aaaf673a4acd955429a8e7daa1d421984fa552b1366c53ddb05add795500`
  - YouTube JPG (`S2-R2-X2-YouTube.jpg`): `576,044` bytes (< 2 MB limit), SHA-256 `3cd9c15e2d789b208c394bd9a698c4aeb56e3f414446a6bbc86551e1232ead4c`
- **TikTok cover-first derivative (`sl22-short2-tiktok.mp4`):** `91,331,475` bytes, SHA-256 `ed5f40de86bba80d5569a7faefe2ceaeed916cd38bc76517aa7fc61f17cb1661`, frames `1561 -> 1562`, cover PSNR `49.87 dB`, AAC ADTS bit-identical (`16771c18ac16428088725c6b4f76e9911475747b04020243780081b1f18c8d60`), VideoToolbox hardware decode passed with 0 errors, frame 0 visually inspected.
- **Blotato uploads (4/4 full-download SHA-256 verified):**
  - Master video: `https://database.blotato.io/storage/v1/object/public/public_media/a836fa29-cde6-464e-8712-36d8a0de9f32/87902fbf-acf4-4d8b-b18d-bdf846dd0294.mp4`
  - TikTok video: `https://database.blotato.io/storage/v1/object/public/public_media/a836fa29-cde6-464e-8712-36d8a0de9f32/619b5678-4a30-43a8-a691-96d651d48314.mp4`
  - Instagram cover: `https://database.blotato.io/storage/v1/object/public/public_media/a836fa29-cde6-464e-8712-36d8a0de9f32/9de0d7a4-e1c7-4337-89c1-6472dd28c5a4.png`
  - YouTube cover: `https://database.blotato.io/storage/v1/object/public/public_media/a836fa29-cde6-464e-8712-36d8a0de9f32/b082f598-dfb5-4e54-9d23-92e3329c0ccd.jpg`
- **Config:** `scripts/blotato/configs/sl22-short2-pick-the-gym-with-the-most-ripped-people.json`
- **Engagement prompt / YouTube pinned comment:** `Do you train harder at a serious gym around jacked people or at a home gym?`

### Short 3: Healthy Food Is Cheaper Than Junk Food (`SL-22-3`)

- **Approved master:** `whattobuy-short3_healthy-food-is-cheaper-than-junk-food.mp4`, `105,585,237` bytes, `58.592 s`, `1,756` frames, SHA-256 `92e046991341eb8baeff89e483c50704e8f468e4a43a073a7b6ad43cbb22136b`.
- **Classification & AI flag:** Organic (`content_type: "organic"`, `kitchen: true`); `ai_generated: true` (contains labeled AI clip `E1c` from RO-20C; YouTube `containsSyntheticMedia` and TikTok `isAiGenerated` enabled).
- **SRT:** `Healthy Food Is Cheaper Than Junk Food - SL-22-3.srt` (`58` cues, `3,052` bytes).
- **Approved Round 2 cover (`R2-X3`, approved 2026-12-06, Dan: "Let's do X2 for short 2 and X3 for short 3"):**
  - Instagram PNG (`S3-R2-X3-Instagram.png`): `1,628,810` bytes, SHA-256 `3ffe49d1f4bafb976dc6e39fdf1428bd422e99c7899821b6dc2ac5a1b68743fc`
  - Facebook JPG (`sl22-s3-X3-approved.jpg`): `434,668` bytes, SHA-256 `5ca710865546cb679437a181fd1ff9426e75dbc1d1ad4ef616c97907740dd8ed`
  - YouTube JPG (`S3-R2-X3-YouTube.jpg`): `484,534` bytes (< 2 MB limit), SHA-256 `bb3b9be992472b0f90975fba200011ef9e8cacdf779f949dfa693221b2f10d1e`
- **TikTok cover-first derivative (`sl22-short3-tiktok.mp4`):** `105,718,766` bytes, SHA-256 `b3f6737b1a65ec2f3ec9212e6940b0bf24f6ec0e6f77a3567d087e45adb84132`, frames `1756 -> 1757`, cover PSNR `49.98 dB`, AAC ADTS bit-identical (`d647f63d07a3c25eaa0f3a6930b9e39f9c44fbd94fb567933c520ce139b816e6`), VideoToolbox hardware decode passed with 0 errors, frame 0 visually inspected.
- **Blotato uploads (4/4 full-download SHA-256 verified):**
  - Master video: `https://database.blotato.io/storage/v1/object/public/public_media/a836fa29-cde6-464e-8712-36d8a0de9f32/0c3d3e99-481c-4804-92ba-76db756b72bf.mp4`
  - TikTok video: `https://database.blotato.io/storage/v1/object/public/public_media/a836fa29-cde6-464e-8712-36d8a0de9f32/b00267f3-3c78-4e7e-80b1-a3956023c8e0.mp4`
  - Instagram cover: `https://database.blotato.io/storage/v1/object/public/public_media/a836fa29-cde6-464e-8712-36d8a0de9f32/2f14050e-7846-4c25-bc9f-f6da6774aad6.png`
  - YouTube cover: `https://database.blotato.io/storage/v1/object/public/public_media/a836fa29-cde6-464e-8712-36d8a0de9f32/651cc681-763a-4efa-af38-00897f01423a.jpg`
- **Config:** `scripts/blotato/configs/sl22-short3-healthy-food-is-cheaper-than-junk-food.json`
- **Engagement prompt / YouTube pinned comment:** `What is your cheapest go-to high-protein meal when you're on a tight budget?`

## Preflight Audits & Live Installer Sync

- **Dry-run queue preflight (`organic_short_queue.py` without `--apply`):** Passed cleanly on Shorts 2 and 3 (all 8 target payloads validated across Facebook `47105`, Instagram `67203`, TikTok `58181`, and YouTube `46963`; Short 1 validated on Dec 2).
- **Ad guard (`python3 scripts/blotato/ad_guard.py --scan`):** `scanned 174 scheduled posts against 69 ads and 87 ad video ids - CLEAN`.
- **Cover audit (`python3 scripts/blotato/cover_audit.py`):** `scheduledPosts: 174`, `issues: []` (0 issues).
- **Facebook live cover registry:** All `231 / 231` entries synced with `0` missing files on both M6 (`~/.absbyai/fb-reel-covers/`) and M2 (`~/.absbyai/fb-reel-covers/`), including `sl22-s1-X2-approved.jpg`, `sl22-s2-X2-approved.jpg`, and `sl22-s3-X3-approved.jpg`.
- **Paid API cost:** `$0`.

## Open Release-Time Checks (After Publication)

- Public tile visual verification on YouTube, Instagram, Facebook, and TikTok once each Short publishes.
- Post-release YouTube pinned comment verification and automatic Short article eligibility check via `sixpackabs-article-gap-daily`.

# Celebrity Ozempic Shorts (SL-29): Setup Complete, Waiting To Publish

Updated December 6, 2026. CONTENT (SFL), organic Shorts/Reels/TikToks. Setup owner: Antigravity on M6.

Parent long-form video: **RO-24** (**Reacting to Celebrity Diets**, https://youtu.be/cbWKs5CuQd0, confirmed public on YouTube since November 15, 2026; superseded private upload `OFObz4wuj0k` is already off `sixpackabs.com` with HTTP 404).

## Status Summary

All three approved Shorts are prepared across all four platforms (YouTube Shorts, Facebook, Instagram `@danrosefit`, and TikTok), backed up with exact SHA-256 verification across M2 Extreme, M2 Expansion, and public Google Drive, and appended to the shared waiting list (`scripts/blotato/video_waitlist.json`) behind earlier approved entries.

- **Projected release dates (shared waitlist, not live schedules yet):**
  - **Short 1 (`SL-29-1`, Why Amy Schumer Quit Ozempic For Zepbound):** Monday, February 22, 2027 at 9:00 AM Central (`2027-02-22T15:00:00.000Z`). Approved Round 2 cover **X1**.
  - **Short 2 (`SL-29-2`, How To Avoid Ozempic Face On Weight-Loss Meds):** Tuesday, February 23, 2027 at 9:00 AM Central (`2027-02-23T15:00:00.000Z`). Approved Round 2 cover **X1**.
  - **Short 3 (`SL-29-3`, Why Stopping Ozempic Brings The Weight Back):** Wednesday, February 24, 2027 at 9:00 AM Central (`2027-02-24T15:00:00.000Z`). Approved Round 2 cover **X2**.
- **Why waitlisted:** Live Blotato queue is at `174 / 200` (`26` open slots), with `62` earlier waiting videos ahead in `scripts/blotato/video_waitlist.json` that claim those open slots first. No per-video automation was created; the shared top-up routine schedules all three Shorts in order as capacity opens. No live Blotato schedule IDs exist yet.
- **Edit Queue:** `SL-29` stays `finalized` (rev 8, synced to Drive) with setup-complete and waitlist note until live schedules exist.
- **Article:** Handled by the existing post-release Shorts routine if a Short qualifies; no setup article required.

## Approved Masters, SRTs, Covers, and Backups

All three approved final MP4s (plus `.audio_gate.json` stamps), speed-adjusted SRT subtitle files, approved Round 2 covers (`X1`, `X1`, `X2`), and lossless TikTok cover-first derivatives are mirrored across:
1. M2 Extreme: `/Volumes/Extreme/Short-form video content/Celebrity Ozempic - SL-29/`
2. M2 Expansion: `/Volumes/Expansion/_internal-offload-20261031/Short-form video content/Celebrity Ozempic - SL-29/final/`
3. Public Google Drive folder: https://drive.google.com/open?id=1urzO48CCNoTtGVa2T5TqNZmf0DZAtl5q (all three master MP4s passed full read-back SHA-256 parity verification; temporary VLC review copies in M2 `Videos to Review` removed after Drive verification).
4. Approved cover originals + approval ledger: `Short-form video content/covers/approved-sl29/` (`picks.json`, blind picks logged via `blind.py pick`, zero paid API spend).

### Short 1: Why Amy Schumer Quit Ozempic For Zepbound (`SL-29-1`)

- **Approved master:** `celebrityozempic-short1_why-amy-schumer-quit-ozempic-for-zepbound.mp4`, `53,024,534` bytes, `58.84 s` (`1.123x`), `1,763` frames, `-14.8 LUFS` / `-1.3 dBTP`, SHA-256 `c6238532f3cc7643ec7fe3690d73b00928fc4256763f61377bbff1590cfc5e4f`.
- **Classification & AI flag:** Organic (`content_type: "organic"`, no button CTA); `ai_generated: false` (zero AI video clips).
- **SRT:** `celebrityozempic-short1_why-amy-schumer-quit-ozempic-for-zepbound.srt` (`65` cues, `3,346` bytes, SHA-256 `48c6fc4568e2263b05ae2153b6c8abce1ead01c38404922559d5f65a33104365`).
- **Approved Round 2 cover (`R2-X1`, Dan: "For short 1, Amy Schumer, let's go with X1."):**
  - Instagram PNG (`S1-R2-X1-Instagram.png`): `1,266,487` bytes, SHA-256 `afafc46976f638e44389f1336c2956670226431d6332776bd9833abb09449e5d`
  - Facebook JPG (`sl29-s1-X1-approved.jpg`): `369,904` bytes, SHA-256 `a355c2b8ad0a02da0c0f2c3cd4043804ba3de3bcbf8606b0103a4b9f369928fe`
  - YouTube JPG (`S1-R2-X1-YouTube.jpg`): `387,604` bytes (< 2 MB limit), SHA-256 `199ff7cd340da362309c71973aeee62ca68409c0dbbde2780591a0af0024cbeb`
- **TikTok cover-first derivative (`sl29-short1-tiktok.mp4`):** `53,132,007` bytes, SHA-256 `afea05700ec2e567dab17ee87b4a04b3c218de95d6be0e766e0f849b28d70072`, frames `1763 -> 1764`, cover PSNR `51.56 dB`, AAC ADTS bit-identical (`6c99e336bd5592cb3f102c9268af0dd7ef38efc1eedea3d15db34ea2dfb2fdca`), M2 VideoToolbox hardware decode passed with 0 errors, frame 0 visually inspected.
- **Blotato uploads (4/4 full-download SHA-256 verified):**
  - Master video: `https://database.blotato.io/storage/v1/object/public/public_media/a836fa29-cde6-464e-8712-36d8a0de9f32/4eab4ff3-4364-4313-b526-9c788b1c2664.mp4`
  - TikTok video: `https://database.blotato.io/storage/v1/object/public/public_media/a836fa29-cde6-464e-8712-36d8a0de9f32/bfb7cd41-4647-4c1f-90fd-0a9dacdf98c3.mp4`
  - Instagram cover: `https://database.blotato.io/storage/v1/object/public/public_media/a836fa29-cde6-464e-8712-36d8a0de9f32/59c2828a-42cb-4153-908d-076ef8ad4e7a.png`
  - YouTube cover: `https://database.blotato.io/storage/v1/object/public/public_media/a836fa29-cde6-464e-8712-36d8a0de9f32/d7688d15-b3cf-48c6-aae9-2d1154eac81a.jpg`
- **Config:** `scripts/blotato/configs/sl29-short1-why-amy-schumer-quit-ozempic-for-zepbound.json`
- **Engagement prompt / YouTube pinned comment:** `Have you tried Ozempic or Zepbound, and how were the side effects for you?` (not spoken in film; placed in caption and scheduled first-comment plan).

### Short 2: How To Avoid Ozempic Face On Weight-Loss Meds (`SL-29-2`)

- **Approved master:** `celebrityozempic-short2_how-to-avoid-ozempic-face.mp4`, `56,621,602` bytes, `59.76 s` (`1.023x`), `1,791` frames, `-14.1 LUFS` / `-1.2 dBTP`, SHA-256 `5282c782dacbd622c9fe9008efd9a7236ba1ca01e6af2301ff4bd4a618073c1d`.
- **Classification & AI flag:** Organic (`content_type: "organic"`, no button CTA); `ai_generated: true` (contains labeled moving AI newspaper clip at 0:51.7 to 0:54.7; YouTube `containsSyntheticMedia` and TikTok `isAiGenerated` enabled).
- **SRT:** `celebrityozempic-short2_how-to-avoid-ozempic-face.srt` (`62` cues, `3,235` bytes, SHA-256 `df17cbca6e93a7224ecd9386256464d6604929333157dc9c402751e3a3c6c888`).
- **Approved Round 2 cover (`R2-X1`, Dan: "Short 2, How to Avoid Ozempic Face, let's go with X1."):**
  - Instagram PNG (`S2-R2-X1-Instagram.png`): `1,692,957` bytes, SHA-256 `dbc68946212b1b30a91e336be36008a2205e0e70eec33717997cde25cfa313fc`
  - Facebook JPG (`sl29-s2-X1-approved.jpg`): `428,027` bytes, SHA-256 `60ea16c2b93f6d1a1c54aad6a7b28140cc8dfa561a08af7d73a55dfae74c6996`
  - YouTube JPG (`S2-R2-X1-YouTube.jpg`): `459,998` bytes (< 2 MB limit), SHA-256 `e7ca47ad36d9ff22e52a54662440aa1e43f76d3853ebad76da421e3c328268ef`
- **TikTok cover-first derivative (`sl29-short2-tiktok.mp4`):** `56,762,781` bytes, SHA-256 `a90d61dbacc8ba633be41027fd7bfe77cce3a25bbe5cac25dd4a0b4be0e6242f`, frames `1791 -> 1792`, cover PSNR `51.50 dB`, AAC ADTS bit-identical (`ab6151cf5e586c8963ec7eeda2aac5bbb8bad9d7c05245dec66e7bc2caa9ff97`), M2 VideoToolbox hardware decode passed with 0 errors, frame 0 visually inspected.
- **Blotato uploads (4/4 full-download SHA-256 verified):**
  - Master video: `https://database.blotato.io/storage/v1/object/public/public_media/a836fa29-cde6-464e-8712-36d8a0de9f32/67d50a8c-5348-4003-b1fe-0dc4f850a9bc.mp4`
  - TikTok video: `https://database.blotato.io/storage/v1/object/public/public_media/a836fa29-cde6-464e-8712-36d8a0de9f32/036991ad-1d0c-46d0-9376-abe15bbd8fd7.mp4`
  - Instagram cover: `https://database.blotato.io/storage/v1/object/public/public_media/a836fa29-cde6-464e-8712-36d8a0de9f32/084f786a-5e44-44a6-ba68-99c1aba81a61.png`
  - YouTube cover: `https://database.blotato.io/storage/v1/object/public/public_media/a836fa29-cde6-464e-8712-36d8a0de9f32/efe4e124-592a-4a57-b50a-343446e4e33c.jpg`
- **Config:** `scripts/blotato/configs/sl29-short2-how-to-avoid-ozempic-face.json`
- **Engagement prompt / YouTube pinned comment:** `Do horror stories like Sharon Osbourne's make you hesitant to try weight-loss meds?` (not spoken in film; placed in caption and scheduled first-comment plan).

### Short 3: Why Stopping Ozempic Brings The Weight Back (`SL-29-3`)

- **Approved master:** `celebrityozempic-short3_why-stopping-ozempic-brings-the-weight-back.mp4`, `40,882,487` bytes, `50.58 s` (`1.000x`), `1,516` frames, `-14.6 LUFS` / `-1.3 dBTP`, SHA-256 `52d9487a3f61d5cf21123b334e5dc3d3ac2682d6eee35baf894e32300473a3e3`.
- **Classification & AI flag:** Organic (`content_type: "organic"`, no button CTA); `ai_generated: false` (zero AI video clips).
- **SRT:** `celebrityozempic-short3_why-stopping-ozempic-brings-the-weight-back.srt` (`47` cues, `2,442` bytes, SHA-256 `12e2fd2485c794651a67d051ea2e24f15f1233a95b8ed6ee41101f7e836f1926`).
- **Approved Round 2 cover (`R2-X2`, Dan: "short 3, Why Stopping Ozempic Brings the Weight Back, let's go with X2."):**
  - Instagram PNG (`S3-R2-X2-Instagram.png`): `1,306,376` bytes, SHA-256 `46ca082aa8e0230e4b96db39bfcacaf8a2a46ede955238583a06ef7be672549a`
  - Facebook JPG (`sl29-s3-X2-approved.jpg`): `354,966` bytes, SHA-256 `c23538c454a7db24463b099f185fed5480478aa37963e5eca3a15037dcc32648`
  - YouTube JPG (`S3-R2-X2-YouTube.jpg`): `367,879` bytes (< 2 MB limit), SHA-256 `602a02d74c7d02b95929595914fea08483fa3081b03d90560c172f5065d2c3f4`
- **TikTok cover-first derivative (`sl29-short3-tiktok.mp4`):** `40,983,224` bytes, SHA-256 `d5b4ca3e8ca739952a9764ef16b0ef81b072121d0c77eccfb6d1692232ca4a5b`, frames `1516 -> 1517`, cover PSNR `51.66 dB`, AAC ADTS bit-identical (`2b63b05ba67fa87db4977c8a8e6976d1574ea0c1ea37cba99653dace08cd920f`), M2 VideoToolbox hardware decode passed with 0 errors, frame 0 visually inspected.
- **Blotato uploads (4/4 full-download SHA-256 verified):**
  - Master video: `https://database.blotato.io/storage/v1/object/public/public_media/a836fa29-cde6-464e-8712-36d8a0de9f32/a2e33d25-4498-4586-8dd8-44772a11318d.mp4`
  - TikTok video: `https://database.blotato.io/storage/v1/object/public/public_media/a836fa29-cde6-464e-8712-36d8a0de9f32/327c1003-c01d-420d-8027-6bb4e5cadf9a.mp4`
  - Instagram cover: `https://database.blotato.io/storage/v1/object/public/public_media/a836fa29-cde6-464e-8712-36d8a0de9f32/ff97e93d-8be0-4839-b4fb-5e776631e82d.png`
  - YouTube cover: `https://database.blotato.io/storage/v1/object/public/public_media/a836fa29-cde6-464e-8712-36d8a0de9f32/681937b6-4d7e-4089-b3cc-df3dcb8c92dd.jpg`
- **Config:** `scripts/blotato/configs/sl29-short3-why-stopping-ozempic-brings-the-weight-back.json`
- **Engagement prompt / YouTube pinned comment:** `If you took a GLP-1 to get lean, would you stay on a tiny maintenance microdose?` (not spoken in film; placed in caption and scheduled first-comment plan).

## Preflight Audits & Live Installer Sync

- **Dry-run queue preflight (`organic_short_queue.py` without `--apply`):** Passed cleanly on all 3 configs (12 target payloads validated across Facebook `47105`, Instagram `67203`, TikTok `58181`, and YouTube `46963`).
- **Ad guard (`python3 scripts/blotato/ad_guard.py --scan`):** `scanned 174 scheduled posts against 68 ads and 86 ad video ids - CLEAN`.
- **Cover audit (`python3 scripts/blotato/cover_audit.py`):** `scheduledPosts: 174`, `issues: []` (0 issues).
- **Facebook live cover registry:** All `229 / 229` entries synced with `0` missing files on both M6 (`~/.absbyai/fb-reel-covers/`) and M2 (`~/.absbyai/fb-reel-covers/`), including `sl29-s1-X1-approved.jpg`, `sl29-s2-X1-approved.jpg`, and `sl29-s3-X2-approved.jpg`.
- **Paid API cost:** `$0` (all cover images made on subscriptions + local macOS Vision cutouts + local Python layout).

## Open Release-Time Checks (After Publication)

- **Shared top-up activation:** All three entries sit on `scripts/blotato/video_waitlist.json` (projected Feb 22, 23, and 24, 2027 at 9:00 AM Central). Once queued live by the shared top-up routine, verify saved-post hashes and mark `SL-29` as `uploaded` in Edit Queue.
- **Public tile & cover checks:** Queued URLs confirm pre-release integrity only. After publication, visually verify actual public tiles on YouTube Shorts (`@danrosefit/shorts`), Instagram, Facebook (after the 20-minute `com.absbyai.fb-reel-covers` LaunchAgent applies each cover), and TikTok.
- **Post-publish YouTube follow-up:** Verify YouTube pinned comments and Shorts article/skip handling after each Short goes public.

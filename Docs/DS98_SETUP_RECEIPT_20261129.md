# The Only 5 Machines You Need At The Gym (DS-98) setup complete, November 29, 2026

**Scheduled on all four platforms for Monday, January 25, 2027 at 6:00 PM America/Chicago** (`2027-01-26T00:00:00.000Z`). Approved cover **X2** installed and verified. This is a verified live Blotato schedule (queue 182 of 200), not a waiting-list plan. The video has not yet been publicly released.

| Platform | Account ID | Saved schedule ID | Release |
|---|---|---|---|
| Facebook | 47105 (page 1294282227094660) | 7747021 | Monday, January 25, 2027, 6:00 PM Central |
| Instagram (@danrosefit) | 67203 | 7747023 | Monday, January 25, 2027, 6:00 PM Central |
| TikTok | 58181 | 7747024 | Monday, January 25, 2027, 6:00 PM Central |
| YouTube | 46963 | 7747026 | Monday, January 25, 2027, 6:00 PM Central |

Title: **The Only 5 Machines You Need At The Gym**. Standard four-platform organic dedicated Short workflow through Blotato. No retired Instagram mirror, direct YouTube holding upload, native YouTube schedule, or per-video automation was created. Monday, January 25, 2027 at 6:00 PM Central was the earliest open Phase 3 Short slot on the dated Shorts calendar, live Blotato queue, and shared waiting list.

## Approval and exact assets

Dan approved film candidate X2 in the originating DS-98 trial chat and approved cover X2 plus the title, description, engagement question, and release slot on November 29, 2026: *"Okay I like X2. Let's go with X2 title, description, everything looks good. Go ahead and install that"*. The neutral blind pick was logged in the shared blind-image ledger.

- **Approved master (preserved byte-for-byte):** `Short-form video content/DS-98 The Only 5 Machines You Need At The Gym/The Only 5 Machines You Need At The Gym SFC R2 - FINAL.mp4`
  - SHA-256: `100128432a0d902183b33ca8d1e1ec145da61b62077e5dc236168b3bda0a8d2d`
  - Size: 650,401,744 bytes, 1080x1920, 30000/1001 fps, 1552 frames, 51.785067 s, burned captions, 100% real camera footage.
  - SRT SHA-256: `01077f64d1d4770ee0e9f1b0c7a63b1daff090b126c690d12b03764e38ed2fe1` (2,714 bytes, 53 cues).
  - Organic classification confirmed from the actual ending: *"Subscribe to the channel and go to SixPackAbs.com for all my newest videos."* No button CTA; `ai_generated: false`.
  - No human audible listening pass is claimed by this setup task; existing independent checks on the approved X2 master remain unchanged.

| Approved cover export | Bytes | SHA-256 |
|---|---:|---|
| X2-Instagram.png | 1,868,702 | `ea808fcb7637419ed44cec1c7edc90e99b4367b68c2b5957453794d4e39bca00` |
| X2-Instagram.jpg | 444,902 | `fa12332e47ad82bf98f82170b7e154d4f906887434360f5123b3cd09a9185ebb` |
| X2-YouTube.png | 1,963,685 | `7ff002370f1c4289ccea469d8fa248502487c1a5396138ddfd1ef6a0592ae7cc` |
| X2-YouTube.jpg | 471,199 | `109b2fd51d05a03ec70aeeeb508bfceb2c597d55c4adbeba145d1658b936b909` |

Approved covers and `picks.json` are filed in `Short-form video content/covers/approved-ds98/`, the project folder's `approved covers/`, Extreme's `approved covers/`, and Google Drive's `approved covers/`. Both RGB JPEGs are 1080x1920 and well under 2 MB.

## Distribution and TikTok derivatives

Because the approved master is 650.4 MB (above Blotato's 400 MB and Instagram's ~300 MB upload caps), a checked 15 Mbps H.264 High distribution derivative was created without altering the approved master:

- **Distribution derivative (`ds98-only-5-gym-machines-distribution.mp4`):**
  - SHA-256: `0d8df7a6c5c3f8f932726aff25aec0b2fb04adaf341b9921399da0cc5de2fd6e`
  - Size: 76,850,171 bytes, 1080x1920, H.264 High, `yuv420p`, explicit BT.709 color tags, 1552 video packets, 51.785067 s.
  - Full VideoToolbox decode passed with zero errors; 1.0 s frame PSNR vs master = 41.16 dB and visually matched.
  - Audio AAC ADTS SHA-256 `8c20d0dec68664e954695cc1b5ec61a9175add563b878af11ff146271d6761e9` (2,429 packets) is bit-identical to the approved master.
- **TikTok cover-first derivative (`ds98-only-5-gym-machines-tiktok.mp4`):**
  - SHA-256: `cfb3f9bcb694d03a2d9a2dc4bbcfb1cabc2ad1ea909f2c46f15def9378c6f3b6`
  - Size: 76,999,873 bytes, 1080x1920, 1553 video packets (1552 + 1 prepended X2 Instagram cover frame), explicit BT.709 color tags applied via lossless stream copy, 51.818 s.
  - Frame 0 PSNR against approved X2 Instagram cover = 44.08 dB (threshold 30 dB) and visually verified at native resolution; full VideoToolbox decode passed with zero errors; AAC ADTS SHA-256 bit-identical to the approved master.

## Uploaded, saved-post, and preflight verification

- All four publishing assets (distribution video, TikTok cover-first video, Instagram cover PNG, YouTube cover JPG) were uploaded to Blotato and independently downloaded to confirm exact byte counts and SHA-256 matches.
- After queueing, all four saved Blotato schedules (`7747021`, `7747023`, `7747024`, `7747026`) were independently re-read and their actual saved media and cover URLs were downloaded and SHA-256 matched against the verified local files.
- Config: `scripts/blotato/configs/ds98-only-5-gym-machines.json`. Private verification logs: `/Users/danrrose/Projects/_edit_work/DS-98-setup/publishing/`.
- Both pre-write and post-write `ad_guard.py --scan` (178 then 182 posts) returned CLEAN, and `cover_audit.py` returned 0 issues.
- Facebook cover `scripts/blotato/fb_covers/ds98-X2-approved.jpg` (SHA-256 `fa12332e47ad82bf98f82170b7e154d4f906887434360f5123b3cd09a9185ebb`) is registered with the exact first caption line in `scripts/blotato/fb_reel_covers.json` and synced to both M6 (`~/.absbyai/fb-reel-covers/`) and M2 (`~/.absbyai/fb-reel-covers/`) live installers.

## Metadata, engagement, article, and backups

- **Engagement prompt / pinned comment:** `"Which of these 5 gym machines is your favorite, or which one would you swap out?"` Placed in Instagram and Facebook captions and scheduled first comments, TikTok caption, and YouTube description, and saved in `pinned_comment` for the shared post-release YouTube pin routine. Not posted or pinned yet because the video is scheduled for January 25, 2027.
- **Article:** Dedicated Short; handled automatically after public release by the shared `sixpackabs/articles/gap.py` routine (no setup-time article required).
- **Verified backups (all four copies of master + SRT, plus approved covers and publishing package):**
  - Preserved internal source: `/Users/danrrose/.codex/video-trials/DS-98/review/round2-full-film-candidate/X2.mp4`
  - Project folder (Expansion): `Short-form video content/DS-98 The Only 5 Machines You Need At The Gym/`
  - Extreme drive: `/Volumes/Extreme/Short-form video content/DS-98 The Only 5 Machines You Need At The Gym/`
  - Google Drive public folder: https://drive.google.com/open?id=1j0Kb9RhzEx0sAP9fId7sv9OpnVHE_g7W (master, SRT, `approved covers/`, and `publishing package/` all SHA-256 verified).

## Edit queue and post-release checks

- Reconciled `Handoffs/video-editing/jobs.json` across all 265 jobs (replacing the stray 1-entry synthetic file with the merged authoritative revisions from Git HEAD and Drive), then marked **DS-98** as `uploaded` (`00-MASTER.md` updated and live Drive status file uploaded). Native Claude artifact DB mirror remains pending for the next Claude session's `queue.py pending` pass.
- Cover review page remains accessible at `http://127.0.0.1:9968/`.
- Post-release public tile checks across YouTube, Facebook, Instagram, and TikTok, YouTube pinned comment verification, and the post-release Short article check remain future release-time checks handled by the existing shared routines. Queued thumbnail URLs are not proof of future public appearance.

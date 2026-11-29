# How To Do M100s (DS-25) setup complete, November 29, 2026

**Scheduled on all four platforms for Tuesday, January 26, 2027 at 9:00 AM America/Chicago** (`2027-01-26T15:00:00.000Z`). Approved thumbnail **X5** installed and verified. This is a verified live Blotato schedule (queue 186 of 200), not a waiting-list plan. The video has not yet been publicly released.

| Platform | Account ID | Saved schedule ID | Release |
|---|---|---|---|
| Facebook | 47105 (page 1294282227094660) | 7748213 | Tuesday, January 26, 2027, 9:00 AM Central |
| Instagram (@danrosefit) | 67203 | 7748215 | Tuesday, January 26, 2027, 9:00 AM Central |
| TikTok | 58181 | 7748216 | Tuesday, January 26, 2027, 9:00 AM Central |
| YouTube | 46963 | 7748217 | Tuesday, January 26, 2027, 9:00 AM Central |

Title: **How To Do M100s (3-Minute Home Cardio That Beats 20 Minutes Of Jogging)**. Standard four-platform organic dedicated Short workflow through Blotato. No retired Instagram mirror, direct YouTube holding upload, native YouTube schedule, or per-video automation was created. Tuesday, January 26, 2027 at 9:00 AM Central was the earliest open Phase 3 non-kitchen Short slot on the dated Shorts calendar, live Blotato queue, and shared waiting list (Monday, January 25 at 6:00 PM Central was taken by DS-98 earlier on November 29).

## Approval and exact assets

Dan approved the 64.03s Round 2 cut (Look A colour + Voice A warm bass), requested the minimum speed-up to sit cleanly under 1 minute, and on November 29, 2026 approved the 59.49s Round 3 master, thumbnail **X5**, recommended title, description, and setup: *"Video is approved. Let's go with X5 for the thumbnail. Let's go to the recommended title. Description looks good. This is finalized and approved. Go ahead and set it up with that stuff"*. The neutral blind pick was logged in the shared blind-image ledger.

- **Approved master (preserved byte-for-byte, 115.8 MB, uploaded directly without re-encoding):** `Short-form video content/DS-25 How To Do M100s/ds-25_how-to-do-m100s.mp4`
  - SHA-256: `a06e22ce9a0239c5005b90a9d1eb5650251a64335314bc668f0274d48bfd9fbf`
  - Size: 115,756,827 bytes, 1080x1920, 30000/1001 fps, 1,783 frames, 59.493 s (1.0763x minimum acceleration from R2 64.031 s with pitch/formant-preserving Rubber Band R3 Finer), 12/12 Audio Gate PASS (-14.10 LUFS, -2.50 dBTP, tone error 1.13 dB), burned J2 captions, 100% real camera footage.
  - SRT SHA-256: `50e62de4962a99320dac7b269dbf106215b52756cbcf42b5cb6030798e499ae9` (3,795 bytes).
  - Organic classification confirmed from the actual ending: *"Try M100s today and comment to let me know how they work for you."* No button CTA; `ai_generated: false`.

| Approved cover export | Dimensions | Bytes | SHA-256 |
|---|---|---:|---|
| X5-Instagram.png | 1080x1920 | 1,709,247 | `6300e3fa35dd7ac16bd5e43126b9aea232cd2222ba1467f26e480876126b0b5b` |
| X5-Instagram.jpg | 1080x1920 | 530,004 | `cb3a5fabde05655fcabc0bfd4d046da25cefe01648bcd0beb1fdc713d8955173` |
| X5-YouTube.png | 1080x1920 | 1,759,179 | `f8dfb6f65e5735633803b28ae28f4cbc11bc21d824faf9d5d3221c7e60331eff` |
| X5-YouTube.jpg | 1080x1920 | 525,647 | `21d142adc11be32aa0cd72ef09d7e5d07ecbfdedaafb9b63e33db09c63ca4b39` |

Approved native 1080x1920 covers and `picks.json` are filed in `Short-form video content/covers/approved-ds25/`, `Short-form video content/DS-25 How To Do M100s/approved covers/`, Extreme's `approved covers/`, and Google Drive's `approved covers/`. Both RGB JPEGs are 1080x1920 and well under 2 MB.

## TikTok cover-first derivative

- **TikTok cover-first derivative (`ds25-how-to-do-m100s-tiktok.mp4`):**
  - SHA-256: `6085650a634206f254c2c7db4d04776896b7381dfa655b494b62fdf8b7b0b9fb`
  - Size: 115,899,466 bytes, 1080x1920, 30000/1001 fps, 1,784 video frames (1,783 lossless stream-copied master frames + 1 prepended approved X5 Instagram cover frame), 59.526 s.
  - Full VideoToolbox decode passed with zero errors; frame 0 PSNR vs approved X5 Instagram PNG = 32.83 dB (threshold 30 dB) and visually verified at native resolution.
  - Audio AAC ADTS SHA-256 `fa25f98ede27116fa4fa23e1b31233f432a1d69baba0ef3f9cb57de1939de053` is bit-identical to the approved master. `videoCoverTimestamp: 0`.

## Uploaded, saved-post, and preflight verification

- All four publishing assets (master MP4, TikTok cover-first MP4, Instagram cover PNG, YouTube cover JPG) were uploaded to Blotato and independently downloaded to confirm exact byte counts and SHA-256 matches.
- After queueing, all four saved Blotato schedules (`7748213`, `7748215`, `7748216`, `7748217`) were independently re-read and their actual saved media and cover URLs were downloaded in full and SHA-256 matched against the local approved files.
- Config: `scripts/blotato/configs/ds25-how-to-do-m100s.json`. Verification log: `/Volumes/Expansion/_edit_work/DS-25/r3/publish/saved-post-verification.json`.
- Both pre-write (182 posts) and post-write (186 posts) `ad_guard.py --scan` returned CLEAN, and `cover_audit.py` returned 0 issues.
- Facebook cover `scripts/blotato/fb_covers/ds25-X5-approved.jpg` (SHA-256 `cb3a5fabde05655fcabc0bfd4d046da25cefe01648bcd0beb1fdc713d8955173`) is registered with the exact first caption line in `scripts/blotato/fb_reel_covers.json` and synced to both M6 (`~/.absbyai/fb-reel-covers/`) and M2 (`~/.absbyai/fb-reel-covers/`) live installers.

## Metadata, engagement, article, and backups

- **Engagement prompt / pinned comment:** `"Try M100s today and drop your time in the comments. Did you finish all 100 reps under 3 minutes?"` Placed in Instagram and Facebook captions and scheduled `firstComment`, TikTok caption, and YouTube description, and saved in `pinned_comment` for the shared post-release YouTube pin routine. Not posted or pinned yet because the video is scheduled for January 26, 2027.
- **Article:** Dedicated Short; handled automatically after public release by the shared `sixpackabs/articles/gap.py` routine (no setup-time article required).
- **Verified backups (master + SRT + approved covers):**
  - M2 internal SSD backup: `~/Projects/_edit_work/DS-25-r3-backup/ds-25_how-to-do-m100s.mp4`
  - Project folder (Expansion): `Short-form video content/DS-25 How To Do M100s/` (and `Short-form video content/ds-25_how-to-do-m100s.mp4`)
  - Extreme drive: `/Volumes/Extreme/Short-form video content/DS-25 How To Do M100s/`
  - Google Drive public folder: https://drive.google.com/open?id=1RS0Rp6yfY_i3WCK8vQPjRb1WF0UVbJ_R

## Edit queue and post-release checks

- Marked **DS-25** as `uploaded` (rev 14) via `queue.py set DS-25 uploaded`, updated `Handoffs/video-editing/00-MASTER.md`, and uploaded the live Drive status file.
- Combined review page remains accessible at `http://127.0.0.1:9847/`.
- Post-release public tile checks across YouTube, Facebook, Instagram, and TikTok, YouTube pinned comment verification, and the post-release Short article check remain future release-time checks handled by the existing shared routines. Queued thumbnail URLs are not proof of future public appearance.

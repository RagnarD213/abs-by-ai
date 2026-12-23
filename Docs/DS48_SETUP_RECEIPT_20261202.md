# Jump Rope Shorts setup, December 2, 2026

**Setup complete, on the shared waiting list. No live schedules or publication yet.**

Dan approved the complete 54.6546-second R1 with colour B, voice A and original portrait framing, then picked X2: “Let's go with X2. Go ahead and complete the YouTube Shorts and social setup.” The five-choice review was explicitly authorized with “Show the five now”. [Approved cover and setup status](http://127.0.0.1:10249/). [Approved film](http://127.0.0.1:10248/).

## Queue and current plan

All four targets are prepared: YouTube Shorts 46963, Facebook 47105/page 1294282227094660, Instagram @danrosefit 67203, TikTok 58181. The retired Instagram mirror is excluded.

The live Blotato queue has 197 of 200 slots occupied; the release needs four slots. No partial release was created. One entry for DS-48 is in `scripts/blotato/video_waitlist.json`. The maintained `video_topup.py --assume-free 1000` dry run read back **Wednesday, February 17, 2027 at 9 AM America/Chicago**, `2027-02-17T15:00:00.000Z`, after earlier waiting videos. The planned date is saved in the config, waiting list and calendar. This is a waiting-list plan, not a live schedule. The existing shared daily top-up routine owns scheduling when room opens. No per-video automation or new handoff was started.

Config: `scripts/blotato/configs/ds48-jump-rope-treadmill.json`. The edit remains `finalized` until four actual posts exist and are read back; its queue note and master list were updated. Drive status upload succeeded.

## Approved files and backups

The source is organic content: its ending asks viewers to subscribe and visit SixPackAbs.com. No ad-button CTA. No re-render or audio change was made to the approved master.

Master SHA-256: `8720f763a3b7ffebd8cf70e4c7b1d7840e3937c06cb4a3621ddaa04770421b05`. MD5: `4b54b2262c886856e5a43ce72ece996b`. Size: 43,208,171 bytes.

Verified matching master and subtitle copies:

- Project delivery on M2: `Short-form video content/DS-48 - Jump Rope Treadmill - FINAL/`.
- M2 attached SSD: `/Volumes/Extreme/Short-form video content/DS-48 - Jump Rope Treadmill - FINAL/`.
- [Google Drive final package](https://drive.google.com/drive/folders/1hdIwguN3ZxgMW5yVZjsYNROqzfsL9QOT). Seven files matched local size and Drive MD5. Connector readback confirmed anyone-with-link reader access, discovery off.

Master staging, all chosen cover files, scripts and receipts: `Media/ds48-setup-20261202/`. Canonical approved cover pair on M2: `Short-form video content/covers/approved-ds48/`. X2 preserves the exact reviewed layout; exports came from the originals, not reduced review JPEGs. All headlines are code-rendered. Source/model provenance stays private in the work packet.

- `DS-48-X2-instagram.png`: `5956485c99036f112e28c2f946fa8832cbe39dae39d96ac956062469626037bc`, 1,216,974 bytes.
- `DS-48-X2-instagram.jpg`: `bce1c102d8407a888afb6a835561e9dde6c0afe6466b4c14f4a9d8ea049b3a3a`, 290,316 bytes.
- `DS-48-X2-youtube.jpg`: `35bde191f5cfcb9f5b27dcd6b344f19c420664b1b3c8f4ced2874c544e1b4c4a`, 305,057 bytes.
- `DS-48-X2-youtube.png`: `b517b51edcd735c8bbfc890e44f189aef45d199ecd54088ba40f3f720bbe95d9`, 1,728,348 bytes.

## Platform preparation and verification

The YouTube cover is portrait 1080x1920 JPEG under 2 MB; Instagram uses its separate 1080x1920 PNG. Both CDN downloads decoded and fully matched the approved local files. Facebook's approved JPEG and exact first caption line are registered in the repository and live installers on M6 and M2; copied image hashes match.

TikTok has exactly one added X2 cover frame: 1638 original picture frames to 1639. Every source coded picture payload matches after the first frame; H.264 SPS/PPS/SEI metadata insertions are documented separately. All 2562 original audio packets and the AAC payload hash match. Full hardware decoding through M2's normal render queue returned zero errors. Frame-zero PSNR against the approved cover is 50.17 dB, and its decoded appearance was inspected. This is silent numerical/file verification, not a new audible listen. TikTok target uses `videoCoverTimestamp: 0`.

The approved film contains real footage and graphics; realistic AI footage is absent, so upload AI flags are false. The cover image does not change that flag. Existing edit gate results remain untouched: audio PASS, two legacy framing failures retained separately from owner approval.

All four publishing assets were uploaded, downloaded in full and SHA-256 checked:

| Asset | Bytes | SHA-256 | Uploaded file |
|---|---:|---|---|
| master | 43,208,171 | `8720f763a3b7ffebd8cf70e4c7b1d7840e3937c06cb4a3621ddaa04770421b05` | [File](https://database.blotato.io/storage/v1/object/public/public_media/a836fa29-cde6-464e-8712-36d8a0de9f32/2c07e3de-ffe6-45a5-8a75-95aa7fa25f58.mp4) |
| instagram_cover | 1,216,974 | `5956485c99036f112e28c2f946fa8832cbe39dae39d96ac956062469626037bc` | [File](https://database.blotato.io/storage/v1/object/public/public_media/a836fa29-cde6-464e-8712-36d8a0de9f32/703ede66-fad3-460d-b4d7-f59e7d613eee.png) |
| youtube_cover | 305,057 | `35bde191f5cfcb9f5b27dcd6b344f19c420664b1b3c8f4ced2874c544e1b4c4a` | [File](https://database.blotato.io/storage/v1/object/public/public_media/a836fa29-cde6-464e-8712-36d8a0de9f32/98eb7223-e751-4eba-837a-df48ef7a5779.jpg) |
| tiktok | 43,310,882 | `1377dd214ac63f3abe8d0c7639b441685fcb6dd1ae77a049025e6ae9ed7a6e56` | [File](https://database.blotato.io/storage/v1/object/public/public_media/a836fa29-cde6-464e-8712-36d8a0de9f32/9ef6af1e-960d-45a0-8de4-5ddef6a0f8da.mp4) |

The exact four-platform plans passed the shared cover guard. Live queue cover audit: 197 posts, zero issues. Before/after `ad_guard.py --scan`: CLEAN. Final captions contain the engagement question once per platform, with scheduled first-comment fields on Facebook and Instagram. No live DS-48 post IDs exist yet.

## Metadata, article and release checks

Title: **Why Jump Rope Beats The Treadmill For Fat Loss**. Descriptions/captions are based on Dan's filmed wording and a clean five-passage writing pass; hard writing checks passed. Organic links use the AbsByAI.com root with tracking. No new research claims, stories or offers were added. No chapters are used for this Short.

Engagement prompt: “Do you prefer jump rope or the treadmill?” It appears in the captions and supported scheduled first comments; the question itself is caption-only. The film already includes a subscribe CTA. The YouTube owner comment/pin is handled after publication by existing release workers and `youtube-pinned-comment-daily`. Actual comment IDs and visible pins are still unverified.

Article: dedicated Short, nothing to write at setup. The existing post-release routine writes a 300-to-500-word searchable-question article or records a skip reason.

Public cover verification remains outstanding until release on all four platforms. Queued cover URLs and timestamp settings do not prove actual public tiles. Existing shared cover monitors verify and repair them without deleting/re-uploading the video. No publication or public-cover success is claimed here.

New paid generation/API provider charges: $0. New generated video assets: zero. No edit slot was acquired for setup.

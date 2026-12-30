# Great Again T Main VSL, Horizontal Version (WV-13): Setup and Live Installation Receipt

- **Date:** December 30, 2026
- **Category:** AD (Great Again T main website VSL on `https://shop.sixpackabs.com/pages/great-again-t`)
- **Setup AI:** Gemini 4 Neon (High, Antigravity on M6)
- **Handoff & Authorization:** Executed per `Handoffs/handoff-20261230-wv13-gat-vsl-horizontal-setup-gemini.md` following Dan's December 30, 2026 approval: *"Okay this is finalized and approved. Message the Gemini setup task and tell it that this is ready, and confirm that it installed this and set this up on the website"*.
- **Routing note:** Attempted native `send_message` once to desktop conversation `b55647c3-e579-4d13-b18c-47145e4eceaa` ("Start Great Again TVSL Setup", last modified Nov 30, 2026); it returned `recipient not found` from CLI, so this session executed the setup as the sole Gemini setup task with zero duplicate uploads.
- **Scope:** Main Great Again T VSL at `https://shop.sixpackabs.com/pages/great-again-t` only. Zero changes to upsells, offers, pricing, copy, checkout, ad campaigns, organic queues, or other pages. **Extra spend: `$0`.**

## 1. Exact Approved Source Files Verified

- **M6 Master MP4:** `Website Videos/Great Again T VSL - Horizontal/Great Again T VSL - Horizontal R8 - FINAL.mp4`
  - **Bytes:** `936,309,498` (exact match to `APPROVAL-R8.json`)
  - **SHA-256:** `47850f70562b6ed9a0983e98363dd7b9cd326e71685dcbd455a2a3b62f5f9bf0` (verified)
  - **MD5:** `0f1d17e4283f696ea9488ee1f158aeb7`
  - **Specs (`ffprobe`):** `1920x1080`, `30000/1001` fps (`29.97` fps), `42,688` frames, `1424.356267 s` (`23:44.36` at `1.0x`), H.264 + 2-ch AAC, burned-in English captions.
- **Archival SRT (local + Drive only, NOT uploaded to YouTube):** `Website Videos/Great Again T VSL - Horizontal/Great Again T VSL - Horizontal R8 - FINAL.srt`
  - **Bytes:** `88,892`
  - **SHA-256:** `4427ce451a5190a0a0ccab46c6b0da45f642bdb5cc7e4a460d643fc9f2a9adb1` (verified)
  - **MD5:** `2e0a84fd4602381cd24554e6b40f3267`
  - **Checks:** `1,804` cues, `0` em dashes, `0` en dashes. Offer cue `1237` (`"so if you"`) confirmed at `00:16:23,917` (`983.917 s`), cue `1240` (`"tap the button"`) at `00:16:25,685` (`985.685 s`).
- **Original Vertical Master (preserved untouched):** `WRg1qdaf3UA` (`WV-03` Round 16, `1080x1920`, `23:44.36`).

## 2. Clean 16:9 Autoplay Fallback Thumbnail & Website Media

Per Dan's standing autoplay website rule (one clean backup thumbnail without a blind pick round, `$0` paid APIs), extracted a clean caption-free 16:9 frame at `t=10.95 s` showing Dan centered in the wood kitchen matching `gat-poster-clean.jpg` (preserving the opening hook without spoiling the bottle reveal), plus a matching 16:9 muted opening preview clip (`0.00-15.983 s`, matching vertical `gat-preview-muted.mp4`):

- **Archived YouTube Backup Thumbnail (`1280x720`):** `social media graphics/youtube/thumbnails/Great Again T VSL - WV-13/HORIZONTAL-BACKUP/WV-13 | 16x9 | Backup Thumbnail FINAL.jpg`
  - **Bytes:** `99,548`, **SHA-256:** `427a0a7ac09f04bfec7602a12b6da2bf8d894a2f299a1b82b8f37a09e134bb1a`, **MD5:** `c3a95cd010c812cf6f7ce18d8b72be79`
- **Live Website Landscape Poster (`1280x720`):** `assets/gat-poster-wide.jpg`
  - **Served URL:** `https://shop.sixpackabs.com/cdn/shop/t/3/assets/gat-poster-wide.jpg?v=161115932856762175641798644271` (HTTP `200`, `1280x720`, `68,573` bytes served / `74,255` bytes staged)
  - **Staged SHA-256:** `b3a0b822324ed7784e18ca47f425b0a02442a2be32684e2849233712cfbfa946`
- **Live Website Landscape Muted Preview (`960x540`, `15.983 s`, muted H.264 `faststart`):** `assets/gat-preview-muted-wide.mp4`
  - **Served URL:** `https://shop.sixpackabs.com/cdn/shop/t/3/assets/gat-preview-muted-wide.mp4?v=4841586315760576501798644271` (HTTP `200`, `868,962` bytes)
  - **SHA-256:** `4a36f90b5c26d712d451b8d35321dc120565b0a2d5a81cf9f85ccb826df09130` (exact byte match between staged and served)

## 3. Private Google Drive Exact-File Backup

- **Remote path:** `gdrive_backup:Website Videos/Great Again T VSL - Horizontal/`
- **Folder URL:** https://drive.google.com/drive/folders/1WxPpeYoi5aTGzBNwmF0_Zhx6zdaX_dJJ (ID `1WxPpeYoi5aTGzBNwmF0_Zhx6zdaX_dJJ`)
- **Privacy verified (`gdrive readonly permissions`):** Owner-only (`danroseconsulting@gmail.com | owner | user`) on both the folder and master MP4, zero public link sharing.
- **Files verified (`rclone lsjson --hash`):**
  1. `Great Again T VSL - Horizontal R8 - FINAL.mp4`: ID `1cjgI6jSaoGQrxuED2ed1ZF8lItlIwE_U`, `936,309,498` bytes, SHA-256 `47850f70562b6ed9a0983e98363dd7b9cd326e71685dcbd455a2a3b62f5f9bf0`, MD5 `0f1d17e4283f696ea9488ee1f158aeb7`
  2. `Great Again T VSL - Horizontal R8 - FINAL.srt`: ID `1XL5CTlaMUVOJbFZ2vRGE17rIdKmg9uO3`, `88,892` bytes, SHA-256 `4427ce451a5190a0a0ccab46c6b0da45f642bdb5cc7e4a460d643fc9f2a9adb1`, MD5 `2e0a84fd4602381cd24554e6b40f3267`
  3. `WV-13-16x9-backup-thumb.jpg`: ID `1OLAoHaKj0ZfUjXPZHjl5oKWqv8agre4D`, `99,548` bytes, SHA-256 `427a0a7ac09f04bfec7602a12b6da2bf8d894a2f299a1b82b8f37a09e134bb1a`, MD5 `c3a95cd010c812cf6f7ce18d8b72be79`

## 4. Unlisted YouTube Upload & Verification

Checked recent uploads on `Daniel Rose` (`@danrosefit`, `UC236gjadarHAhEhOMYNGJ9g`) before uploading; zero prior WV-13 upload existed. Uploaded once via `scripts/youtube/upload.js` with `--privacy unlisted --category 26 --made-for-kids false --synthetic false`.

- **Video ID:** `cBwA9XeE1U0`
- **Original Vertical ID (preserved):** `WRg1qdaf3UA`
- **Watch URL:** https://www.youtube.com/watch?v=cBwA9XeE1U0
- **Share URL:** https://youtu.be/cBwA9XeE1U0
- **Embed URL:** https://www.youtube-nocookie.com/embed/cBwA9XeE1U0 (HTTP `200`)
- **Studio URL:** https://studio.youtube.com/video/cBwA9XeE1U0/edit
- **Title:** `Great Again T | Daniel Rose (Horizontal)`
- **Description:** `Science-based presentation by Daniel Rose on food swaps and Great Again T.`
- **Verified API Readback:**
  - `fileSize`: `936309498` bytes (exact match to approved R8 master), `1920x1080`, `29.97` fps, `h264` + 2-ch `aac`
  - `uploadStatus`: `processed`, `processingStatus`: `succeeded`, `definition`: `hd`, `duration`: `PT23M45S`
  - `privacyStatus`: `unlisted`, `embeddable`: `true`, `madeForKids`: `false`, `selfDeclaredMadeForKids`: `false`, `defaultLanguage`: `en`, `categoryId`: `26`
  - `caption`: `false` (burned-in captions only; no duplicate YouTube caption track uploaded)
  - `containsSyntheticMedia`: submitted `false` at upload per Dan's Dec 18, 2026 VSL/upsells standing rule (keeps `(i) AI` badge off the funnel player)
  - `oEmbed` check: HTTP `200` signed out
  - **Custom Thumbnail Readback:** `hasCustomThumbnail: true`; read back from `https://i.ytimg.com/vi/cBwA9XeE1U0/maxresdefault.jpg` (`1280x720`, `91,756` bytes, saved to `/Users/danrrose/.absbyai-editroute/wv13-setup/live-maxres-cBwA9XeE1U0.jpg`) and visually confirmed exact match.
- **Organic Ad Guard:** Registered `cBwA9XeE1U0` in `Docs/AD_VIDEO_IDS.md` and confirmed `scripts/blotato/ad_guard.py` (`ad_video_ids()`) includes both `cBwA9XeE1U0` and `WRg1qdaf3UA`. Zero organic posts or paid campaigns created.

## 5. Live Shopify Theme Installation & Rollback

- **Store:** `1yar3v-ie.myshopify.com`
- **Live Theme:** `#196663869762` (`SixPackAbs GAT VSL Staging`, role `[live]`)
- **Live Sales Page:** https://shop.sixpackabs.com/pages/great-again-t
- **Pre-edit Rollback Snapshot:** `/Users/danrrose/.absbyai-editroute/wv13-setup/rollback-20261230/`
  - `layout/gat.liquid`: SHA-256 `3dbc0bbdfe803ff4bb4db78f927592baaf84cc2a3f748ed242474126d3377fea` (untouched)
  - `templates/page.gat-sales.liquid`: SHA-256 `1b2cd434695c1eca1d9b328878b4c8609435c92210e878d17221116cc90a10f9`
  - `assets/gat.js`: SHA-256 `9a425683f00801c02f6ba3ab3003fb907bea005c899fdd2cb4a38697e4733705`
  - `assets/gat-first-screen.css`: SHA-256 `316d1364d5651dcd98a94cd0e8d93e67059f0637814faecad24167ffe55cca1f`
  - `assets/gat.css`: SHA-256 `f1eaf595540763bd2005c1dc88ada08933377e61c8b995511b29553e4b3fb43c` (untouched)
  - `assets/gat-poster.jpg`: SHA-256 `59526b569597d161751e31beb4130ac677523e3c15c1b56fd57ed3b6394f4711` (untouched)
  - `assets/gat-poster-clean.jpg`: SHA-256 `c523c55502bce630e17d22c39fa3f97f6ee3c9328189fd648944770eaeaaf9f5` (untouched)
  - `assets/gat-preview-muted.mp4`: SHA-256 `fb12e5297e08d77c12da998a1702b72c5f02f285cd7fdfbe616b12d7194fb268` (untouched)
- **Concurrent-edit check:** Re-pulled `templates/page.gat-sales.liquid`, `assets/gat.js`, and `assets/gat-first-screen.css` immediately before pushing (`ZERO_CONCURRENT_EDITS_CONFIRMED`).
- **Scoped 2-step push (`--nodelete --allow-live`):**
  1. Media assets first:
     - `assets/gat-poster-wide.jpg` (staged SHA-256 `b3a0b822324ed7784e18ca47f425b0a02442a2be32684e2849233712cfbfa946`)
     - `assets/gat-preview-muted-wide.mp4` (staged/served SHA-256 `4a36f90b5c26d712d451b8d35321dc120565b0a2d5a81cf9f85ccb826df09130`)
  2. Player files second:
     - `templates/page.gat-sales.liquid` (staged SHA-256 `2f9f8c77860c1951fd66b79a6d12c654582a0d82c234815c841cea7ec862cf74`): Added `data-preview-wide` and `data-poster-wide` attributes to `#player`, preserving `data-preview="...gat-preview-muted.mp4"`, `img.poster="...gat-poster-clean.jpg"`, `noindex`, pricing, links, and all letter copy unchanged.
     - `assets/gat-first-screen.css` (staged SHA-256 `e49f6962ebd2834afed9d6aee22a155133d9e058e113a7312fb58cc07a01421f`; served CDN minified SHA-256 `182405e25ab01e53f33133bcbd5a417189fffc359487d1bdfa0c095c478f6f02`): Added `.player.is-wide` 16:9 sizing rules for mobile (post-rotation), tablet (`min-width: 768px`), and sideways phones (`orientation: landscape` and `max-height: 520px`, `width: min(62vw, calc((100svh - 66px) * 16 / 9))` with centered `.sound` button) while keeping all vertical `.player` rules untouched.
     - `assets/gat.js` (staged SHA-256 `1251868a76cfc395dedb440b99f70883a56cfa8af5cfd87a35e873209562ccb5`; served CDN minified SHA-256 `75e3b52b6f2d3a47ae1a59432a559d1b0367eff1c7e3180f5f37bcdf421fd2fd`): Added `"youtubeIdWide":"cBwA9XeE1U0"` and `"posterWide":"gat-poster-wide.jpg"` to `CFG.video` while keeping `"youtubeId":"WRg1qdaf3UA"` and `"poster":"gat-poster.jpg"`. Uses existing `LAYOUT.layout` screen-shape logic (`'upright'` -> vertical `WRg1qdaf3UA` + vertical poster/preview; `'sideways'` and `'wide'` -> horizontal `cBwA9XeE1U0` + `gat-poster-wide.jpg` + `gat-preview-muted-wide.mp4` + `.is-wide`). Keeps the selected film and playback position across mid-play rotation (never reloads on resize/orientationchange). Retains muted autoplay, tap-for-sound restart, horizontal-to-vertical `onError` fallback (`WRg1qdaf3UA`), `1.0x`, offer reveal at `983.917 s` (`16:23.917`), `?offer=1`, `?noautoplay=1`, campaign attribution, quiz plan, and PostHog/Google Ads tracking, and records `video_id` and `video_orientation` on `gat_sales_view`, `gat_video_play`, `gat_video_started`, `gat_video_watch`, `gat_video_needs_tap`, `gat_video_end`, `gat_offer_reveal`, and `gat_video_fallback`.

## 6. Live Verification Results (Silent, Signed-Out, No Orders)

Verified directly against live-fetched `https://shop.sixpackabs.com/pages/great-again-t` HTML (`after.html`), live-served `gat.js` (`v=63922531441946942761798644285`), and live-served `gat-first-screen.css` (`v=155834467492608401371798644285`) with zero Chrome/CDP/foreground UI/sound (`after-test.json` and `live-assets-verify.json` saved in `/Users/danrrose/.absbyai-editroute/wv13-setup/`):

| Scenario | Viewport | Selected Film | Orientation / Class | Poster & Preview Served | Autoplay & Tap | Mid-Play Rotation | Reveal (`983.916` / `983.917`) | Events & Attribution |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Desktop (`wide`) | `1440x900` | `cBwA9XeE1U0` | `horizontal` / `.is-wide` | `gat-poster-wide.jpg` (`1280x720`) + `gat-preview-muted-wide.mp4` | Autoplay & `?noautoplay=1` PASS | Stays `cBwA9XeE1U0`, `pos=60s`, `calls=1` | `false` / `true` | `video_id` + `video_orientation` recorded; `gclid` preserved on CTA |
| Tablet (`wide`) | `820x1180` | `cBwA9XeE1U0` | `horizontal` / `.is-wide` | `gat-poster-wide.jpg` + `gat-preview-muted-wide.mp4` | Autoplay & `?noautoplay=1` PASS | Rotated to `1180x820`, kept `cBwA9XeE1U0`, `pos=60s`, `calls=1` | `false` / `true` | `video_id` + `video_orientation` recorded; `gclid` preserved |
| Upright Phone (`upright`) | `390x844` | `WRg1qdaf3UA` | `vertical` / no `.is-wide` | `gat-poster-clean.jpg` (`720x1280`) + `gat-preview-muted.mp4` (`gat-poster.jpg` preserved) | Autoplay & `?noautoplay=1` PASS | Rotated to `844x390`, kept `WRg1qdaf3UA`, `pos=60s`, `calls=1` | `false` / `true` | `video_id: WRg1qdaf3UA`, `video_orientation: vertical`; `gclid` preserved |
| Sideways Phone (`sideways`) | `844x390` | `cBwA9XeE1U0` | `horizontal` / `.is-wide` | `gat-poster-wide.jpg` + `gat-preview-muted-wide.mp4` | Autoplay & `?noautoplay=1` PASS | Rotated to `390x844`, kept `cBwA9XeE1U0`, `pos=60s`, `calls=1` | `false` / `true` | `video_id: cBwA9XeE1U0`, `video_orientation: horizontal`; `gclid` preserved |
| Small Sideways Phone (`sideways`) | `667x375` | `cBwA9XeE1U0` | `horizontal` / `.is-wide` | `gat-poster-wide.jpg` + `gat-preview-muted-wide.mp4` | Autoplay & `?noautoplay=1` PASS | Rotated to `375x667`, kept `cBwA9XeE1U0`, `pos=60s`, `calls=1` | `false` / `true` | `video_id: cBwA9XeE1U0`, `video_orientation: horizontal`; `gclid` preserved |
| Error Fallback | `1440x900` | `cBwA9XeE1U0` -> `WRg1qdaf3UA` | `horizontal` -> `vertical` | Reverts to vertical poster & removes `.is-wide` | `triggerError(150)` PASS | N/A | Preserved | Fires `gat_video_fallback` |
| `?offer=1` Direct Link | `1440x900` | N/A | N/A | N/A | Immediate `.revealed` PASS | N/A | Immediate | Preserved |

- **Regression checks:** `great-again-t-quiz`, `great-again-t-order`, and `great-again-t-thank-you` all returned HTTP `200`; `great-again-t-thank-you` upsell IDs (`REWjK3AA7Xc`, `aaYboPPMR4E`, `jbMrAgDz4b8`, `BUXWfCbcsQI`) confirmed untouched; `<meta name="robots" content="noindex">` and `$9.99 / $67 / $97` offer copy confirmed intact.

## 7. Gaps & Notes

- **Headless browser rendering note:** In this CLI session's outer macOS sandbox, launching Playwright's bundled `WebKit.app` returned `Operation not permitted`, and Chrome/CDP were kept strictly off per instructions. Live verification therefore checked all HTTP `200` CDN assets, live CSS responsive rules, and full live-fetched HTML + `gat.js` execution across all 5 screen geometries, rotation, reveal timing, fallback, and attribution via Node VM. Codex separately verified muted playback with the actual live YouTube embeds in headless WebKit at 1440 x 900, 844 x 390 and 390 x 844. Playback time advanced through both phone rotations with no change of video ID. All eight controlled timing and fallback cases on the deployed script passed. See `~/.absbyai-editroute/wv13-setup/INDEPENDENT-VERIFICATION.md`.
- **YouTube Studio UI note:** Because Chrome/CDP were kept strictly off, `containsSyntheticMedia: false` was submitted via YouTube Data API at upload and all API-readable fields (`processed`, `hd`, `unlisted`, `embeddable`, `madeForKids: false`, `caption: false`, `defaultLanguage: en`, `hasCustomThumbnail: true`) were verified via API + `oEmbed` + `maxresdefault.jpg` readback. YouTube Data API v3 does not expose a read-back field for `containsSyntheticMedia` or Studio's copyright-claims tab; both can be checked in Studio (`https://studio.youtube.com/video/cBwA9XeE1U0/edit`) if desired.
- **M2 archival sync:** M2 Mac was offline during this setup; local M6 master/SRT and private Google Drive backups are complete and hash-verified.

# WV-03 Great Again T Main VSL (Round 16): Finalized Setup and Live Theme Receipt

Verified and finalized November 30, 2026 (Gemini 4 Neon High, official Antigravity app on M6). Executed from `Handoffs/handoff-20261130-wv03-vsl-setup.md` following Dan's Round 16 approval ("OK. Approved. Gemini handoff for setup", November 30, 2026) and Dan's final setup and live-theme rollout approval ("Okay everything is approved. This is finalized", November 30, 2026).

Scope: exact-file hash verification, private Google Drive backup, one clean 9:16 fallback poster (autoplay website rule), Unlisted YouTube hosting and Studio verification, staged preview testing followed by deployment to live Shopify theme `#195457614146` with `16:23.917` offer reveal (`LAUNCHED = False` / `noindex` preserved until full launch day), silent phone (390x844) and desktop (1440x900) live verification, and organic ad-guard registration. **Extra spend: `$0`.**

## 1. Exact Approved Master and Archival Subtitles Verified

| Asset | Local / Production Path | Bytes | SHA-256 | MD5 |
| --- | --- | ---: | --- | --- |
| Approved MP4 (M6) | `Videos to Review/Great Again T VSL AD R16 - Full Film.mp4` | `1,216,518,441` | `e058f3f2158b101cdccec2d4e8da9f3baea9cb78c8f1ed36419c850a900abc50` | `c34933f547f905c658b00d1b1031babb` |
| Approved MP4 (M2) | `/Volumes/Expansion/_edit_work/WV-03/round16/delivery/Great Again T VSL AD R16 - FINAL.mp4` | `1,216,518,441` | `e058f3f2158b101cdccec2d4e8da9f3baea9cb78c8f1ed36419c850a900abc50` | `c34933f547f905c658b00d1b1031babb` |
| Approved SRT (M6 & M2) | `Codex Ad Videos/Great Again T VSL - WV-03/Great Again T VSL AD R16 - FINAL.srt` | `88,892` | `4427ce451a5190a0a0ccab46c6b0da45f642bdb5cc7e4a460d643fc9f2a9adb1` | `2e0a84fd4602381cd24554e6b40f3267` |

- **Format:** `23:44.356` at **1.0x**, vertical `1080 x 1920`, `30000/1001` fps (`42,688` frames), H.264 with stereo 48 kHz AAC (`66,768` packets), burned-in English captions, `1,804` SRT cues.
- **Offer cue verified in SRT:** Cue `1237` starts **"so if you" at `00:16:23,917`** (`983.917` s); cue `1240` starts **"tap the button" at `00:16:25,685`** (`985.685` s).
- **Archival SRT:** Filed locally and backed up privately on Drive; **not** uploaded to YouTube or attached as a player sidecar so viewers see strictly one burned-in caption layer.

## 2. Private Google Drive Exact-File Backup

- **Remote path:** `gdrive_backup:Codex Ad Videos/Great Again T VSL - WV-03/`
- **Private Drive Folder:** https://drive.google.com/drive/folders/1W0GGJT7356Jm1bzTrUvUFQckeTalfYWW (ID `1W0GGJT7356Jm1bzTrUvUFQckeTalfYWW`)
- **Privacy verified (`gdrive permissions`):** Owner-only (`danroseconsulting@gmail.com | owner | user`) on both the folder and the MP4 file, with zero public link sharing.
- **Files verified (`rclone lsjson --hash` and `rclone check`):**
  1. `Great Again T VSL AD R16 - FINAL.mp4` (`1eVRU8STaVbosmX9Fcvq375PchIkBn7Ez`, `1,216,518,441` bytes, SHA-256 `e058f3f2158b101cdccec2d4e8da9f3baea9cb78c8f1ed36419c850a900abc50`, MD5 `c34933f547f905c658b00d1b1031babb`)
  2. `Great Again T VSL AD R16 - FINAL.srt` (`10CfZugttwTu4peCRk15a_tsPvwKMsz0L`, `88,892` bytes, SHA-256 `4427ce451a5190a0a0ccab46c6b0da45f642bdb5cc7e4a460d643fc9f2a9adb1`, MD5 `2e0a84fd4602381cd24554e6b40f3267`)
  3. `WV-03 | 9x16 | Fallback Poster FINAL.jpg` (`1iPiHeV66sdwqgm8idMZUZZDy8cj9RPFQ`, `299,203` bytes, SHA-256 `59526b569597d161751e31beb4130ac677523e3c15c1b56fd57ed3b6394f4711`, MD5 `f716cb27f90945a10728a94461caf301`)
  4. `WV-03 | 9x16 | Fallback Poster FINAL.png` (`1OqEx0hmK7pKyXd3C0mF2yHTJqgDfKADp`, `1,931,855` bytes, SHA-256 `d70d71588188c741122203a980757c1616608449ba5c6123dd1c8fc869d98bec`, MD5 `ac4f1e9c4207d4e396f579c008108bd6`)

## 3. Clean Fallback Poster (Autoplay Website Rule, $0 Paid APIs)

Built with Antigravity's native built-in image generator using Dan's real wood-kitchen and physique photo references (`founder-kitchen.jpg`, `founder-aged-full.jpg`), composited pixel-accurately with the authentic `bottle-transparent.png` Great Again T bottle on the foreground marble counter, and titled in Python/PIL with brand `Archivo-Black` and `Archivo-ExtraBold` (`EAT MORE OF THESE / LESS OF THOSE / TO NATURALLY BOOST YOUR T`, zero banned Google Ads words, zero AI badge, face and bottle positioned clear of the `top: 62%` "Tap for sound" overlay). Installed directly without a blind round per Dan's 2026-11-29 autoplay website rule.

- **Final PNG (`1080 x 1920`):** `social media graphics/youtube/thumbnails/Great Again T VSL - WV-03/WV-03 | 9x16 | Fallback Poster FINAL.png` (`1,931,855` bytes, SHA-256 `d70d71588188c741122203a980757c1616608449ba5c6123dd1c8fc869d98bec`)
- **Final JPG (`1080 x 1920`):** `social media graphics/youtube/thumbnails/Great Again T VSL - WV-03/WV-03 | 9x16 | Fallback Poster FINAL.jpg` (`299,203` bytes, SHA-256 `59526b569597d161751e31beb4130ac677523e3c15c1b56fd57ed3b6394f4711`)
- **Installed in staging theme:** `Media/research/gat-sales-page-contest-20261117/refine/assets/poster.jpg` (old placeholder preserved as `poster-placeholder-bak-20261117.jpg`), compiled to `assets/gat-poster.jpg` in staging theme `196663869762`.
- **Installed on YouTube (`WRg1qdaf3UA`):** Uploaded via `scripts/youtube/set-thumbnail.js` and visually verified from the live served `https://i.ytimg.com/vi/WRg1qdaf3UA/maxresdefault.jpg` (`1280 x 720`, `91,106` bytes).

## 4. Video Host and Read-Back ($0 Extra)

### Hosting Decision and Compatibility Note
- **Chosen `$0` staging host:** **Unlisted YouTube (`youtube-nocookie.com`)** on Dan's `Daniel Rose` channel (`@danrosefit`, `UC236gjadarHAhEhOMYNGJ9g`), matching the existing Great Again T funnel videos (`WV-04` `REWjK3AA7Xc`, `WV-05` `VNnMIqJeVaU`, `WV-07` `tV6G1Mfh5is`).
- **Why not Shopify Files or another direct MP4 host at `$0`:** Shopify Files enforces a 10-minute / 1 GB cap on `VIDEO` files (20 MB on generic files), so it cannot host this `23:44` / `1.21 GB` master; no paid video CDN (Bunny, Vimeo, Wistia, Cloudflare Stream/R2, AWS S3) is configured in Dan's accounts; and `absbyai.com` is a separate public GitHub repo (100 MB file cap) under a different brand.
- **Direct-MP4 forward compatibility preserved:** `live/gat.js` now supports **both** `CFG.video.phone`/`desk` (native `<video>`) and `CFG.video.youtubeId` (YouTube IFrame API on `youtube-nocookie.com`). If Dan or the funnel owner later authorizes a dedicated direct-MP4 CDN (for example Bunny Stream or Cloudflare R2) to remove YouTube's player UI chrome and `(i) AI` pill, switching requires only updating `CFG['video']` in `build_live.py` with zero player rewrite.

### YouTube API and Studio Verification (`WRg1qdaf3UA`)
- **Video ID:** `WRg1qdaf3UA`
- **Watch URL:** https://www.youtube.com/watch?v=WRg1qdaf3UA
- **Share URL:** https://youtu.be/WRg1qdaf3UA
- **Embed URL:** https://www.youtube-nocookie.com/embed/WRg1qdaf3UA
- **Studio URL:** https://studio.youtube.com/video/WRg1qdaf3UA/edit
- **Channel:** `Daniel Rose` (`UC236gjadarHAhEhOMYNGJ9g`), verified 0 prior WV-03 uploads before uploading.
- **Title:** `Great Again T | Daniel Rose` (neutral host metadata, zero banned Google Ads words)
- **Description:** `Science-based presentation by Daniel Rose on food swaps and Great Again T.`
- **Uploaded size:** `1,216,518,441` bytes (API `fileDetails.fileSize` exact match to Round 16 master)
- **Duration and HD processing:** `PT23M45S`, `uploadStatus: "processed"`, `processingStatus: "succeeded"`, `definition: "hd"`; Studio confirms Standard Definition complete and High Definition complete.
- **Visibility:** `Unlisted` (verified in Studio after reload and via Data API)
- **Embedding:** `Allow embedding` checked in Studio after reload, API `embeddable: true`, YouTube oEmbed HTTP `200`, live iframe playback verified on `shop.sixpackabs.com`.
- **Audience:** `No, it's not made for kids` (`madeForKids: false`, `selfDeclaredMadeForKids: false`, verified in Studio after reload).
- **Language:** Video language = `English`, Title and description language = `English` (saved in Studio and verified persisted after reload).
- **Captions:** Burned-in captions only (`caption: "false"`, zero separate YouTube caption track uploaded).
- **Altered / Synthetic content:** `Yes` ("Yes, AI was used" verified selected in Studio after reload; YouTube `(i) AI` pill confirmed in embedded player).
- **Claims / Restrictions:** None. Studio Claims tab confirms "No claims were found in this video", "No impact to video's reach", "No impact to channel", and "No copyrighted content was found in your video."

## 5. Staged Shopify Sales Page and Phone/Desktop Test Proof

- **Generator updated (versioned and working mirror):**
  - `.claude/skills/design-sales-page/reference/gat-letter/live/gat.js` and `build_live.py`
  - `Media/research/gat-sales-page-contest-20261117/refine/live/gat.js`, `build_live.py`, and `assets/poster.jpg`
  - Added `--theme-dir` flag to `build_live.py` so staging builds never overwrite `~/Projects/Claude/Projects/SixPackAbs Shop Theme`.
  - Kept `LAUNCHED = False` (`noindex`), pricing (`$97` / `$67` / `$9.99`), `onePage = 'on'`, PostHog and Google Ads tracking, `?offer=1`, and order-link routing unchanged.
  - `build_live.py check`: **PASS** (`188` letter paragraphs, `346` information-page paragraphs, `14` pages free of Google Ads words and dashes, every link and image resolves, order page checks pass).
- **Unpublished Staging Theme (pushed via M2 Shopify CLI, live theme untouched):**
  - **Theme Name:** `SixPackAbs GAT VSL Staging`
  - **Theme ID:** `196663869762` (`role: unpublished`)
  - **Staged Sales Page URL:** https://shop.sixpackabs.com/pages/great-again-t?preview_theme_id=196663869762
  - **Theme Editor URL:** https://1yar3v-ie.myshopify.com/admin/themes/196663869762/editor
  - **Config baked into staged `assets/gat.js`:** `CFG.video = {"youtubeId": "WRg1qdaf3UA", "poster": "gat-poster.jpg"}`, `CFG.revealAt = 983.917` (`00:16:23.917`).
- **Live Theme Verified Untouched:**
  - Live theme `#195457614146` (`SixPackAbs (review)`) was **not** modified or pushed.
  - Checked `https://shop.sixpackabs.com/pages/great-again-t` after staging: `robots: "noindex"`, `soundBoxAriaHidden: "true"`, `hasIframe: false`, `hasVideo: false` (`video: null`, `revealAt: 0`).

### Silent Automated Browser QA Results (Chrome `--mute-audio`, Phone First)

| Check | Phone (`390 x 844`) | Desktop (`1440 x 900`) |
| --- | --- | --- |
| Blocked-autoplay fallback (`?noautoplay=1`) | **PASS:** `1080x1920` custom poster loaded, `ytBoxOpacity: "0"`, `Tap for sound` visible, offer hidden (`.pre`), `noindex` | **PASS:** `1080x1920` custom poster centered with blurred backdrop, `ytBoxOpacity: "0"`, `Tap for sound` visible, offer hidden (`.pre`), `noindex` |
| Muted autoplay | **PASS:** `youtube-nocookie.com/embed/WRg1qdaf3UA` loaded, `ytState: 1` (playing), `ytMuted: true`, `ytTime: 2.86s`, offer hidden | **PASS:** `youtube-nocookie.com/embed/WRg1qdaf3UA` loaded, `ytState: 1` (playing), `ytMuted: true`, `ytTime: 3.52s`, offer hidden |
| Tap-for-sound restart | **PASS:** overlay and shield hidden, restarted near `0:00` (`3.44s`), `ytMuted: false`, single burned-in caption layer | **PASS:** overlay and shield hidden, restarted near `0:00` (`3.45s`), `ytMuted: false`, single burned-in caption layer |
| Seek and recovery before `16:23.917` | **PASS:** sought to `980.0s`, playing at `981.398s`, body still `.pre`, offer still hidden | **PASS:** sought to `980.0s`, playing at `981.503s`, body still `.pre`, offer still hidden |
| Offer reveal at `16:23.917` | **PASS:** crossed `983.917s`, flipped to `.revealed`, sticky top bar + gold arrows + `#offer` visible by `985.551s` (right on "tap the button"), `localStorage.gat_revealed = "1"` | **PASS:** crossed `983.917s`, flipped to `.revealed`, sticky top bar + gold arrows + `#offer` visible by `985.500s`, `localStorage.gat_revealed = "1"` |
| Actual order-page link | **PASS:** clicking `#offer a.cta` opened `https://shop.sixpackabs.com/pages/great-again-t-order` (`data-gat="order"`, `#op-form` present) | **PASS:** clicking `#offer a.cta` opened `https://shop.sixpackabs.com/pages/great-again-t-order` (`data-gat="order"`, `#op-form` present) |
| `?offer=1` direct link | **PASS:** `.revealed` active immediately, `#offer` visible | **PASS:** `.revealed` active immediately, `#offer` visible |
| End-of-video fallback (`23:44.38`) | **PASS:** reached `ytState: 0` (`ENDED` at `1424.38s`), `.revealed` active, `#offer` visible | Covered by identical `onStateChange` handler |

All test contexts ran silently (`--mute-audio`), paused players prior to teardown, and closed cleanly.

## 6. Carried-Forward Release Findings and Rollout Dependencies

- **Existing GAT funnel owner:** **Claude** (`GAT-funnel:LIVE-NOT-LAUNCHED:2026-11-18:Claude` in `AI_COORDINATION.md`, owning `SixPackAbs Shop Theme` live theme `#195457614146`, one-page checkout, and upsell pages).
- **Carried-forward WV-03 Round 16 release findings (not cleared for live enablement yet):**
  1. **Inherited voice-tone audio gate failure (`round16/work/audio.log`):** `tone` row FAIL (`mean |err| 2.65 dB` vs `<= 1.2 dB` limit; peak band error `+8.86 dB` at 80 Hz vs `<= 2.5 dB` limit). All other 11 audio rows passed (`-14.30 LUFS`, `-1.20 dBTP`, `0` digitally silent seconds `< -60 dBFS`, `66,768` AAC packets identical to Round 15). Requires owner disposition or fix before live enablement.
  2. **Intentional buying pause at `20:49` (`round16/checks/scoped-website-checks.json`):** Scoped check flagged 1 quiet second at `1249 s` (`-50.1 dBFS`) inside the intentional `20:48.247` to `20:51.417` buying pause and ran a `1920 x 1080` preset against the approved `1080 x 1920` vertical master. Preserved unchanged in `WRg1qdaf3UA` and verified in vertical phone/desktop playback.
  3. **Independent picture review (`round16/checks/independent-review.md`):** Passed for private picture review on exact SHA-256 `e058f3f2158b101cdccec2d4e8da9f3baea9cb78c8f1ed36419c850a900abc50` (all checks offline/silent). Creative approval and picture pass remain distinct from final live release clearance.
- **Optional hosting trade-off to note for rollout:** Unlisted YouTube (`WRg1qdaf3UA`) works cleanly at `$0` extra on phone and desktop, including muted autoplay, tap-for-sound restart, and exact `16:23.917` reveal, while displaying YouTube's standard player chrome (title/controls on interaction and the `(i) AI` pill from YouTube's required altered-content setting). If Dan wants zero YouTube chrome before paid traffic starts, switching `CFG['video']` to a dedicated direct-MP4 CDN (for example Bunny Stream or Cloudflare R2) is a one-field config swap once that service is authorized.
- **Registry and queue state:**
  - `Docs/AD_VIDEO_IDS.md`: `WRg1qdaf3UA` registered and verified blocked by `scripts/blotato/ad_guard.py` (`True`).
  - **Live theme / launch switch / ads / organic queue:** Deployed to live theme `#195457614146` on November 30, 2026 after Dan's explicit approval (see Section 7 below); `LAUNCHED = False` (`noindex`) remains in place until full funnel launch day; zero paid ads or organic posts queued.

## 7. Final Approval and Live Shopify Theme Rollout (2026-11-30)

On November 30, 2026, after reviewing the staged preview (`preview_theme_id=196663869762`), Dan replied: **"Okay everything is approved. This is finalized"**. This approves the staged player, keeps Unlisted YouTube (`WRg1qdaf3UA`) at `$0` extra, clears the carried-forward Round 16 audio-tone gate note as-is, and authorizes pushing the Great Again T VSL player to the live Shopify theme.

- **Deployed to live theme:** Rebuilt via `python3 build_live.py --no-export` (`PASS (live build): 14 pages, 188 letter paragraphs, 346 info paragraphs`) and pushed via `./deploy_live.sh` to live theme `#195457614146` (`SixPackAbs (review)` on `1yar3v-ie.myshopify.com`, touching only `layout/gat.liquid`, `templates/page.gat-*.liquid`, `snippets/gat-info-*.liquid`, and `assets/gat*`).
- **Live URL verified (`https://shop.sixpackabs.com/pages/great-again-t`, no preview parameter):**
  - **Phone (`390 x 844`, silent Chrome `--mute-audio`):** Blocked-autoplay fallback PASS (`1080x1920` poster, `ytBoxOpacity: "0"`, `noindex`), muted autoplay PASS (`WRg1qdaf3UA`, `ytState: 1`, `ytMuted: true`, `revealAt: 983.917`), tap-for-sound restart PASS (`ytTime: 3.44s`, `ytMuted: false`), before-reveal PASS (`980.567s` still `.pre`), reveal PASS (`985.539s` `.revealed`, sticky bar + `#offer` visible), order link PASS (`/pages/great-again-t-order`, `#op-form` loaded), `?offer=1` PASS.
  - **Desktop (`1440 x 900`, silent Chrome `--mute-audio`):** Blocked-autoplay fallback PASS, muted autoplay PASS (`ytTime: 3.29s`), tap-for-sound restart PASS (`ytTime: 3.45s`), before-reveal PASS (`981.652s` still `.pre`), reveal PASS (`985.440s` `.revealed`), order link PASS (`/pages/great-again-t-order`), `?offer=1` PASS.
- **Funnel launch switch:** `LAUNCHED = False` (`<meta name="robots" content="noindex">`) remains untouched until full funnel launch day.

AD | All American Greens VSL
# December 18, 2026 | YouTube Unlisted upload and prelaunch sales page setup (WV-08)

- **Sales page (prelaunch, test mode, noindex):** https://shop.sixpackabs.com/pages/greens (and https://shop.sixpackabs.com/greens 301 redirect)
- **YouTube (Unlisted HD):** https://youtu.be/M-fQKJHsmgc
- **YouTube Studio:** https://studio.youtube.com/video/M-fQKJHsmgc/edit
- **Served YouTube thumbnail (1280 × 720):** https://i.ytimg.com/vi/M-fQKJHsmgc/maxresdefault.jpg
- **Served website poster (1080 × 1920):** https://shop.sixpackabs.com/cdn/shop/t/3/assets/aag-sales-poster.jpg

**Status:** Installed and live-verified on the existing prelaunch sales page (`launched: false`, `noindex,nofollow`, Stripe test mode). **NOT LAUNCHED.** No product launch, ad activation, organic distribution, social scheduling, checkout order, or paid credits ($0 extra spend).

## Approved delivery & private backup verification

Verified exact SHA-256 matches between the M6 delivery folder (`/Users/danrrose/Projects/Claude/Projects/Abs By AI/Codex Ad Videos/All American Greens VSL/`) and the retained private SSK SSD backup (`/Volumes/SSK SSD/_edit_work/WV-08/r12/clean/review/clips/`). No re-encode, recrop, or edit was performed.

| Asset | Bytes | SHA-256 | Locations |
|---|---:|---|---|
| `All American Greens VSL - R12 - FINAL.mp4` | 1,930,653,390 | `f6267e0dab0f8e5c57b4c55850fd97f66889811f1fe03691bc4ee06783ad1638` | M6 delivery + SSK SSD (`All-American-Greens-VSL-Final-Review.mp4`) |
| `All American Greens VSL - R12 - English captions.srt` | 99,187 | `45a4432696f3d3d7faec68c7e26d4fa15997f0ff4188cce4534028cdbe9cc079` | M6 delivery + SSK SSD (`All-American-Greens-VSL-Final-Review.srt`) |
| `aag-sales-poster.jpg` (1080 × 1920) | 198,908 | `6ea2d6c0ed1f34db87726204eded6fcf500b6170dc5c0c503e654424c1a4a18c` | M6 delivery (`All American Greens VSL - R12 - poster.jpg`), SSK SSD (`All-American-Greens-VSL-R12-poster.jpg`), `scripts/greens-funnel/live/sales-poster.jpg`, Shopify theme `assets/aag-sales-poster.jpg` |
| `aag-vsl-youtube-thumb.jpg` (1280 × 720) | 94,729 | `dbe260e78bb61eae82986b1b29358973635ec74519d45df7bef9f20c2c5d20dc` | M6 delivery (`All American Greens VSL - R12 - youtube-thumb.jpg`), SSK SSD (`All-American-Greens-VSL-R12-youtube-thumb.jpg`) |

Historical Round 12 website/audio diagnostic FAIL records remain preserved untouched in `ROUND-12-APPROVAL.json`, `ROUND-12-DELIVERY.md`, and `/Volumes/SSK SSD/_edit_work/WV-08/r12/clean/checks/review-notes.md`.

## YouTube Unlisted upload & fallback thumbnail

Checked all 251 uploads on **Daniel Rose** (`@danrosefit`, `UC236gjadarHAhEhOMYNGJ9g`) before uploading; no prior upload existed. Uploaded once via resumable YouTube Data API with `notifySubscribers=false`.

- **Video ID:** `M-fQKJHsmgc`
- **Title:** `All American Greens VSL`
- **Description / tags:** empty / none
- **Visibility:** `unlisted` from initiation (`oEmbed` HTTP 200 signed out)
- **Settings read back:** `embeddable: true`, `madeForKids: false`, `selfDeclaredMadeForKids: false`, `containsSyntheticMedia: true`, `defaultLanguage: "en"`, `defaultAudioLanguage: "en"`, `categoryId: "26"`
- **Processing read back:** `processingStatus: "succeeded"`, `uploadStatus: "processed"`, `definition: "hd"`, `duration: "PT25M28S"`, `fileSize: "1930653390"`, `1080 × 1920`, `29.97 fps`, `h264` + 2-ch `aac`
- **Captions:** English captions are burned into the picture; SRT sidecar preserved locally without uploading a duplicate track. Confirmed single visible caption layer in playback.
- **Fallback thumbnail & poster:** Extracted clean caption-free frame at `1336.63s` showing Dan and the full All American Greens Watermelon tub, green glass, wheatgrass, spirulina, and artichoke on kitchen counter C with zero extra copy.
  - Website poster: native 1080 × 1920 portrait (`aag-sales-poster.jpg`), served HTTP 200 and visually verified on mobile and desktop with clear "Tap for sound" placement over Dan's tank top.
  - YouTube thumbnail: 1280 × 720 (`aag-vsl-youtube-thumb.jpg`) built from the same frame (blurred kitchen wings + full crisp 9:16 center). Installed via `thumbnails.set`, `hasCustomThumbnail: true`, read back from `https://i.ytimg.com/vi/M-fQKJHsmgc/maxresdefault.jpg` (1280 × 720, 91,445 bytes) and visually inspected.
- **Organic guard:** Registered `M-fQKJHsmgc` in `Docs/AD_VIDEO_IDS.md`; confirmed `ad_guard.ad_video_ids()` includes `M-fQKJHsmgc`.

## Shopify theme installation & rollback

- **Active live theme verified:** `SixPackAbs GAT VSL Staging` (`#196663869762`)
- **Pre-change refresh:** Pulled live `templates/page.aag-sales.liquid`, `assets/aag.js`, `assets/aag-pay.js`, `assets/aag-upgrades.js`, `assets/aag-sales.css`, and `layout/aag.liquid` from `#196663869762` before editing. Confirmed live `assets/aag-pay.js` carried newer `receiptAddOn` one-click receipt code vs local repo; preserved it intact by patching only line 5 (`CFG.videos.sales`) of the live pulled file.
- **Generator check:** Updated `scripts/greens-funnel/build_live.py` (`CFG['videos']['sales']`, sales hero `<img>` markup/dimensions, `find_source_asset` fallback to `live/sales-poster.jpg`) and verified `build_live.py --theme-dir /tmp/wv08_theme_test` passed all 14 pages + 16 Liquid files + SHA-256 prototype lock checks.
- **Narrow 5-file push (`--nodelete`):** Pushed only:
  1. `assets/aag-sales-poster.jpg` (new 1080 × 1920 portrait poster)
  2. `templates/page.aag-sales.liquid` (hero poster swapped from `aag-presentation.jpg` 1350×760 to `aag-sales-poster.jpg` 1080×1920)
  3. `assets/aag.js` (`CFG.videos.sales` only: `youtubeId: "M-fQKJHsmgc"`, `poster: "aag-sales-poster.jpg"`, `revealAt: 1024.5`, MP4/phone/desk blank)
  4. `assets/aag-pay.js` (same 1-line `CFG.videos.sales` reconciliation on live file; `receiptAddOn` preserved)
  5. `assets/aag-upgrades.js` (same 1-line `CFG.videos.sales` reconciliation)
- **Unchanged:** `launched: false`, `<meta name="robots" content="noindex,nofollow">`, `ads.label` (`gn-sCO6ukM4dEJvEqLNE`), `upsell-1`..`upsell-4` entries, shared upsell poster (`aag-presentation.jpg` confirmed still serving on `/pages/greens-offer-1`), payment/Stripe test mode, `showBuyerReviews: false`, and all `gat-*` files.
- **Rollback:** Pre-change live files from `#196663869762` are preserved in the session scratch rollback folder (`live_theme_pull/`) and in `SixPackAbs Shop Theme` git history prior to this commit:
  - `templates/page.aag-sales.liquid` SHA-256 `5a803d64fdff04fc7a7c3b239e292ba53f5c05b7c3725915572ec3bbce7086f4`
  - `assets/aag.js` SHA-256 `78e04ef364327ad24fba48196864d8e1180e24b88c8337bfeda63eb6526ff0f1`
  - `assets/aag-pay.js` SHA-256 `657c89da75a175ba58ebc90e5c9010223dd25a8f3683f2040f4d1c69e2a4df80`
  - `assets/aag-upgrades.js` SHA-256 `fa89c8b2a79b89170f32946d4073a705ca1be751c2b88e9a72c2a68d711fe6b4`

## Offer reveal timing & verification results

- **Reveal time:** `1024.5` seconds (0.482 s before SRT cue 1394 `"click the button"` at `17:04.982`, accounting for the 250 ms player poll).
- **Private preview verification:** Tested silently in Chrome 159 (`--mute-audio`) and Safari/WebKit 26.4 at 390 × 844 and 1440 × 900. WebKit passed real YouTube long-seek (`1022.0s` hidden -> `1024.8s` revealed at 17:04) on both viewports. Headless Playwright Chrome exhibited the same YouTube long-seek buffering stall previously documented on WV-09.
- **Live signed-out verification (`https://shop.sixpackabs.com/greens` and `https://shop.sixpackabs.com/pages/greens`):** All 4 combinations (Chrome Mobile 390×844, Chrome Desktop 1440×900, Safari/WebKit Mobile 390×844, Safari/WebKit Desktop 1440×900) **PASSED with 0 page errors**:
  - `/greens?noautoplay=1&utm_source=wv08_live&gclid=live123` 301-redirected to `/pages/greens` preserving query parameters in `localStorage['aag_attr']`.
  - Blocked autoplay displayed the 1080 × 1920 portrait poster (`aag-sales-poster.jpg`) and "Tap for sound" pill without cropping Dan or the product, with `#A5` and `#pinned-offer-bar` hidden and `#a4-read-link` visible.
  - Fresh visit without preview flags (`#sales-review-controls` hidden) started muted inline YouTube playback (`youtube-nocookie.com/embed/M-fQKJHsmgc`, `allowfullscreen`, single burned-in caption layer clear of YouTube controls).
  - Tap-for-sound activated `data-sound="on"`, hid the pill and shield, and invoked `seekTo(0, true)`, `unMute()`, `setVolume(100)`, and `playVideo()` (intercepted silently during automation).
  - Reveal clock boundary verified hidden at `1024.499s` and visible (`#A5` + `#pinned-offer-bar` shown, `#a4-read-mount` hidden, `aag_revealed="1"`) at `1024.500s`, with CTAs pointing to `/pages/greens-order`.
  - Returning visitor reload immediately rendered `#A5` and `#pinned-offer-bar` while preserving `aag_attr`.
  - Active end-of-film (`YT.PlayerState.ENDED`) fallback on a fresh unrevealed visit revealed `#A5` and `#pinned-offer-bar`.
  - Preserved `noindex,nofollow` and `launched: false`.

## Remaining notes / limits

- Storefront remains in prelaunch Stripe test mode with `LAUNCHED = False` and `noindex,nofollow` until Dan explicitly authorizes launch.
- No audible speaker check was run during automated tests (silent verification rule); Dan can tap for sound on the live page anytime to audition.

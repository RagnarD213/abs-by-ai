AD | All American Greens Upsell 2: Eternal Burn AM/PM
# December 18, 2026 | Unlisted upload and live Upsell 2 website setup

[Live Upsell 2 page](https://shop.sixpackabs.com/pages/greens-offer-2) · [YouTube watch](https://youtu.be/QIn7LiWXKrM) · [YouTube Studio](https://studio.youtube.com/video/QIn7LiWXKrM/edit)

Dan approved Round 6 and assigned Gemini to upload the approved video to YouTube as Unlisted, create the clean backup thumbnail, install it on the second upsell page, and verify mobile and desktop while keeping storefront launch settings unchanged. No ad campaign, organic distribution, public release, scheduling, new copy, or live transaction. Extra spend: $0.

## Approved media and private backups

Verified M6 files in `Codex Ad Videos/All American Greens Upsell 2 - Eternal Burn AM PM/` against `ROUND-6-APPROVAL.json` and `ROUND-6-DELIVERY.md` before upload. Exact bytes uploaded with no re-encode, trim, or alternate export.

| Asset | Dimensions | Bytes | SHA-256 |
|---|---:|---:|---|
| `AAG Upsell 2 AD R6 - FINAL.mp4` | 1080 × 1920 | 1,100,881,027 | `70a8cc930f875e02628f44496e78d4b6dcf6c679c17c78c79e029b9be133afe3` |
| `AAG Upsell 2 AD R6 - English captions.srt` | SRT | 43,889 | `715e4d1c7e0db3a77ca94f03503507d5b040a7a07a975c8b1f5c70abe20dcb00` |
| `aag-eternal-burn.jpg` (website portrait fallback) | 1080 × 1920 | 222,415 | `629b8dbf3632138c9e9cc276a8db29fb5cc43ac630378cc8ff85e6a494f47074` |
| `wv10-youtube-thumb-1280x720.jpg` (YouTube 16:9 crop) | 1280 × 720 | 96,363 | `068d9854d49f12d60999a8ab5e33412b82f4c790a1a7a9ca95ecc97538e28b45` |
| Served Shopify CDN `aag-eternal-burn.jpg` | 1080 × 1920 | verified | `e2ab8f542afd987d943cb232a7793850c3da3e4d82326559a5625c01b97087a9` |
| Served YouTube `maxresdefault.jpg` | 1280 × 720 | 92,961 | visually verified (`yt-readback.jpg`) |

- **Backup art source:** direct sharp frame from `AAG Upsell 2 AD R6 - FINAL.mp4` at `348.22s` showing Dan looking straight at camera with Eternal Burn AM, Eternal Burn PM, All American Greens tub, and glass of greens on the white marble counter, with zero captions or added headline.
- **Private backups:** M6 `/Users/danrrose/.absbyai-editroute/wv10-setup/art/` and M2 `/Volumes/Extreme/_edit_work/WV-10/r6/setup-art-20261218/` (hashes matched on both Macs).

## YouTube hosting and verification

Checked all 252 existing videos on channel Daniel Rose (`@danrosefit`, `UC236gjadarHAhEhOMYNGJ9g`) before uploading; no duplicate existed. Uploaded once as **Unlisted** from initiation with `notifySubscribers=false`.

- **Video ID:** `QIn7LiWXKrM`
- **Watch URL:** `https://youtu.be/QIn7LiWXKrM`
- **Embed URL:** `https://www.youtube-nocookie.com/embed/QIn7LiWXKrM`
- **Studio URL:** `https://studio.youtube.com/video/QIn7LiWXKrM/edit`
- **Verified API readback:** title `All American Greens Upsell 2: Eternal Burn AM/PM`, `privacyStatus: unlisted`, `embeddable: true`, `selfDeclaredMadeForKids: false`, `defaultLanguage: en`, `defaultAudioLanguage: en`, description empty, tags empty, `processingStatus: succeeded`, `definition: hd`, `duration: PT11M44S`, `fileSize: 1100881027`, video `1080 × 1920` H.264 at `29.97 fps`, audio stereo AAC.
- **YouTube AI use setting (updated 2026-12-18 per Dan):** Initially uploaded with `containsSyntheticMedia: true`, which displayed YouTube's `(i) AI` player badge. At Dan's direction, switched **AI use** to **No** in YouTube Studio on all 9 VSL and upsell videos (`QIn7LiWXKrM`, `M-fQKJHsmgc`, `5zL-DM-cGCg`, `WRg1qdaf3UA`, `Kmj6kSkwlJ0`, `REWjK3AA7Xc`, `VNnMIqJeVaU`, `vMtfgFDqyQU`, `tV6G1Mfh5is`) and verified the badge is gone on the live Upsell 2 and VSL players.
- **Signed-out accessibility:** `oEmbed` returned `HTTP 200` with exact title; signed-out Chrome playback verified on both private preview and live Shopify page.
- **Captions:** English SRT retained privately for accessibility; no second visible caption track uploaded over the burned-in captions.
- **Thumbnail:** `wv10-youtube-thumb-1280x720.jpg` installed via `set-thumbnail.js` and read back visually from `https://i.ytimg.com/vi/QIn7LiWXKrM/maxresdefault.jpg` (`1280 × 720`).

## Website changes, coordination and rollback

- **Shopify theme:** `#196663869762` (`SixPackAbs GAT VSL Staging` live theme on `1yar3v-ie.myshopify.com`).
- **Concurrency preservation:** Pulled live `assets/aag.js`, `assets/aag-upgrades.js`, and `templates/page.aag-upsell-2.liquid` directly from theme `#196663869762` immediately before editing, preserving the concurrent main Greens VSL setup (`sales.youtubeId: "M-fQKJHsmgc"`, `aag-sales-poster.jpg`, `revealAt: 1024.5`), `launched: false`, `noindex`, all other offers, payment recovery, and tracking.
- **Exact 4-file surgical push (`--allow-live --nodelete --only`):**
  1. `assets/aag-eternal-burn.jpg` (new `1080 × 1920` portrait fallback)
  2. `assets/aag.js` (`upsell-2` only: `youtubeId: "QIn7LiWXKrM"`, `mp4: ""`, `phone: ""`, `desk: ""`, `poster: "aag-eternal-burn.jpg"`, `revealAt: 594.56`)
  3. `assets/aag-upgrades.js` (identical `upsell-2` entry only)
  4. `templates/page.aag-upsell-2.liquid` (line 34 `.player-poster` updated to `{{ 'aag-eternal-burn.jpg' | asset_url }}` with `width="1080" height="1920"`)
- **Rollback backups:** `/Users/danrrose/.absbyai-editroute/wv10-setup/rollback/` (`aag.js`, `aag-upgrades.js`, `page.aag-upsell-2.liquid`). To restore just this change, copy those three files into a clean theme folder and run `shopify theme push --store 1yar3v-ie.myshopify.com --theme 196663869762 --allow-live --nodelete --only "assets/aag.js" --only "assets/aag-upgrades.js" --only "templates/page.aag-upsell-2.liquid"`.

## Reveal cue and silent verification

All browser verification ran silently (`--mute-audio`, zero Mac volume changes) in fresh signed-out Chrome profiles at phone (`390 × 844`) and desktop (`1440 × 900`).

- **Reveal timing (`594.560s` / `9:54.560`):** Verified via simulated clock test on `http://127.0.0.1:23962/greens-offer-2.html?preview=1`. Muted playback at `650s` and muted `ENDED` never revealed the upper card (muted ended looped to `0`); tap restarted from `0` with sound active; hidden at `594.559s`; revealed at `594.560s`; visible at `597.040s`, before `609.180s` ("click the button"), and at `682.982s` (11:22.982 closing prompt); active `ENDED` fallback revealed the card independently.
- **Private preview (`http://127.0.0.1:23962/greens-offer-2.html?preview=1` and `&noautoplay=1`):** Passed on phone (`390 × 844`, stage `342 × 608`, `overflowX: false`) and desktop (`1440 × 900`, stage `349 × 620`, `overflowX: false`). Portrait `1080 × 1920` poster loaded cleanly, blocked-autoplay kept poster + "Tap for sound" visible, autoplay started muted (`is-playing`), tap activated sound mode and hid overlay/shield, written offer and skip links available immediately, 1/3/6 pair packages ($97 / $147 / $247, 6 pairs default) synchronized across all 3 cards (top + letter-1 + letter-2), and decline button routed cleanly to the local `greens-offer-3.html` fixture with no transaction or order token. Zero page errors.
- **Live page (`https://shop.sixpackabs.com/pages/greens-offer-2` and `?noautoplay=1`):** Passed signed out on phone (`390 × 844`, stage `342 × 608`, `overflowX: false`) and desktop (`1440 × 900`, stage `349 × 620`, `overflowX: false`). Confirmed served `aag-eternal-burn.jpg` (`1080 × 1920`), `youtubeId: "QIn7LiWXKrM"`, `revealAt: 594.56`, `launched: false`, `noindex`, muted autoplay (`is-playing`), blocked-autoplay fallback, tap-to-sound transition, package sync (1/3/6 pairs at $97/$147/$247, default 6 pairs), and zero page errors. Visually verified live phone and desktop screenshots.

## Status distinction

- **Private preview:** Passed.
- **Live second upsell page (`https://shop.sixpackabs.com/pages/greens-offer-2`):** Installed and verified on phone and desktop.
- **Storefront launch state:** Unchanged (`launched: false`, `noindex`, Stripe test mode).

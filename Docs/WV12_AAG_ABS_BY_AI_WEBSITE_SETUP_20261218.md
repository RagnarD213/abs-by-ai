AD | All American Greens Upsell 4: Abs By AI
# December 18, 2026 | Unlisted upload and live Upsell 4 website setup

[Live Upsell 4 page](https://shop.sixpackabs.com/pages/greens-offer-4) · [YouTube watch](https://youtu.be/65_YpOk2t2w) · [YouTube Studio](https://studio.youtube.com/video/65_YpOk2t2w/edit)

Dan approved Round 5 and assigned Gemini to upload the approved video to YouTube as Unlisted, create the clean backup thumbnail, install it on the fourth upsell page, and verify phone and desktop while keeping storefront launch settings unchanged. No ad campaign, organic distribution, public release, scheduling, new copy, or live transaction. Extra spend: $0.

## Approved media and private backups

Verified M6 files in `Codex Ad Videos/All American Greens Upsell 4 - Abs By AI/` and M2 originals in `/Volumes/Extreme/_edit_work/WV-12/r5/` against `ROUND-5-APPROVAL.json` and `ROUND-5-DELIVERY.md` before upload. Exact bytes uploaded with no re-encode, trim, or alternate export.

| Asset | Dimensions | Bytes | SHA-256 |
|---|---:|---:|---|
| `AAG Upsell 4 AD R5 - FINAL.mp4` (M6 & M2 `film.mp4`) | 1080 × 1920 | 670,879,049 | `7e553648505dfd162f2a9317192bf89ddf1f856c5403831e46c313cb5228eaf8` |
| `AAG Upsell 4 AD R5 - English captions.srt` (M6 & M2) | SRT | 24,759 | `1100914617f54bd0d2a7bca9f424fc88395c84b85cedd4e0fc51897925563aa8` |
| `aag-abs-by-ai-poster.jpg` (website portrait fallback) | 1080 × 1920 | 202,217 | `f152297886b2e7914365ade24ee329be0d8276b1a3cc8feb1433ddd6c6b52402` |
| `wv12-youtube-thumb-1280x720.jpg` (YouTube 16:9 crop) | 1280 × 720 | 89,509 | `19e34dab807ba06c81a2080480bcb9af4a41514cfa2db1f99b7c319ccdf41a74` |
| Served Shopify CDN `aag-abs-by-ai-poster.jpg` | 1080 × 1920 | verified | `49181955d15152c489a3069ffff1c2cd757936ec12faec738903109e97fb1cc9` |
| Served YouTube `maxresdefault.jpg` | 1280 × 720 | 86,439 | visually verified (`yt-maxres-readback.jpg`) |

- **Backup art source:** direct sharp caption-free frame from `AAG Upsell 4 AD R5 - FINAL.mp4` at `33.48s` showing Dan looking straight at camera with the Abs By AI phone on its stand, the All American Greens tub, and the glass of green drink on the white marble counter, with zero captions or added headline.
- **Private backups:** M6 `/Users/danrrose/.absbyai-editroute/wv12-setup/art/` and M2 `/Volumes/Extreme/_edit_work/WV-12/r5/setup-art-20261218/` (hashes matched on both Macs).

## YouTube hosting and verification

Checked all 254 existing uploads on channel Daniel Rose (`@danrosefit`, `UC236gjadarHAhEhOMYNGJ9g`) before uploading; no duplicate existed. Uploaded once as **Unlisted** from initiation with `notifySubscribers=false`.

- **Video ID:** `65_YpOk2t2w`
- **Watch URL:** `https://youtu.be/65_YpOk2t2w`
- **Embed URL:** `https://www.youtube-nocookie.com/embed/65_YpOk2t2w`
- **Studio URL:** `https://studio.youtube.com/video/65_YpOk2t2w/edit`
- **Verified API readback:** title `All American Greens Upsell 4: Abs By AI`, `privacyStatus: unlisted`, `embeddable: true`, `selfDeclaredMadeForKids: false`, `containsSyntheticMedia: false`, `defaultLanguage: en`, `defaultAudioLanguage: en`, description empty, tags empty, `processingStatus: succeeded`, `definition: hd`, `duration: PT6M35S`, `fileSize: 670879049`, `1080 × 1920` H.264 at `29.97 fps` (`11,829` frames).
- **YouTube AI use setting:** Kept `containsSyntheticMedia: false` (YouTube Studio **AI use: No**) per Dan's 2026-12-18 standing rule (`no-youtube-ai-label-vsl-upsells`) so YouTube's `(i) AI` badge never overlays the embedded sales player; visually verified absent on both phone and desktop live players.
- **Signed-out accessibility:** `oEmbed` returned `HTTP 200` with exact title; signed-out Chrome playback verified on both private preview and live Shopify page.
- **Captions:** English SRT retained privately for accessibility; no second visible caption track uploaded over the burned-in captions.
- **Thumbnail:** `wv12-youtube-thumb-1280x720.jpg` installed via `scripts/youtube/set-thumbnail.js` and read back visually from `https://i.ytimg.com/vi/65_YpOk2t2w/maxresdefault.jpg` (`1280 × 720`, `86,439` bytes).

## Website changes, coordination and rollback

- **Shopify theme:** `#196663869762` (`SixPackAbs GAT VSL Staging` live theme on `1yar3v-ie.myshopify.com`).
- **Concurrency preservation:** Re-pulled live `assets/aag.js`, `assets/aag-upgrades.js`, and `templates/page.aag-upsell-4.liquid` from theme `#196663869762` immediately before pushing, preserving `sales` (`M-fQKJHsmgc`), `upsell-2` (`QIn7LiWXKrM`), `launched: false`, `noindex,nofollow`, Stripe test mode (`pk_test_...`), pricing (`$67` one-time lifetime access, `replacesMonthly: false`), payment recovery, and tracking.
- **Exact 4-file surgical push (`--allow-live --nodelete --only`):**
  1. `assets/aag-abs-by-ai-poster.jpg` (new `1080 × 1920` portrait fallback)
  2. `assets/aag.js` (`upsell-4` only: `youtubeId: "65_YpOk2t2w"`, `mp4: ""`, `phone: ""`, `desk: ""`, `poster: "aag-abs-by-ai-poster.jpg"`, `revealAt: 309.65`)
  3. `assets/aag-upgrades.js` (identical `upsell-4` entry only)
  4. `templates/page.aag-upsell-4.liquid` (line 34 `.player-poster` updated to `{{ 'aag-abs-by-ai-poster.jpg' | asset_url }}` with `width="1080" height="1920"`)
- **Rollback backups:** `/Users/danrrose/.absbyai-editroute/wv12-setup/rollback/` (`aag.js`, `aag-upgrades.js`, `page.aag-upsell-4.liquid`). To restore just this change, copy those three files into a clean theme folder on M2 and run `shopify theme push --store 1yar3v-ie.myshopify.com --theme 196663869762 --allow-live --nodelete --only "assets/aag.js" --only "assets/aag-upgrades.js" --only "templates/page.aag-upsell-4.liquid"`.

## Reveal cue and silent verification

All browser verification ran silently (`--mute-audio`, zero Mac volume changes) in fresh signed-out Chrome profiles at phone (`390 × 844`) and desktop (`1440 × 900`).

- **Reveal timing (`309.650s` / `5:09.650`):** Verified via simulated clock test on `http://127.0.0.1:23964/greens-offer-4.html?preview=1` (11/11 checks passed). Muted playback at `350s` and muted `ENDED` never revealed the upper card (muted ended looped to `0`); tap restarted from `0` with sound active; hidden at `309.649s`; revealed at `309.650s` (5:09.650); visible at `312.510s` (5:12.510, "$67"), `356.300s` (5:56.300), `377.473s` (6:17.473), and `394.000s` (moving ending); active `ENDED` fallback revealed the upper card independently.
- **Private preview (`http://127.0.0.1:23964/greens-offer-4.html?preview=1` and `&noautoplay=1`):** Passed on phone (`390 × 844`, stage `342 × 608`, `overflowX: false`) and desktop (`1440 × 900`, stage `349 × 620`, `overflowX: false`). Portrait `1080 × 1920` poster loaded cleanly, blocked-autoplay kept poster + "Tap for sound" visible, autoplay started muted (`is-playing`), tap activated sound mode and hid overlay/shield, upper offer card revealed `$67` one-time lifetime access with `Yes, Upgrade My Order`, written offer and decline links available immediately, and decline button routed cleanly to the isolated `/greens-thank-you.html?preview=1` fixture with no transaction or order token. Zero page errors.
- **Live page (`https://shop.sixpackabs.com/pages/greens-offer-4` and `?noautoplay=1`):** Passed signed out on phone (`390 × 844`, stage `342 × 608`, `overflowX: false`) and desktop (`1440 × 900`, stage `349 × 620`, `overflowX: false`). Confirmed served `aag-abs-by-ai-poster.jpg` (`1080 × 1920`), `youtubeId: "65_YpOk2t2w"`, `revealAt: 309.65`, `launched: false`, `noindex,nofollow`, single `$67` lifetime offer (`replacesMonthly: false`, `cta: "Yes, Upgrade My Order"`), muted autoplay (`is-playing`), blocked-autoplay fallback, tap-to-sound transition, intact `sales` (`M-fQKJHsmgc`) and `upsell-2` (`QIn7LiWXKrM`) configs, intact `/pages/greens` and `/pages/greens-offer-2` (`HTTP 200`), and zero page errors. Visually verified live phone and desktop screenshots.

## Queue and status distinction

- **Edit Queue:** `WV-12` updated to `uploaded` (rev 18) and read back. Handoff entry removed from `Handoffs/README.md` OPEN.
- **Private preview:** Passed.
- **Live fourth upsell page (`https://shop.sixpackabs.com/pages/greens-offer-4`):** Installed and verified on phone and desktop.
- **Storefront launch state:** Unchanged (`launched: false`, `noindex,nofollow`, Stripe test mode). Remaining funnel launch gates (Rocktomic stock/variants, remaining upsell videos, live Stripe keys, and launch authorization) stay separate.

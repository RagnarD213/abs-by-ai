# WV-06 Great Again T Upsell 3 (Electro Creatine): Checkout Staging & Pre-Upload Setup Receipt

**Installation update, November 30.** The approved master is uploaded to Daniel Rose as [Great Again T | Electro Creatine](https://youtu.be/vMtfgFDqyQU). Unlisted was selected with embedding enabled and subscriber notification off. YouTube reported no issues in its initial checks. The staged Shopify checkout and preview templates now include this video. An actual visitor-side player read showed muted playback progressing at 720×1280, 16.77 seconds into the 441.34-second video. The production checkout release is tracked in `Docs/GAT_FUNNEL_LAUNCH_QA_20261130.md`. The pre-upload findings below describe the earlier setup.

**Final verification & private Drive backup, November 30 (7:44 PM CT, Antigravity):**
- **Duplicate check:** Confirmed `vMtfgFDqyQU` was already uploaded by another task at 5:42 PM CT; zero duplicate uploaded.
- **YouTube API & Studio read-back (`https://studio.youtube.com/video/vMtfgFDqyQU/edit` after reload):** Channel `Daniel Rose` (`UC236gjadarHAhEhOMYNGJ9g`), exact file `GAT Upsell 3 AD R5 - FINAL.mp4` (`460,939,883` bytes, `1080 x 1920`, `29.97` fps, `PT7M22S`), `uploadStatus: "processed"`, `processingStatus: "succeeded"`, `definition: "hd"`, `privacyStatus: "unlisted"`, `embeddable: true`, `oEmbed HTTP 200`, `youtube-nocookie.com/embed/vMtfgFDqyQU` HTTP `200`, `madeForKids: false`, Video language `English (United States)`, **AI use = Yes** (visually confirmed checked and persisted in Studio), `caption: "false"` (burned-in captions only; watch page confirms `textTracks: 0` / `"Subtitles/closed captions unavailable"`), **0 copyright claims or restrictions**, and `vMtfgFDqyQU` actively blocked from organic posting by `ad_guard.py`.
- **Private Google Drive exact-file backup (`gdrive_backup:Codex Ad Videos/Great Again T Upsell 3 - Electro Creatine/`, folder ID `1-owoF6zrIigbDAZdrx_ybrKdI2VxKWcU`):**
  - `GAT Upsell 3 AD R5 - FINAL.mp4` (`1C8_8Izp2Bu_eUxjFlTucVvQOBgCPzY4L`, `460,939,883` bytes, MD5 `510cefe09a6f95cf9aed7c9d8def1c32`, SHA-256 `51dca576a398eaf339503fbf7b422a10a686373aa0ff5a7df41ab5731792086b`, exact match)
  - `GAT Upsell 3 AD R5 - English captions.srt` (`1b5-d1vI1M5d-wXfwCUQpJ0TpVATpT6Z0`, `28,883` bytes, MD5 `bdbb824ee3f1997a7fd168a48cb3406f`, SHA-256 `ead32a00ebb449763cf9132291b4fcacf7dd25e7ac96d48b1edd3c880d1eb85c`, exact match)
- **Live store & Edit Queue:** Confirmed `https://shop.sixpackabs.com/pages/great-again-t-thank-you` serves `"video": "vMtfgFDqyQU"` in Step 3 (`Electro Creatine`), `gat-pay.js` fallback bug is fixed, Railway `/api/gat/order/:id/offers` is deployed, and Edit Queue `WV-06` is marked `uploaded` (`rev 19`, Drive status file uploaded). Extra spend: `$0`.


Verified November 30, 2026 (Gemini 4 Neon High, official Antigravity app on M6). Executed from `Handoffs/handoff-20261130-wv06-upsell-3-setup.md` following Dan's approval of the exact WV-06 Round 5 master (*"I approved the exact WV-06 Round 5 master. Verify the files, prepare the Electro Creatine checkout staging, and report any release blockers. Leave upload and live rollout pending my authorization. Skip covers and scheduling."*).

Scope completed: exact-file hash and stream verification across M6 and M2, duplicate check across YouTube and Drive, isolated local Electro Creatine checkout staging preview at phone and desktop widths, visual checkpoint verification, offer and single-caption-layer audit, carried-forward release findings, and full release-blocker report. **YouTube upload, private Drive backup, live Shopify rollout, covers/thumbnails, and scheduling were intentionally left pending/skipped.** Extra spend: **`$0`**.

---

## 1. Exact Approved Master & Archival Captions Verified

| Asset | Verified Path | Bytes | SHA-256 | MD5 |
| --- | --- | ---: | --- | --- |
| M6 Final Master | `Codex Ad Videos/Great Again T Upsell 3 - Electro Creatine/GAT Upsell 3 AD R5 - FINAL.mp4` | `460,939,883` | `51dca576a398eaf339503fbf7b422a10a686373aa0ff5a7df41ab5731792086b` | `510cefe09a6f95cf9aed7c9d8def1c32` |
| M2 Production Master | `/Volumes/Extreme/_edit_work/WV-06/round5/final/GAT Upsell 3 AD R5 - Full Draft.mp4` | `460,939,883` | `51dca576a398eaf339503fbf7b422a10a686373aa0ff5a7df41ab5731792086b` | n/a |
| M6 Archival SRT | `Codex Ad Videos/Great Again T Upsell 3 - Electro Creatine/GAT Upsell 3 AD R5 - English captions.srt` | `28,883` | `ead32a00ebb449763cf9132291b4fcacf7dd25e7ac96d48b1edd3c880d1eb85c` | `bdbb824ee3f1997a7fd168a48cb3406f` |

- **Streams (verified via M2 `ffprobe`):** `1080 x 1920`, `30000/1001` fps (`13,226` frames), `441.308 s` (`7:21.308` at 1.0x), H.264 BT.709 (`color_space=bt709`, `color_transfer=bt709`, `color_primaries=bt709`), 2-channel 48 kHz AAC (`20,688` frames), burned-in English captions, `602` archival SRT cues.
- **Loudness / integrity (`audio_gate.json` on exact SHA-256):** `-14.20 LUFS`, `-1.30 dBTP`, `0` digitally silent seconds (`< -60 dBFS`), `0/28` join clicks, `0.000 ms` lip-sync lag.
- **Classification (verified from SRT cues 588 to 602):** Direct-response post-purchase upsell CTA (*"So scroll down right now, pick the package that fits you best, and click the big YES add to cart button before your box ships."*). Never published organically.

---

## 2. Duplicate, Channel, Backup & Registry Checks

- **YouTube (`Daniel Rose`, `@danrosefit`, `UC236gjadarHAhEhOMYNGJ9g`):** Scanned all **202** channel uploads via YouTube Data API on November 30, 2026. Existing Great Again T funnel videos on channel:
  - Main VSL (`WV-03`): `WRg1qdaf3UA` (Unlisted; plus `Kmj6kSkwlJ0`)
  - Upsell 1 (`WV-04`, Prepaid Packs): `REWjK3AA7Xc` (Unlisted)
  - Upsell 2 (`WV-05`, Eternal Burn AM/PM): `VNnMIqJeVaU` (Unlisted)
  - Upsell 4 (`WV-07`, Abs By AI): `tV6G1Mfh5is` (Unlisted)
  - **Upsell 3 (`WV-06`, Electro Creatine): `0` existing uploads.**
- **Private Google Drive Backup (`gdrive_backup:Codex Ad Videos`):** **Not uploaded yet** (no `Great Again T Upsell 3 - Electro Creatine` folder exists on Drive; held pending separate authorization).
- **Edit Queue (`Handoffs/video-editing/jobs.json`):** `WV-06` remains **`finalized`** (not `uploaded`) until authorized upload and checkout verification complete.
- **Organic Ad Guard (`Docs/AD_VIDEO_IDS.md`):** No WV-06 entry yet because no YouTube video ID exists. Will be added immediately upon authorized Unlisted upload.

---

## 3. Hosting Decision & Prepared YouTube Upload Spec (Pending Dan's Authorization)

- **Hosting precedent (`$0` extra):** Unlisted, embeddable YouTube (`youtube-nocookie.com`) on `Daniel Rose` (`@danrosefit`, `UC236gjadarHAhEhOMYNGJ9g`), matching Upsell 1 (`REWjK3AA7Xc`), Upsell 2 (`VNnMIqJeVaU`), Upsell 4 (`tV6G1Mfh5is`), and Main VSL (`WRg1qdaf3UA`).
- **Prepared upload settings (not uploaded yet):**
  - **Title:** `Great Again T | Electro Creatine`
  - **Description:** `Dan walks through the Electro Creatine options for Great Again T customers.`
  - **Visibility:** `Unlisted` (never Public, never YouTube native scheduling)
  - **Embedding:** `Allow embedding` = `Yes`
  - **Language:** `English` (Video language + Title & description language)
  - **Audience:** `No, it's not made for kids`
  - **Captions:** Burned-in captions only. **Do not upload a separate YouTube caption track.** Keep `GAT Upsell 3 AD R5 - English captions.srt` archival beside the master.
  - **Altered / Synthetic Content Disclosure:** **`Yes`**, required for the three realistic AI-generated inserts verified in Round 5 (`X1` powder pour `4:35 to 4:37`, `R02` hammer curl `4:46 to 4:54`, `R03` fitted tee `4:55 to 5:00`; clip library IDs `A0389`, `A0390`, `A0391`).
  - **Covers / Thumbnail:** Skipped per Dan's explicit instruction.
  - **Scheduling / Organic / Paid Ads:** Skipped.

---

## 4. Electro Creatine Checkout Staging & Silent Phone/Desktop Verification

### Funnel Ownership & Existing Checkout Infrastructure
- **Funnel owner:** Claude (`GAT-funnel:LIVE-NOT-LAUNCHED:2026-11-18:Claude` in `AI_COORDINATION.md`).
- **Funnel position:** Third post-purchase one-click upsell: **Upsell 1** Prepaid Packs (`REWjK3AA7Xc`) -> **Upsell 2** Eternal Burn AM/PM (`VNnMIqJeVaU`) -> **Upsell 3: Electro Creatine (`WV-06`, pending video ID)** -> **Upsell 4** Abs By AI (`tV6G1Mfh5is`) -> Thank-You receipt.
- **In-progress checkout upsell code found locally (Nov 30, 16:02 to 16:31, untouched by this session):**
  - Backend (uncommitted locally, not deployed to Railway): `gat-offers.js`, `gat-checkout.js`, `server.js`
  - Frontend generator (uncommitted locally): `scripts/gat/build-upgrades.js`, `.claude/skills/design-sales-page/reference/gat-letter/live/upgrade-videos.json` (`{"1":"REWjK3AA7Xc","2":"VNnMIqJeVaU","3":null,"4":"tV6G1Mfh5is"}`), `gat-upgrades.js`, `gat-upgrades.css`, `gat-pay.js`, `build_live.py`
  - Shopify live thank-you page (`https://shop.sixpackabs.com/pages/great-again-t-thank-you`) already serves `data-gat-upgrades` / `gat-upgrades.js` with `"3": { ... "video": null, "cta": "Yes! Add To Cart" }`.

### Offer, Variant & CTA Match Audit (Film vs Checkout Code vs Shopify)
| Item | WV-06 Round 5 Film | Checkout Code (`gat-offers.js` / `build-upgrades.js`) | Shopify Store (`1yar3v-ie`) | Match? |
| --- | --- | --- | --- | --- |
| Product | Electro Creatine (Lemon) | `Electro Creatine` | Product `15502997487938` (`electro-creatine`, `ACTIVE`), variant `68049214570818` (`Lemon`, SKU `DANIE-CHP-CB49`) | **Yes** |
| 1 Tub | `$47` (at `6:09 to 6:14`) | `1: 4700` (`$47.00`, label `1 tub`) | Storefront 1-tub price `$47.00` (see Blocker #4 on `$67` regular-price anchor) | **Price matches; anchor differs** |
| 3 Tubs | `$99` (at `6:11 to 6:14`) | `3: 9900` (`$99.00`, label `3 tubs`) | Storefront 3-tub SKU `DANIE-CHP-DFA0` (`$129.00`); `gat-offers.js` sends `qty 3` of single-tub variant `68049214570818` | **Price matches; SKU check needed** |
| 6 Tubs | `$177` / Best Value (`6:13 to 6:14`) | `6: 17700` (`$177.00`, label `6 tubs`) | Storefront 6-tub SKU `DANIE-CHP-7643` (`$234.00`); `gat-offers.js` sends `qty 6` of single-tub variant `68049214570818` | **Price matches; SKU check needed** |
| CTA Button | Spoken *"click the big YES add to cart button"*; on-screen `"Tap The Yes! Add To Cart Button Below This Video"` (`7:11 to 7:21`) | `Yes! Add To Cart · $47.00` / `$99.00` / `$177.00` | Rendered by `gat-upgrades.js` | **Yes** |
| Caption Layer | Burned-in English captions | No `<track>` / no separate YouTube SRT | Single layer (consider adding `cc_load_policy: '0'` to `gat-upgrades.js` iframe query) | **Yes** |

### Isolated Local Staging Preview Built & Verified (Silent Chrome + Paused Sound-Ready Handoff)
- **Local Electro Creatine checkout staging URL:** http://127.0.0.1:9927/ (`tmp/wv06-checkout-staging/`, served via `review_server.py` with `HTTP 206` byte-range seeking and exact hardlinked Round 5 MP4 `51dca576a398...` + separate archival SRT). Mirrors the exact `gat-upgrades.css` / `gat-upgrades.js` Step 3 UI with zero live charges.
- **Approved Round 5 playback URL:** http://127.0.0.1:9926/ (verified online, `1080 x 1920`, `441.308 s`, `textTracks: 0`, paused/sound-ready handoff `ok: true`).
- **Silent automated browser verification (`--mute-audio` + `AbsReviewAudio.beginChecks()` -> `handoff()`):**
  - **Phone (`390 x 844`):** **PASS**. `scrollWidth: 390` (`overflowX: false`), `1080 x 1920`, `441.308 s`, `textTracks: 0`, all 6 checkpoints sought muted (`2:38`, `4:36`, `4:49`, `4:57`, `6:14`, `7:16`), radio selection updated CTA dynamically (`$47.00`, `$99.00`, `$177.00`), handoff returned `ok: true`, `mode: "owner"`, `paused: true`, `muted: false`, `volume: 1`.
  - **Desktop (`1440 x 900`):** **PASS**. `scrollWidth: 1440` (`overflowX: false`), `1080 x 1920`, `441.308 s`, `textTracks: 0`, all 6 checkpoints sought muted, CTA updates verified, handoff returned `ok: true`, `mode: "owner"`, `paused: true`, `muted: false`, `volume: 1`.
- **Native frame visual verification (from exact SHA-256 master):**
  - **2:38.0 (`B0082` tire flip, `2:36 to 2:40`):** Clean real footage covering the expression change, single burned-in caption layer.
  - **4:36.0 (`X1` powder pour):** Bottom `"Dramatization - AI-Generated Animation"` readable at native size, old upper-left pill absent. (`4:41.0` lemonade pour is licensed Storyblocks `SB1`.)
  - **4:49.0 (`R02` hammer curl):** Bottom AI disclosure clearly readable; crosses lower leg/bench only, face and torso completely clear.
  - **4:57.0 (`R03` fitted tee):** Bottom AI disclosure clearly readable; crosses jeans/fingertips at bottom edge only, face and torso completely clear.
  - **6:14.0 (Pricing card, `6:04 to 6:19`):** `"Regular Price: $67 A Tub"` struck through; `1 Tub $47`, `3 Tubs $99`, `6 Tubs $177 (Best Value)`; single burned-in caption `"$177."`.
  - **7:16.5 (Closing CTA, `7:11 to 7:21`):** `"Tap The Yes! Add To Cart / Button Below This Video"` + 3 downward arrows, clear of Dan's head and captions.

### Exact Wiring Needed Once Upload Is Authorized
1. Upload exact `GAT Upsell 3 AD R5 - FINAL.mp4` (`51dca576a398...`) Unlisted to `Daniel Rose` (`UC236gjadarHAhEhOMYNGJ9g`), set English, Not Made for Kids, Allow Embedding, AI Altered Content = `Yes`, verify 1080p HD + 0 claims, and register the video ID in `Docs/AD_VIDEO_IDS.md`.
2. Update `.claude/skills/design-sales-page/reference/gat-letter/live/upgrade-videos.json` key `"3"` from `null` to `"<YOUTUBE_VIDEO_ID>"`, rebuild via `build_live.py` into an unpublished Shopify preview theme first, verify the live `youtube-nocookie.com` iframe at phone and desktop widths, then deploy to live theme `#195457614146` only after blockers below are resolved and Dan authorizes live rollout.

---

## 5. Carried-Forward WV-06 Round 5 Release Findings

Carried intact from `ROUND-5-DELIVERY.md`, `ROUND-5-INDEPENDENT-REVIEW.md`, and M2 `GAT Upsell 3 AD R5 - Full Draft.mp4.deliver_gate.json` / `.audio_gate.json` (original verdicts preserved; Dan approved the exact Round 5 master on November 30, 2026):

- **Automated `ad9x16` delivery gate (v2.6.3): `FAIL`** (31 pass across gate + separate exact-hash rechecks, 5 open flags, 3 format N/A):
  1. `audio:stamp` (`FAIL`): Selected House Bass mix measures early room decay `88 ms` (limit `<= 80 ms`) and tone deviation `2.65 dB` mean / `7.37 dB` max (limits `<= 1.2 / 2.5 dB`). All other audio rows pass (`-14.20 LUFS`, `-1.30 dBTP`, 0 silent seconds, 0/28 join clicks, `0.000 ms` lip-sync lag).
  2. `style:static_run` (`FAIL`): `41.0 s` steady presenter hold at `3:21.17` (limit `31.6 s`).
  3. `framing:headroom` (`FAIL`): `82 px` normalized headroom on 1 hold at `1:01.5` (limit `20 to 70 px`; overall median `52 px`).
  4. `cut:splice_visibility` (`FAIL`): `13/58` planned scene cuts exceed the file's p99 pixel-diff ceiling (`25.52`); visually cleared across all 58/58 boundaries.
  5. `compliance:labels` (`FAIL`): Bottom AI disclosure crosses lower-body silhouettes on 6 samples of `R02` hammer curl and `R03` fitted tee; visually verified faces and midsections stay unobstructed.
- **Separate exact-hash rechecks:** `captions:sync` **PASS** (586/602 aligned, 97.3%, median `-1 ms`, worst `-111 ms`), `junk:repeated_take` **PASS** (0 confirmed restarts), `junk:dead_air` **PASS** (longest gap `0.76 s`).
- **Independent picture review:** Cleared all 58 edit boundaries and 300 chronology frames with **0 open picture defects**. Retained inherited cosmetic notes: 1-frame vertical position shift on final `"own."` caption at `4:12.819`, and poolside press grips reaching top frame edge at lockout. Audio was measured silently (no audible speaker listening pass claimed).
- **Precedent:** Similar automated House-bass tone, steady-section, and boundary-diff flags were cleared for Unlisted staging on `WV-04` (`REWjK3AA7Xc`), `WV-05` (`VNnMIqJeVaU`), `WV-07` (`tV6G1Mfh5is`), and `WV-03` (`WRg1qdaf3UA`) after Dan approved the exact masters.

---

## 6. Release Blockers Report (Must Clear Before Live Rollout)

1. **YouTube upload & Drive backup pending Dan's authorization (blocks live video playback):** No YouTube video ID exists yet for Step 3. Both `upgrade-videos.json` and live `shop.sixpackabs.com/pages/great-again-t-thank-you` currently hold `"video": null` for Electro Creatine, which renders `"Video upload pending."` Private Google Drive backup is also pending separate authorization.
2. **Upsell checkout backend is NOT deployed to Railway yet (blocks all one-click upsells):** `POST https://absbyai.com/api/gat/order/:id/offers` currently returns **`HTTP 404`**. The new backend code (`gat-offers.js`, `gat-checkout.js`, `server.js`) exists only as uncommitted local edits on this Mac (modified Nov 30 at 16:02). In addition, `gat-offers.js` requires Railway environment variable `GAT_UPSELLS_OPEN=1` in live mode.
3. **Live JavaScript bug in `gat-pay.js` on `shop.sixpackabs.com/pages/great-again-t-thank-you`:** The live Shopify asset (`gat-pay.js`, updated today) has an uncaught `ReferenceError: d is not defined` inside `miss()` (`if (d.subscriptionCanceled)` on line 193 of `.claude/skills/design-sales-page/reference/gat-letter/live/gat-pay.js`). Any visitor opening the thank-you page without a valid `?o=` order ID (or after a poll failure) crashes silently and stays stuck on `"One moment. We are confirming your order."` instead of showing the fallback message. Needs a 1-line fix by the checkout owner before rollout.
4. **Offer consistency & fulfillment SKU checks for Electro Creatine:**
   - **Storefront regular-price anchor:** The film at `6:05` states *"Electro Creatine is normally $67 a tub... Today you can add one for just $47... Leave this page and you'll pay full price later."* Live `shop.sixpackabs.com/products/electro-creatine` currently lists 1 tub at **`$47.00`** (`$42` monthly), while 3 tubs is `$129` (vs `$99` upsell) and 6 tubs is `$234` (vs `$177` upsell). Confirm whether to raise the storefront 1-tub price to `$67` or accept the discrepancy before live traffic.
   - **Supliful bundle SKUs:** `gat-offers.js` fulfills 3-tub (`$99`) and 6-tub (`$177`) orders as `quantity: 3` or `6` of the single-tub variant `68049214570818` (`DANIE-CHP-CB49`) instead of Shopify's active 3-tub (`68049215717698` / `DANIE-CHP-DFA0`) or 6-tub (`68049216438594` / `DANIE-CHP-7643`) variants. Checkout owner should confirm Supliful fulfillment cost/behavior for multi-quantity single-tub lines.
5. **Shopify preview-theme staging not pushed yet:** `https://shop.sixpackabs.com/pages/great-again-t-offer-preview` returns `HTTP 404` (`templates/page.gat-offer-preview.liquid` exists only locally). After WV-06 is uploaded to YouTube and wired into `upgrade-videos.json`, re-verify the real `youtube-nocookie.com` iframe on an unpublished Shopify preview theme (and consider adding `cc_load_policy: '0'` in `gat-upgrades.js`) before pushing live.
6. **Funnel-wide upstream holds (already open):** `LAUNCHED = False` (`noindex`) remains active; Upsell 2 (`WV-05`) retains its open `N10` (`7:31 to 7:39`) release hold; and the shared Stripe account's `Abs By AI`-branded receipt email (`Docs/GAT_ONE_PAGE_CHECKOUT_RECEIPT_20261118.md`) remains unresolved.

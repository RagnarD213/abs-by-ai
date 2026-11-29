# WV-07 Great Again T Upsell 4 (Abs By AI) — YouTube, Cover & Backup Setup Receipt

Verified November 29, 2026. Executed from `Handoffs/handoff-20261129-wv07-upsell-4-setup.md` following Dan's Round 4 approval (*"Everything looks good and is approved. Go ahead and proceed with the edit."*, November 29, 2026) and blind thumbnail selection (*"Let's go with X2. Finalizing install X2"*, Round 2 · X2). Scope covers custom vertical thumbnail approval, Unlisted YouTube staging, exact-file private Google Drive backup, provenance verification, carried-forward release findings, silent watch-page/caption verification, and funnel dependency handoff. Excludes paid ad campaigns, organic scheduling, and live checkout activation. Extra paid API spend: `$0`.

## Exact Approved Master & Archival Transcript Verified

- **M6 master:** `Claude Ad Videos/Great Again T Upsell 4 Abs By AI - WV-07/GAT Upsell 4 AD R4 - FINAL.mp4`
- **M2 production reference:** `/Volumes/Expansion/_edit_work/WV-07/round4/GAT Upsell 4 AD R4 - Checked Private Review.mp4`
- **Byte size:** `257,629,852` bytes (exact match across M6, M2, private Google Drive backup, and YouTube API `fileDetails.fileSize: "257629852"`)
- **SHA-256:** `43777f2ade34e200beb37ec8d05ce91c6a34944f236f5bcbe3da3af2fdb92905` (exact match across M6, M2, and Drive)
- **MD5:** `6ec3ed68b2530a18308c29936355ff80` (exact match across M6 and Drive)
- **Streams:** `1080 × 1920`, `30000/1001` fps (`8,358` frames), `4:38.879` (`PT4M39S`), H.264 + stereo AAC, burned-in English captions.
- **Archival English SRT:** `Claude Ad Videos/Great Again T Upsell 4 Abs By AI - WV-07/WV-07 Round 4 transcript.en.srt` — `19,001` bytes, SHA-256 `adbfb0b34b53f272be0dfbfe89fbf72173574beeb0b69b2a7b1e62072242552b`, MD5 `c384a03eabae07d5fec58d1e3149175a` (stored separately from player media; not uploaded as a YouTube caption track).
- **Ending classification (verified from final SRT lines 386–393):** Definite direct-response upsell CTA (*"Click Accept Offer below right now, claim your lifetime access, and I'll see you on the other side."* with on-screen Soft Blue Light `"Click The Button Below / To Try Abs By AI"` and downward arrows). Never published organically.

## Approved Custom Thumbnail (Installed & Read Back)

- **Selected option:** **Round 2 · X2** from the blind thumbnail review (`http://127.0.0.1:9857/`, logged via `_shared/blind-image/blind.py pick`; Round 1 eight-option blind review led to Dan's Round 2 dark-studio refinement with relaxed natural expressions, real poolside side-lateral raises clip inside the Abs By AI workout app, natural bottle grip, and exact three-part headline).
- **Headline (Title Case):** `Wait! One Final Step` / `Great Again T Workout & Nutrition Program` / `One Time Discount Opportunity!`
- **Installed file:** `social media graphics/youtube/thumbnails/Great Again T Abs By AI/WV-07 | 9x16 | R2-X2 FINAL.jpg` (`1080 × 1920`, `310,123` bytes, SHA-256 `1113e27063b4562d533d0a009ccdcd66e02b24b6e2b4a9c0fa97ab3246118172`, MD5 `f5ad2376f65002df9af9f228f1707345`).
- **Live read-back:** Downloaded `https://i.ytimg.com/vi/tV6G1Mfh5is/maxresdefault.jpg` (`1280 × 720`, JPEG) and `hqdefault.jpg` (`480 × 360`, JPEG) and visually confirmed YouTube is serving the exact approved Round 2 · X2 design.

## YouTube Read-Back (Studio + Data API)

- **Watch URL:** https://www.youtube.com/watch?v=tV6G1Mfh5is
- **Share URL:** https://youtu.be/tV6G1Mfh5is (HTTP 303 redirect verified)
- **Embed URL:** https://www.youtube-nocookie.com/embed/tV6G1Mfh5is (HTTP 200 header verified)
- **Studio URL:** https://studio.youtube.com/video/tV6G1Mfh5is/edit
- **Video ID:** `tV6G1Mfh5is`
- **Channel:** `Daniel Rose` (`@danrosefit`, `UC236gjadarHAhEhOMYNGJ9g`) — verified 0 prior matching videos across 198 uploads before uploading (only Upsell 1 `REWjK3AA7Xc` and Upsell 2 `VNnMIqJeVaU` existed).
- **Title:** `Great Again T | Abs By AI`
- **Description:** `Dan walks through the Abs By AI workout and meal-plan options for Great Again T customers.`
- **Language:** `English` — both Video language and Title & description language saved in Studio and read back via Data API (`defaultLanguage: "en"`, `defaultAudioLanguage: "en"`).
- **Audience:** `No, it's not made for kids` (`madeForKids: false`, `selfDeclaredMadeForKids: false`).
- **Captions:** Burned-in captions in video; zero separate caption tracks uploaded (`contentDetails.caption: "false"`, `video.textTracks.length === 0`, watch-page CC button shows *"Subtitles/closed captions unavailable"*).
- **AI use disclosure:** `No, AI wasn't used` (verified checked in Studio — see provenance audit below).
- **Visibility:** `Unlisted` (verified in Studio and via YouTube Data API).
- **Embedding:** `Allow embedding` checked in Studio; API `embeddable: true`; YouTube oEmbed returned HTTP 200.
- **HD Processing:** Complete — Studio shows `Standard Definition complete` and `High Definition complete`; API reports `uploadStatus: "processed"`, `processingStatus: "succeeded"`, `definition: "hd"`, `thumbnailsAvailability: "available"`, `fileDetailsAvailability: "available"`; watch player quality menu lists `1080p HD`, `720p`, `360p`, `144p`, `Auto`.
- **Claims / Restrictions:** None — Studio Details Notices shows `—`; Studio Claims (`/claims`) reports *"No claims were found in this video"*, *"No copyrighted content was found in your video."*, *"No impact to video's reach"*, and *"No impact to channel"*.

## Insert & Imagery Provenance Audit

Checked against `Claude Ad Videos/Great Again T Upsell 4 Abs By AI - WV-07/recipe-round-3/graphics_manifest.json`, `ROUND-4-DELIVERY.md`, and `/Volumes/Expansion/_edit_work/WV-07/meal/picks.json`:

| Timeline (R4) | Visual / Insert | Verified Provenance |
|---|---|---|
| Throughout | Dan on camera | Real camera shoot `C1904` keyed onto Wood Kitchen backdrop |
| 0:42–0:53, 1:51–1:58, 3:23–3:38, 3:43–3:47, 4:33–4:38 | List (`L01`), Study (`S01`), Price (`O01`), Guarantee (`K01`), CTA (`C01`) | Soft Blue Light HyperFrames motion graphics |
| 1:06–1:15 | App beside Great Again T bottle (`P01`) | Real Abs By AI app UI screen + real bottle render |
| 2:26–2:32 | Workout demos (`A01`) | Real poolside side laterals, real gym wide leg press, real poolside seated dumbbell overhead press (`C1675`) |
| 2:39–2:44 | Meal plans (`A02`) | Real Abs By AI app UI with two non-person AI meal-bowl photos (Salmon X1, Steak X2) |
| 2:47–2:56 | Calorie tracking + Sleep Coach (`A03`) | Real Abs By AI app UI |
| 2:58–3:04 | See Your Future Body (`A05`) | Real app screen recording (`B0006_app-flow-generate-future-self-upload-result`) showing an explicitly labeled `"AI-GENERATED"` goal image |

- **Disclosure basis:** Per `.claude/skills/_shared/VIDEO-RULES.md` ("AI label on uploads: only for real AI footage") and `youtube-packaging` (a labeled AI goal still does not trigger the altered-footage disclosure), WV-07 contains zero realistic AI-generated video clips of people or events, so `AI use` is set to **No** (matching the Upsell 2 `VNnMIqJeVaU` precedent). Dan can toggle `Altered content` to **Yes** in Studio at any time if he prefers an extra-conservative disclosure for the two non-person meal-bowl photos.

## Carried-Forward Release Findings

Carried directly from `ROUND-4-APPROVAL.md`, `ROUND-4-DELIVERY.md`, and `ROUND-4-INDEPENDENT-REVIEW.md`:

- **Shared vertical delivery gate (`FAIL`):**
  1. `House Bass room decay and tone` (FAIL): early decay 91 ms (limit ≤ 80 ms); tone mean |err| 2.06 dB (≤ 1.2 dB), max 7.34 dB (≤ 2.5 dB).
  2. `Cutaway coverage` (FAIL): 29% off main scene vs 38% vertical-ad minimum (intentional upsell camera-forward pacing).
  3. `Presenter centering` (FAIL): 2 holds at 0:37.25 (-6.2%) and 0:39.0 (+14.2%) vs ±6% threshold.
  4. `Visible joins` (FAIL): 14/89 joins above p99 pixel-diff ceiling (cleared visually across all 92/92 picture boundaries in the independent review).
  5. `Caption sync` (FAIL): 378/393 highlighted word states aligned (96.2% vs 97% min), median +46 ms, worst +682 ms.
- **Independent review (`ROUND-4-INDEPENDENT-REVIEW.md`):** Checked all 92/92 picture boundaries, 0 freeze frames, 0 black frames, 0 open watch defects; confirmed press shot at 2:30.250, repaired S19 line from 4:17.557, Salmon X1 / Steak X2 meal plans, and closing Soft Blue Light CTA. Audio was checked offline and silently (no audible speaker pass claimed).
- **Unlisted staging clearance:** Permitted under current setup rules following Dan's explicit approval of the exact Round 4 file and the WV-04 (`REWjK3AA7Xc`) / WV-05 (`VNnMIqJeVaU`) checkout-upsell staging precedent. No public release, paid ad campaign, or live checkout activation occurred.

## Silent Watch-Page & Caption Read-Back (Desktop + Phone)

- Opened `https://www.youtube.com/watch?v=tV6G1Mfh5is` muted before any playback or seeking.
- **0:58 (desktop `1280 × 800` and phone `390 × 844`):** Single crisp burned-in caption layer (`"Complete your"`), zero duplicate or YouTube-generated captions (`textTracks.length === 0`, CC unavailable).
- **2:31:** Confirmed poolside seated dumbbell overhead press with both hands and weights visible, single burned caption layer.
- **4:18:** Confirmed repaired S19 line (`"see the fastest,"`) with single burned caption layer.
- **4:37:** Confirmed closing Soft Blue Light CTA (`"Click The Button Below / To Try Abs By AI"`) + triple downward arrows + single burned caption layer.
- **Paused, sound-ready handoff verified:** Left paused at `0:58 / 4:38` with sound enabled (`Mute [m]`, volume `100%`) without playing.
- **Customer-page caption check still pending:** Because `https://shop.sixpackabs.com/pages/great-again-t-upsell-4` still returns HTTP 404 (no Shopify page or template exists yet), re-run the `CUSTOMER-CAPTIONS.md` staging acceptance check on the actual checkout page embed at phone, desktop, and fullscreen once the funnel owner builds the Upsell 4 page.

## Private Google Drive Exact-File Backup

- **Remote path:** `gdrive_backup:Claude Ad Videos/Great Again T Upsell 4 Abs By AI - WV-07/`
- **Private Drive Folder:** https://drive.google.com/drive/folders/1YflqoZq3thPq121H6Yw6RxBE1FxTeqf0 (ID `1YflqoZq3thPq121H6Yw6RxBE1FxTeqf0`, private — no public link created)
- **Files verified (`scripts/backup/verify-drive-copy.sh` + `rclone lsjson --hash`):** `PASS — 3 files, 257,958,976 bytes, every file MD5-matched, 0 differences`:
  1. `GAT Upsell 4 AD R4 - FINAL.mp4` (`14KRIFBjga_BLsyqjDm9W-TM4cOFn2LT6`, `257,629,852` bytes, MD5 `6ec3ed68b2530a18308c29936355ff80`, SHA-256 `43777f2ade34e200beb37ec8d05ce91c6a34944f236f5bcbe3da3af2fdb92905`)
  2. `WV-07 Round 4 transcript.en.srt` (`1relsxrk1kt5nAcFr_A4JtSZPcsQumbEc`, `19,001` bytes, MD5 `c384a03eabae07d5fec58d1e3149175a`, SHA-256 `adbfb0b34b53f272be0dfbfe89fbf72173574beeb0b69b2a7b1e62072242552b`)
  3. `WV-07 | 9x16 | R2-X2 FINAL.jpg` (`11YS8qZc8HuNlxk6dunkJpDPji1gXjdok`, `310,123` bytes, MD5 `f5ad2376f65002df9af9f228f1707345`, SHA-256 `1113e27063b4562d533d0a009ccdcd66e02b24b6e2b4a9c0fa97ab3246118172`)

## Great Again T Funnel Placement & Dependency

- **Placement:** **Fourth post-purchase one-click upsell (Upsell 4: Abs By AI Lifetime Access, $67 one-time)** in the `shop.sixpackabs.com` Great Again T one-page checkout funnel:
  - Upsell 1 (`WV-04`, Prepaid Packs): `https://youtu.be/REWjK3AA7Xc`
  - Upsell 2 (`WV-05`, Eternal Burn AM/PM): `https://youtu.be/VNnMIqJeVaU`
  - Upsell 3 (`WV-06`, Electro-Creatine): pending setup
  - **Upsell 4 (`WV-07`, Abs By AI):** `https://youtu.be/tV6G1Mfh5is` (embed: `https://www.youtube-nocookie.com/embed/tV6G1Mfh5is`)
- **Live activation status:** **Not live.** `https://shop.sixpackabs.com/pages/great-again-t-upsell-4` returned HTTP 404 on November 29, 2026, and no Shopify page or theme route exists yet. Hand `tV6G1Mfh5is` and `WV-07 | 9x16 | R2-X2 FINAL.jpg` to the funnel rollout owner when building the post-purchase upsell pages, and verify single-layer captions at 0:58 on the actual page embed before live rollout.

## Registry & Queue State

- **Organic guard:** Registered `tV6G1Mfh5is` in `Docs/AD_VIDEO_IDS.md` and verified via `scripts/blotato/ad_guard.py` so organic scheduling is blocked.
- **Edit Queue:** Remains `FINALIZED` (not `UPLOADED`) until live checkout placement completes.
- **Paid ads / organic socials:** None created or queued. Paid API spend: `$0`.

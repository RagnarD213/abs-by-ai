# WV-05 Great Again T Upsell 2 (Eternal Burn AM/PM) — YouTube & Backup Setup Receipt

Verified November 29, 2026. Executed from `Handoffs/handoff-20261129-wv05-upsell-2-setup.md` following Dan's Round 5 approval (*"Approved. Gemini handoff for setup"*, November 29, 2026). Scope covers Unlisted YouTube staging, exact-file private Drive backup, provenance verification, carried-forward release findings, and funnel placement documentation. Excludes paid ad campaigns, organic scheduling, and live checkout activation. Extra spend: `$0`.

## Exact Approved Master Verified

- **M6 file:** `Codex Ad Videos/Great Again T Upsell 2 - Eternal Burn AM PM/GAT Upsell 2 AD R5 - FINAL.mp4`
- **M2 production reference:** `/Volumes/Extreme/_edit_work/WV-05/round5/review/media/GAT Upsell 2 AD R5 - Full Draft.mp4`
- **Byte size:** `528,286,955` bytes (exact match across M6, M2, private Google Drive backup, and YouTube API `fileDetails.fileSize: "528286955"`)
- **SHA-256:** `099ff36ff79ea1f890d936798dab36871f10e5703543035f3cfbc573825cbbb8` (exact match across M6, M2, and Drive)
- **MD5:** `122bf9b0f04e892067cc245839634254` (exact match across M6 and Drive)
- **Streams:** `1080 × 1920`, `29.97002997002997` fps (`30000/1001`), `10:02.869` (`PT10M3S`), H.264 BT.709 + 2-channel 48 kHz AAC, burned-in captions; M6 `ebur128` read-back `-14.3 LUFS` integrated, `-1.3 dBTP` true peak (matches M2 `-14.30 LUFS` / `-1.30 dBTP`).
- **Ending classification (verified from final SRT lines 814–828):** Definite direct-response AD CTA (*"Click the button below right now and add Eternal Burn to your order and start stacking from day one..."* with on-screen `"Click The Button Below / To Try Eternal Burn"` and downward arrows). Never published organically.

## YouTube Read-Back (Studio + Data API)

- **Watch URL:** https://www.youtube.com/watch?v=VNnMIqJeVaU
- **Share URL:** https://youtu.be/VNnMIqJeVaU (HTTP 303 redirect to watch URL verified)
- **Embed URL:** https://www.youtube-nocookie.com/embed/VNnMIqJeVaU (HTTP 200 header verified)
- **Studio URL:** https://studio.youtube.com/video/VNnMIqJeVaU/edit
- **Video ID:** `VNnMIqJeVaU`
- **Channel:** `Daniel Rose` (`@danrosefit`, `UC236gjadarHAhEhOMYNGJ9g`) — verified 0 prior matching videos and 0 drafts across Videos (89) and Shorts (108) in Studio and 197 uploads via Data API before uploading.
- **Title:** `Great Again T | Eternal Burn AM/PM`
- **Description:** `Dan walks through the Eternal Burn AM and PM bundle options for Great Again T orders.`
- **Language:** `English` (both Video language and Title & description language saved in Studio and read back after reload; API `defaultLanguage: "en"`, `defaultAudioLanguage: "en"`)
- **Audience:** `No, it's not made for kids` (`madeForKids: false`, `selfDeclaredMadeForKids: false`, Studio shows *"This video is set to not made for kids · Set by you"*)
- **Captions:** Burned-in captions in video; no separate caption track uploaded
- **Thumbnail:** Finalized & approved custom 9:16 thumbnail **R3-X2-revised** (split screen: sunlit daytime terrace holding Eternal Burn AM on top, X2-style nighttime bedroom holding Eternal Burn PM on bottom, realistic wide-angle forced perspective, centered 3-line text `One Time Discount Opportunity / AM & PM Fat Burner / Complements Great Again T` made bigger and taller with trimmed ceiling space above Dan's head in the nighttime image; chosen across blind Codex + Gemini rounds R1–R3 and finalized by Dan after inspecting the live installed read-back on 2026-11-29). Installed via `scripts/youtube/set-thumbnail.js` and visually verified from the served YouTube `maxresdefault.jpg` (`1280×720`, `147,084` bytes, pillarboxed cleanly with zero cropping).
  - Final PNG (`1080×1920`, `2,230,426` bytes): `social media graphics/youtube/thumbnails/Great Again T Upsell 2 - Eternal Burn AM PM/FINAL-APPROVED/WV-05 | 9x16 | R3-X2-revised FINAL.png` (SHA-256 `0921ea66a551479b3f6e5a10f5eaa0e1021153c7c4b4c127eb23e2b0767e5067`; private Drive ID `15rToNqEx-NoCIpD_zu7F2u3UsHOZKRE7`) — ready for website upsell player poster reuse
  - Final JPG (`1080×1920`, `452,538` bytes, uploaded to YouTube): `social media graphics/youtube/thumbnails/Great Again T Upsell 2 - Eternal Burn AM PM/FINAL-APPROVED/WV-05 | 9x16 | R3-X2-revised FINAL.jpg` (SHA-256 `6a2dce451e3c37e1bcfe1ffebf64b3754476e7c3e88e06c8eed38eafa69d6fec`; private Drive ID `1w-U_EdxIZO-KEGIQXwiWLyBVJafjpVMc`)
- **AI use disclosure:** `No, AI wasn't used` (`containsSyntheticMedia: false`, verified checked in Studio after reload — see provenance audit below; unlike WV-04's Veo/Flow salad video clip at 5:35, WV-05 R5 contains zero AI-generated video clips)
- **Visibility:** `Unlisted` (verified in Studio after reload and via YouTube Data API)
- **Embedding:** `Allow embedding` checked in Studio; API `embeddable: true`; YouTube oEmbed returned HTTP 200
- **HD Processing:** Complete — Studio shows `Standard Definition complete` and `High Definition complete`; API reports `uploadStatus: "processed"`, `processingStatus: "succeeded"`, `definition: "hd"`, `thumbnailsAvailability: "available"`, `fileDetailsAvailability: "available"`; watch player quality menu lists `1080p HD`, `720p`, `480p`, `360p`, `240p`, `144p`, `Auto` (selected `Auto (1080p HD)`)
- **Claims / Restrictions:** None — Studio Notices shows `—`; Studio Claims (`/claims`) reports *"No claims were found in this video"*, *"No impact to video's reach"*, *"No impact to channel"*, and *"No copyrighted content was found in your video."*

## Insert & Imagery Provenance Audit (M2 Source Records)

Checked directly against `/Volumes/Extreme/_edit_work/WV-05/round5/work/frame-map.json`, `film/work/graphics_manifest.json`, `round1/stills/`, `round3/recipe/`, `round3-plan/sources/storyblocks/`, and `round4/assets/`:

| Timeline (R5) | Visual / Insert | Verified Provenance |
|---|---|---|
| Throughout | Dan on camera (`W1`) | Real camera shoot `C1904.MP4` keyed onto blurred Wood Kitchen backdrop (`W1.png`) |
| 1:14–1:21 | Presenter only (`n02-camera-insert.mp4`) | Real camera (`W1`); rejected meal-prep AI (`n02-ai` Veo takes) and stock meal-prep alternatives are absent |
| 1:39–1:48 & 2:05–2:08 | Belly Fat Cycle & anatomy callback (`N03`, `booster-echo`) | Animated HyperFrames diagram; rejected capsule proposal is absent |
| 1:57–2:02 | Restless sleeper (`sleep-restless-insert.mp4`) | Licensed Storyblocks stock video `SBV-348819829` |
| 2:48–2:53 | Great Again T + ingredients (`great-again-t-ingredients.png`) | Reused `P01_codex_plate.png` (`7507773c...`): Codex-generated still tabletop/ingredient scene with real Great Again T bottle label composited on, 2.42% push |
| 3:04–3:12 | Eternal Burn reveal (`eternal-reveal-motion.mp4`) | Real product bottle renders (`am.png`, `pm.png`, `gat.png`) composited on oak tabletop (`set.png`) + foreground ingredient cutouts (`foreground-am.png`, `foreground-pm.png`), 6.04% push |
| 3:35–3:40 | Garcinia Cambogia (`P03`) | Codex-generated still botanical photograph (`G04_pick.png` = `G04_codex.png` try 2, `32a7fe4b...`), 5.61% Ken Burns push |
| 4:55–5:09 | Eternal Burn PM ingredients (`eternal-pm-motion.mp4`) | Real PM bottle render (`pm.png`) + oak tabletop (`set.png`) + chamomile/valerian foreground (`foreground-pm.png`), 7.14% push |
| 6:21–6:24 | Morning curtains (`morning-curtains-insert.mp4`) | Licensed Storyblocks stock video `SBV-7221789` |
| 6:35–6:37 | Belt detail (`belt-detail-insert.mp4`) | Licensed Storyblocks stock video `SBV-352130528` |
| 6:50–6:54 | Walking couple (`couple-walking-insert.mp4`) | Licensed Storyblocks stock video `SBV-348947423` |
| 8:17–8:39 | Bundle pricing (`eternal-prices-motion.mp4`) | Real AM + PM bottle renders (`am.png`, `pm.png`) + oak tabletop (`set.png`) + foreground ingredient cutouts, 5.49% push; $97 / $147 / $247 lower panel |
| 8:42–end | Closing CTA (`C01`) & cards (`K01`–`K03`, `T01`–`T05`, `S01`–`S02`, `N05`–`N06`, `N10`–`N11`) | Soft Blue Light HyperFrames motion graphics |

- **Excluded AI video clips:** `n02-ai` meal-prep Veo takes, `E01` open-drain bathtub, and `E02` wife reaction are all absent from Round 5.
- **Disclosure basis:** Per `.claude/skills/_shared/VIDEO-RULES.md` ("AI label on uploads: only for real AI footage") and YouTube's altered/synthetic disclosure policy, WV-05 contains zero AI-generated video clips/motion of people or events, so `AI use` is set to **No** (`containsSyntheticMedia: false`). Because non-person Codex still product/botanical illustrations (`P01_codex_plate.png`, `G04_pick.png`, and product foreground layers) are retained, Dan can toggle `Altered content` to `Yes` in Studio at any time if he prefers an extra-conservative disclosure.

## Carried-Forward Release Findings & Open Live-Funnel Hold

Carried directly from `/Volumes/Extreme/_edit_work/WV-05/round5/DELIVERY.md`, `INDEPENDENT-REVIEW.md`, and `work/delivery-gate.json`:

- **Automated `ad9x16` delivery gate v2.6.3:** `FAIL` (33 passes, 5 failures, 1 unmeasured):
  1. `audio:stamp` (FAIL): Approved House bass tone comparison (`2.06 dB` mean, `7.60 dB` max; same as Round 2). Loudness `-14.30 LUFS`, true peak `-1.30 dBTP`, 0 silent seconds, 0/182 join clicks, 0.000 ms lip-sync lag.
  2. `style:coverage` (FAIL): `35.74%` off main scene vs `38%` vertical-ad threshold (intentional upsell camera-forward pacing).
  3. `splice_visibility` (FAIL): Generic pixel-difference check flagged 60 of 350 candidate join times; cleared by the full independent picture review across all 322 unique cut boundaries (0 unexplained jumps or exposed same-scene splices).
  4. `caption_sync` (FAIL): Legacy silence-onset measure reported `-580 ms` median on 36 cues; reference and rendered-picture checks verified mapped burned captions.
  5. `caption_graphic_clearance` (UNMEASURED): ASS-based test does not measure burned image compositing; exact rendered cards and captions were reviewed visually.
  6. `junk:repeated_take` (FAIL): Rapid recognizer flagged two fragments at `6:26.18` (*"cravings quiet"*) and `6:27.90` (*"Weeks 3"*); both are intact parts of the intended lines matching the approved Round 3 pickup at `r = 0.99939` waveform correlation and zero measured lag.
- **Full independent picture review (`INDEPENDENT-REVIEW.md`):** Cleared the exact hash for Dan's review — 322/322 cut boundaries, 12 chronological sheets (300 frames), 656 image verdicts (334 clean, 322 expected, 0 open defects), 0 black frames, 0 presenter freezes, hair clearance ≥ 74 px on revised camera segments. Audio inspection was offline/silent (no audible speaker listening pass claimed).
- **Unlisted staging clearance:** Permitted under current setup rules following Dan's explicit approval of the exact Round 5 file (*"Approved. Gemini handoff for setup"*) and the WV-04 (`REWjK3AA7Xc`) checkout-upsell precedent (which carried similar automated House-bass tone, slow-pacing, and pause-flag failures into an Unlisted staging upload). No public release, paid ad campaign, or live funnel activation occurred.
- **OPEN HOLD BEFORE LIVE FUNNEL PLACEMENT — N10 Quantitative Comparison (`7:30.817–7:39.359`):** The retained N10 bar graphic compares **"60 To 70%"** for *"Great Again T Alone"* against **"Complete"** for *"Stacked With Eternal Burn"*. Per Dan's approval scope, this separate release clearance remains **OPEN**. Do not enable this video in the live checkout funnel until Dan either explicitly clears N10 as-is or authorizes a revision removing the quantified bar comparison.

## Watch-Page Silent Spot-Check & Paused Sound-Ready Handoff

- Opened `https://youtu.be/VNnMIqJeVaU` (resolved to `https://www.youtube.com/watch?v=VNnMIqJeVaU`) with player muted (`muted = true`) before any playback or seeking.
- **Quality menu verified:** Listed `1080p HD`, `720p`, `480p`, `360p`, `240p`, `144p`, `Auto` (selected `Auto (1080p HD)`).
- **3:05–3:06 (`186` s):** Visually confirmed 3-bottle reveal graphic featuring **Eternal Burn AM** + **Great Again T** + **Eternal Burn PM** with foreground ingredients and lower card.
- **4:59 (`299` s):** Visually confirmed **Eternal Burn PM** bottle close-up with chamomile/valerian root foreground and ingredient callout card.
- **8:27 (`507` s):** Visually confirmed **Eternal Burn AM + PM** bundle pricing graphic (`Normally $67 A Bottle`, `1 Of Each $97`).
- **9:56 (`596` s):** Visually confirmed Dan on camera with closing checkout CTA (`"Click The Button Below / To Try Eternal Burn"`) and downward arrows.
- **Embed check:** `Allow embedding` verified in Studio, API `embeddable: true`, YouTube oEmbed HTTP 200, and `https://www.youtube-nocookie.com/embed/VNnMIqJeVaU` returned HTTP 200 (direct top-level browser tab load without an iframe/Referer produced YouTube's standard Error 153 as expected for non-iframe loads; tab closed).
- **Sound-ready owner handoff verified:** Watch tab left at `9:56 / 10:02` with `paused: true`, `muted: false`, `volume: 100%` without playing.

## Private Google Drive Exact-File Backup

- **Remote path:** `gdrive_backup:Codex Ad Videos/Great Again T Upsell 2 - Eternal Burn AM PM/GAT Upsell 2 AD R5 - FINAL.mp4`
- **Private Drive Folder:** https://drive.google.com/drive/folders/1co8yu5YtgJBYOloeirIND-m_jWeCOp8c (ID `1co8yu5YtgJBYOloeirIND-m_jWeCOp8c`, private — no public link created)
- **Private Drive File:** https://drive.google.com/file/d/1__0imyB7hosAWamtOIPqqr0Jtddj7Vny/view (ID `1__0imyB7hosAWamtOIPqqr0Jtddj7Vny`)
- **Verification (`scripts/backup/verify-drive-copy.sh` + `rclone lsjson --hash`):** `PASS` — 1 file, `528,286,955` bytes, 0 differences; Drive MD5 `122bf9b0f04e892067cc245839634254` and SHA-256 `099ff36ff79ea1f890d936798dab36871f10e5703543035f3cfbc573825cbbb8` both match the local M6 master byte for byte.

## Great Again T Funnel Placement (Separate Rollout Work)

- **Placement:** **Second post-purchase one-click upsell (Upsell 2: Eternal Burn AM/PM)** in the `shop.sixpackabs.com` Great Again T one-page checkout funnel (`Docs/GAT_ONE_PAGE_CHECKOUT_RECEIPT_20261118.md`, `Handoffs/handoff-20261118-gat-one-page-checkout.md` §6):
  - Front-end VSL (`WV-03`) → `/pages/great-again-t` → `/pages/great-again-t-order` (Stripe live one-page checkout on `acct_1TemLD...`; saves customer card in `gat-checkout.js:210` for one-click upsells)
  - Post-purchase Upsell 1 (`WV-04`, Prepaid Packs, `https://youtu.be/REWjK3AA7Xc`)
  - **Post-purchase Upsell 2 (`WV-05`, Eternal Burn AM/PM, `https://youtu.be/VNnMIqJeVaU`)** — 1-set ($97), 3-set ($147), or 6-set ($247) AM + PM bundles (`eternal-burn-am` + `eternal-burn-pm` in SixPackAbs Shop Theme)
  - Post-purchase Upsell 3 (`WV-06`, Electro-Creatine) → Post-purchase Upsell 4 (`WV-07`, Abs By AI) → `/pages/great-again-t-thank-you` (`templates/page.gat-thanks.liquid`, currently holding `<div id="gat-upsell" hidden></div>` placeholder)
- **Live activation status:** **Not live.** Post-purchase upsell pages are not built yet and remain separate checkout rollout work. Preserve the **N10 quantitative comparison hold (7:31–7:39)** before enabling `VNnMIqJeVaU` in live checkout.

## Registry & Queue State

- **Organic guard:** Registered `VNnMIqJeVaU` in `Docs/AD_VIDEO_IDS.md` and verified via `scripts/blotato/ad_guard.py` (`VNnMIqJeVaU in ad_video_ids: True`) so organic scheduling is blocked.
- **Edit Queue:** `WV-05` remains `FINALIZED` (not `UPLOADED`) until checkout staging/rollout setup completion evidence exists.
- **Paid ads / organic socials:** None created or queued. Extra spend: `$0`.

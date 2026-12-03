# RA-28 Great Again T S01 (Stop Eating Egg Whites): Paid Ad Setup Receipt

**Date:** December 2, 2026  
**Executed by:** Gemini 4 Neon (High) in official Antigravity app on M6  
**Source handoff:** `Handoffs/handoff-20261201-ra28-gat-s01-ad-setup.md`  
**Approvals:** Dan approved full R1 of `Stop Eating Egg Whites` on December 1, 2026 (`GAT S01 AD R1`), and approved blind thumbnail pick **X2** on December 2, 2026 (*"Let's go with X2. Install and finalize X2"*).  
**Extra paid API spend:** `$0` (subscription-only thumbnail generation; zero new Google Ads spend).

---

## 1. Exact Approved Master & Private Backup Verification

| Copy | Location / ID | Bytes | SHA-256 | Privacy / Status |
|---|---|---:|---|---|
| M6 Upload Master | `Codex Ad Videos/Stop Eating Egg Whites - RA-28/Stop Eating Egg Whites \| codex \| 9x16 59s \| RA-28.mp4` | `34,752,686` | `7b36cff5ea3f97997141ded59d91ad3d6f47ed1c62ad0e8ab1fc1bab958d22ab` | Verified exact match |
| M2 Production Master | `/Volumes/Extreme/_edit_work/RA-28/r1/full/Stop Eating Egg Whites \| codex \| 9x16 59s \| RA-28.mp4` | `34,752,686` | `7b36cff5ea3f97997141ded59d91ad3d6f47ed1c62ad0e8ab1fc1bab958d22ab` | Verified exact match |
| Private Google Drive MP4 | `gdrive_backup:Codex Ad Videos/Stop Eating Egg Whites - RA-28/` · Folder `1u4nySvOr-vYHYeStoR4CBN96W5qR3TC0` · File `13f9SNgGDA4PwLsTnqgPGJ5tDcILjzw2d` | `34,752,686` | `7b36cff5ea3f97997141ded59d91ad3d6f47ed1c62ad0e8ab1fc1bab958d22ab` | Owner-only (`danroseconsulting@gmail.com`) |
| Private Google Drive SRT | `captions.srt` · File `1FYy9-TWPhgqKUmwQdi7yQIZpcTv6BC8S` | `2,012` | `375b6b5fffa8696b8a5357698e09f95d22bbba0bed1bcced9a56b529ca4b6816` | Owner-only (`danroseconsulting@gmail.com`) |
| Private Google Drive Thumbnail | `RA-28 \| 9x16 \| X2 FINAL.jpg` · File `1bK9HgTGxBsEf8j0AIvJPnJeMo_0rYXgz` | `457,567` | `e0075cf8a121efc2cba74bb0613b1ee19b0549a1a5ee1242f099998ab630fe4e` | Owner-only (`danroseconsulting@gmail.com`) |

- **Format:** `45.746` s (`1,371` frames), `1080x1920`, H.264, `29.97` fps, stereo AAC (`-14.2 LUFS`, `-1.4 dBTP`).
- **Paid ad confirmation:** Final spoken CTA verified as *"Tap the button below to watch it now."* Confirmed paid ad; **never** published organically.

---

## 2. Blind Thumbnail Pick & YouTube Served Readback

- **Blind review:** 8 vertical `1080x1920` options (`X1` to `X8`) with code-set compliant copy served at `http://127.0.0.1:10130/`.
- **Dan's pick:** **X2** (*"Let's go with X2. Install and finalize X2"*), logged neutrally in `~/.absbyai-image-picks.jsonl` via `blind.py pick`.
- **Installed original:** `social media graphics/youtube/thumbnails/Great Again T S01 - Stop Eating Egg Whites/RA-28 | 9x16 | X2 FINAL.jpg` (`1080x1920`, `457,567` bytes, SHA-256 `e0075cf8a121efc2cba74bb0613b1ee19b0549a1a5ee1242f099998ab630fe4e`).
- **Served YouTube readback verified visually:**
  - `hasCustomThumbnail: true` (`thumbnails` keys include `default`, `medium`, `high`, `standard`, `maxres`, `shortsAspectRatio`).
  - **16:9 wrapper (`maxresdefault.jpg`):** `https://i.ytimg.com/vi/7KqdFwVJLtI/maxresdefault.jpg` (HTTP `200`, `1280x720`, `93,831` bytes; approved X2 centered with blurred sides, saved to `readback-7KqdFwVJLtI.jpg`).
  - **Vertical Shorts surface (`sardefault.jpg`):** `https://i.ytimg.com/vi/7KqdFwVJLtI/sardefault.jpg` (HTTP `200`, `1080x1920`, `323,508` bytes; approved X2 vertical full-bleed, saved to `readback-7KqdFwVJLtI-sardefault.jpg`).

---

## 3. Unlisted YouTube Upload Verification

- **Channel:** `Daniel Rose` (`UC236gjadarHAhEhOMYNGJ9g`, verified 0 prior RA-28 / S01 uploads before uploading)
- **Video ID:** `7KqdFwVJLtI`
- **Watch URL:** https://www.youtube.com/watch?v=7KqdFwVJLtI
- **Share URL:** https://youtu.be/7KqdFwVJLtI
- **Studio URL:** https://studio.youtube.com/video/7KqdFwVJLtI/edit
- **Title:** `Stop Eating Egg Whites | Great Again T`
- **Description:** `Codex Ad Videos/Stop Eating Egg Whites - RA-28/youtube-description.md` (product-specific copy, compliant disclaimer, UTM link to `https://40plus.sixpackabs.com/gat?utm_source=youtube&utm_medium=video_ad_description&utm_campaign=gat-s01-egg-whites`, chapters `0:00`, `0:10`, `0:24`, `0:34`, every chapter at least 10 s).
- **Tags:** `stop eating egg whites, whole eggs, egg yolks, food swaps, men over 40, great again t, daniel rose`
- **API Readback Verified:**
  - `privacyStatus: "unlisted"`
  - `uploadStatus: "processed"` / `processingStatus: "succeeded"` / `definition: "hd"` / `duration: "PT46S"`
  - `fileDetails.fileSize: "34752686"` (exact byte match to approved master)
  - `embeddable: true` (YouTube oEmbed HTTP `200` confirmed)
  - `madeForKids: false` / `selfDeclaredMadeForKids: false` / `categoryId: "26"`
  - **Altered / synthetic content:** `false` (`--synthetic false`, real Dan on camera C1906 + licensed egg-separation B-roll `B0771` + non-AI food graphics `ai: false`).
- **Organic social posting:** None performed. Registered in `Docs/AD_VIDEO_IDS.md` and verified blocked by `scripts/blotato/ad_guard.py`.

---

## 4. Great Again T Funnel, Policy & Google Ads Placement Status

- **Live destination verified:** `https://40plus.sixpackabs.com/gat?utm_source=google&utm_medium=video_ad&utm_campaign=gat-s01-egg-whites&utm_content=9x16-59s` returns `HTTP 301` preserving all UTM parameters to `https://shop.sixpackabs.com/pages/great-again-t?utm_campaign=gat-s01-egg-whites&utm_content=9x16-59s&utm_medium=video_ad&utm_source=google` (`HTTP 200`). Page still carries `<meta name="robots" content="noindex">` until full launch.
- **`sixpackabs.com` Google Ads domain policy verdict (live API check 2026-12-02 13:04 CST):** **CLEARED (`APPROVED / REVIEWED`)** on Brand Search ad `831186217897` (campaign `24453238073`). Both `COMPROMISED_SITE` and `MISLEADING_CONTENT` are gone.
- **Google Ads account & campaigns checked (`342-717-0837` `Abs by AI` & MCC `324-458-6445`):**
  - No separate SixPackAbs Google Ads account exists under MCC `324-458-6445`.
  - Account `342-717-0837` has **no Great Again T paid campaign yet** (all existing Demand Gen campaigns are for Abs By AI app / organic engagement; `24316364155` points to `absbyai.com/start`).
  - Conversion action `Great Again T Purchase` (`7907328453`) is `ENABLED` but still Secondary (`primaryForGoal: false`).
- **Existing budgets:** **100% preserved untouched** (zero Google Ads mutations executed).
- **Ready-to-run ad draft saved:** `scripts/ads/api/dgen-ads/ra28-gat-s01.json` passed `scripts/ads/ytads/lint.js` (`0` failures across 5 headlines, 3 long headlines, 3 descriptions), using `7KqdFwVJLtI` and final URL `https://shop.sixpackabs.com/pages/great-again-t?utm_source=google&utm_medium=video_ad&utm_campaign=gat-s01-egg-whites&utm_content=9x16-59s`.
- **Actual serving state:** **Not submitted to Google Ads (`DRAFT_NOT_SUBMITTED`, `$0` spend).**
- **Edit Queue (`RA-28`):** Kept at `finalized` (not flipped to `uploaded` yet because paid campaign placement is pending Dan's campaign/budget authorization per handoff rule).

---

## 5. Remaining Launch Decisions Needed From Dan

1. **Google Ads account & campaign creation:** Confirm whether to run Great Again T inside existing account `342-717-0837` (or create a separate SixPackAbs account first) and authorize creating the new **PAUSED** Great Again T Demand Gen campaign (`[GAT] [DGEN] Sales Page | MU 40+ | US`) at your chosen daily budget (for example, the `$30/day` pilot budget from `Docs/GREAT_AGAIN_T_FUNNEL_PLAN_20261110.md`).
2. **Pre-spend funnel gates (before unpausing traffic):** Complete the one live human purchase smoke test from `Docs/GAT_FUNNEL_LAUNCH_QA_20261130.md`, flip `LAUNCHED = True` (removing `noindex`), and switch `Great Again T Purchase` (`7907328453`) from Secondary to Primary when ready to optimize for purchases.

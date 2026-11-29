# WV-04 Great Again T Upsell 1 (Prepaid Packs) — YouTube Setup Receipt

Verified November 29, 2026. Scope limited to YouTube upload and Studio setup (`Handoffs/handoff-20261121-wv04-upsell-1-setup.md`, "YouTube setup now"). Separate checkout funnel staging, private Drive backup, and optional custom player poster remain pending for the later checkout task. Extra spend: `$0`.

## Master Verified & Uploaded

- **M6 file:** `Codex Ad Videos/Great Again T Upsell 1 - Prepaid Packs/GAT Upsell 1 AD R5 - FINAL.mp4`
- **Byte size:** `519,529,216` bytes (matches YouTube API `fileDetails.fileSize: "519529216"`)
- **SHA-256:** `e7df11bb30cf824dff99d448e939d71b3a4fde9caad9a2ee0c2be221b05b877e`
- **Streams:** `1080 × 1920`, `29.97002997002997` fps (`30000/1001`), `8:30.710` (`PT8M31S`), H.264 + 2-channel AAC

## YouTube Read-Back (Studio + Data API)

- **Watch URL:** https://www.youtube.com/watch?v=REWjK3AA7Xc
- **Share URL:** https://youtu.be/REWjK3AA7Xc
- **Embed URL:** https://www.youtube-nocookie.com/embed/REWjK3AA7Xc
- **Studio URL:** https://studio.youtube.com/video/REWjK3AA7Xc/edit
- **Video ID:** `REWjK3AA7Xc`
- **Channel:** `Daniel Rose` (`@danrosefit`, `UC236gjadarHAhEhOMYNGJ9g`) — verified 0 prior matching videos and 0 drafts across Videos (88) and Shorts (108) before uploading. (Note: YouTube Studio initially opened Dan's legacy `Daniel Rose - Social Response` channel `UC2eypixjy8yRTJG88eLugOw`; switched to `Daniel Rose` `UC236gjadarHAhEhOMYNGJ9g`.)
- **Title:** `Great Again T | Prepaid Pack Upgrade`
- **Description:** `Dan walks through the prepaid-pack upgrade for Great Again T orders.`
- **Language:** `English` (both Video language and Title & description language saved and read back after reload; API `defaultLanguage: "en"`, `defaultAudioLanguage: "en"`)
- **Audience:** `No, it's not made for kids` (`madeForKids: false`, `selfDeclaredMadeForKids: false`)
- **Captions:** Burned-in captions in video; no separate caption track uploaded
- **Thumbnail:** Studio auto-generated thumbnail 2 (Dan on camera; all 3 auto-generated frames visually confirmed to show Dan on camera; no custom cover uploaded)
- **AI use disclosure:** `Yes` (verified checked in Studio for the realistic AI-generated salad shot at 5:35)
- **Visibility:** `Unlisted` (verified in Studio after reload and via YouTube Data API)
- **Embedding:** `Allow embedding` checked in Studio; API `embeddable: true`; YouTube oEmbed returned HTTP 200
- **HD Processing:** Complete — Studio shows `Standard Definition complete` and `High Definition complete`; API reports `uploadStatus: "processed"`, `processingStatus: "succeeded"`, `definition: "hd"`; watch player quality menu lists `1080p HD`
- **Claims / Restrictions:** None — Studio Notices shows `—`; Studio Claims (`/claims`) reports *"No claims were found in this video"*, *"No impact to video's reach"*, *"No impact to channel"*, and *"No copyrighted content was found in your video."*

## Watch-Page Silent Spot-Check

- Opened `https://youtu.be/REWjK3AA7Xc` (resolved to `https://www.youtube.com/watch?v=REWjK3AA7Xc`) with audio muted (`Unmute (m)`) before seeking/inspection and left paused/ended (`Replay` at `8:30 / 8:30`, muted) on handoff.
- **0:35 (`0:35 / 8:30`):** Visually confirmed Dan on camera in the kitchen (no sofa cutaway).
- **8:26 (`8:26 / 8:30`):** Visually confirmed closing `"Tap The Button Below"` / `"To Upgrade Your Order"` CTA text and downward arrows.
- **No organic publishing:** Registered in `Docs/AD_VIDEO_IDS.md` so `ad_guard.py` blocks organic queueing. Edit Queue status stays `FINALIZED` until the separate checkout setup task completes.

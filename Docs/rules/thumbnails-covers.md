# Setup choices and reaction covers

Read `Docs/memory/hub-graphics.md`, `Docs/memory/hub-publishing.md`. Read `.claude/skills/_shared/VIDEO-RULES.md` in full before video, photo, thumbnail, cover, audio or publishing work. Read ai-generation.md and ads.md. The November 29 eight-option rule supersedes the earlier five-choice total.

For visible thumbnails read “Thumbnail rules for video setups” and “Thumbnail and cover mix” together. The five Codex designs include two distinct AI images of Dan acting out the topic, one real pool or studio photo cutout preserving original pixels, and two history-guided choices. Shuffle with three Google designs as neutral `X1`–`X8` and wait for Dan’s pick.

- Reaction covers: full-screen clip behind Dan, real video screenshot look (Dan, 2026-12-06)
- Thumbnail rules for video setups: blind options for public/clickable videos; one backup thumbnail without approval for autoplay website videos (Dan, 2026-11-29)
- Thumbnail and cover mix, and who makes them (Dan, 2026-10-25)

## Reaction covers: full-screen clip behind Dan, real video screenshot look (Dan, 2026-12-06)

Standing rule for Antigravity, Claude and Codex (tightening the 2026-11-16 reaction-cover rule after SL-29 Round 1). For every reaction video (Shorts and long-form), **at least half** of the distinct cover/thumbnail options presented (round up, e.g. 4 of 8 or 3 of 5) must look like a **real screenshot straight from the video**:

- **Full-screen clip in the background:** the actual video clip Dan is reacting to fills the background full-screen behind him, with no boxed frames, graphic cards, or split-screen collages.
- **No sticker outlines:** NEVER add a white keyline, cutout outline, or sticker border around Dan on these reaction covers. Match his real video-camera lighting, outfit/glasses, natural soft chroma-keyed edge, and bottom-anchored framing so he genuinely looks like part of the video.
- **Vary the foreground reaction:** give each screenshot-style option a distinctly different expressive reaction from Dan (shock, cringe, jaw-drop, pointing up, disbelief, skeptical brow) so he can pick the strongest reaction.
- Full standard: `.claude/skills/_shared/VIDEO-RULES.md`. Memory: `reaction-covers-real-video-screenshot`.

## Thumbnail rules for video setups: blind options for public/clickable videos; one backup thumbnail without approval for autoplay website videos (Dan, 2026-11-29)

Standing rule for Claude, Codex and Antigravity.

- **Website, VSL and post-purchase upsell videos with the muted autoplay + "Tap for sound" intro (where visitors normally never see a static thumbnail):** Do **not** run multi-round blind thumbnail approval rounds. Make **one clean backup thumbnail** (using Codex on Dan's ChatGPT subscription or Gemini/Flow, $0 paid APIs, accurate likeness and product bottles, headline set in code) and **install it directly without waiting for Dan's approval**, just as a clean fallback in case autoplay is blocked, slow to load, or the unlisted staging link gets seen.
- **All other video setups — organic YouTube long-form, Shorts/Reels, paid ads, and any click-to-play website video where viewers actually see a static thumbnail before pressing play:** Build and show Dan thumbnail options in the standard **blind 8-option Codex + Gemini mix** before installing (do not leave a video on an auto-generated frame unless Dan waives custom options): **5 Codex designs** (`.claude/skills/_shared/codex-image.sh`: 2 distinct AI Dan acting out the topic, 1 real pool or studio photo cutout preserving original pixels on a generated background, and 2 history-guided choices) plus **3 Google/Gemini designs** (extra unique designs following the same mix and pick-history guidance; Antigravity uses its native built-in image generator, while Claude and Codex use Google Flow in Chrome under the 2026-11-29 pacing rule; zero paid image APIs). Shuffle all 8 via `.claude/skills/_shared/blind-image/blind.py` as neutral `X1`–`X8` labels (no model names in chat, filenames or pages; log picks with `blind.py pick`; reveal scorecard only when asked), set headlines in code, serve a review page via `_shared/review_server.py`, and wait for Dan's pick before installing. Memory: `thumbnail-options-all-video-setups`.

## Thumbnail and cover mix, and who makes them (Dan, 2026-10-25)

Every initial five-choice cover/thumbnail set requires **two distinct AI images of Dan acting out the topic, one real photograph from EITHER the pool OR studio shoot, and two concepts at Codex's discretion guided by his actual approved-cover history**. The discretionary choices may include more AI Dan; do not force object-only/no-Dan designs. Dan chose C for all five Calories Shorts and says AI images of himself are his most frequent picks. Inspect recent picks and their final images before planning; record each new pick/hash and build more of the qualities he chooses, while keeping five genuinely different designs. This replaces the 2026-10-13 pool + studio + one AI Dan mix. Existing approved files stay locked.

Codex owns them; attempt Google subscription images first under the November 8 rule and retain required Codex subscription choices using `.claude/skills/_shared/codex-image.sh`, newest supported stable GPT at high effort (currently `gpt-6.1-sol`). Google subscription images are allowed; paid APIs require a documented subscription failure. Preserve original person pixels for the real-photo choice; use a real identity reference and inspect every AI Dan face. Show the checked five, both Instagram/YouTube layouts for Shorts, and stop for picks before uploading or scheduling. Full rule: `.claude/skills/_shared/VIDEO-RULES.md`, "Thumbnails: the five"; implementation: `/coverimage` and `/youtube-packaging`.

---
name: thumbnail-options-all-video-setups
description: 11-29: autoplay muted website/VSL/upsell videos (with Turn Sound On intro) get one clean backup thumbnail installed without approval; organic/paid/click-to-play video setups get the blind 5 Codex + 3 Google/Gemini (X1-X8) approval set
metadata:
  node_type: memory
  type: feedback
  modified: 2026-11-29T15:06:00-06:00
---

Dan, 2026-11-29 (refined after finalizing WV-05 Great Again T Upsell 2 thumbnail): *"Going forward let's make our rule for website videos: just go ahead and make one thumbnail and install it without approval just in case somehow it gets visible. But we don't need to do thumbnail approval rounds if the turn sound-on animation is playing in the beginning and nobody actually sees these thumbnails basically just make one backup one without approval, just in case it somehow gets seen but we don't need to do our normal thumbnail process"*

**Rule for Claude, Codex, and Antigravity:**
- **Website, VSL, and post-purchase upsell videos with muted autoplay + the "Tap for sound" / "Turn Sound On" intro** (where visitors normally never see a static thumbnail):
  - Do **not** run the multi-option blind approval process or stop to wait for Dan's thumbnail approval.
  - Generate **one clean, on-brand backup thumbnail** ($0 paid APIs — Codex subscription via `_shared/codex-image.sh` or native Gemini/Flow, accurate Dan likeness and real product bottles, crisp code-set headline) and **install it directly** on YouTube / save it as the player poster fallback so nothing ever falls back to a blank screen or awkward auto-generated frame if autoplay is blocked (e.g., iPhone Low Power Mode) or slow to load.
- **All other video setups — organic YouTube long-form, Shorts/Reels, paid ads, and any click-to-play website video where viewers actually see a static thumbnail before pressing play:**
  - Keep the full standard **blind 8-option Codex + Gemini mix** (`AGENTS.md`, `VIDEO-RULES.md`, `_shared/IMAGE-GENERATION.md`, `_shared/blind-image/blind.py`):
    - **5 Codex designs** via `.claude/skills/_shared/codex-image.sh` on Dan's ChatGPT subscription (2 distinct AI images of Dan acting out the topic using `identity-reference.jpg`, 1 real photo cutout preserving original pixels over a generated background, and 2 history-guided choices).
    - **3 Google/Gemini designs** (extra unique designs following the same mix and pick-history guidance, not copies of the 5 Codex designs): Antigravity uses its native built-in image generator (`image-generator`); Claude/Codex use Google Flow in Chrome under the 11-29 pacing rule (`_shared/blind-image/FLOW-IMAGE-RUNBOOK.md`). Zero paid API spend.
  - Shuffle all 8 via `blind.py` under neutral labels `X1`–`X8` with equal size and stripped metadata (never reveal which model made which option unless Dan asks), set headlines in code (Pillow), serve a phone-first review page via `_shared/review_server.py`, and wait for Dan's pick before installing.

Related: [[thumbnail-standard-codex-in-setup]], [[blind-google-vs-codex-images]], [[approve-revised-cover-before-install]].

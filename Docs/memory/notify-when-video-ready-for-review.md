---
name: notify-when-video-ready-for-review
description: "11-29: always notify Dan immediately when a video is ready for review (in chat + M6 desktop alert via notify_review.py, auto-fired by queue.py and editcap.py)"
metadata:
  node_type: memory
  type: feedback
  modified: 2026-11-29T17:28:00Z
---

Dan, 2026-11-29 (after DS-25 finished on M2 at 9:41 AM without notifying him until he asked for an ETA at 11:22 AM): *"Going forward, always notify me when a video is ready for review."*

**How to apply (Claude, Codex, and Antigravity):**
1. Whenever a video cut or reviewable round is ready for Dan's review, actively notify him right away: post the review link and wrap-up in chat AND send a macOS desktop notification on his M6 (`python3 .claude/skills/_shared/notify_review.py <JOB> --title "<Title>" --url "<Review URL>"`).
2. `scripts/edit-queue/queue.py` (`set <ID> delivered|draft_review`) and `.claude/skills/_shared/editcap/editcap.py` (`release <ID> --review`) both fire `notify_review.py` automatically on the M6 (including over SSH from the M2, with a 10-minute per-job dedupe and automatic skip in isolated test runs).
3. Whenever a chat launches a video edit in the background or remotely on the M2 (for example via `ssh m2 ...`), do not leave it silent after starting: set a wake-up monitor (`schedule` or background watch) so the chat notifies Dan the moment the review page goes live.

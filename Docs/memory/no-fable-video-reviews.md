---
name: no-fable-video-reviews
description: "2026-12-18: no Fable review on any video unless Dan explicitly requests it for that video; Opus, Astra, Neon, Duet stay"
metadata:
  node_type: memory
  type: feedback
  originSessionId: deec1e0d-a584-452e-866e-24e2b424b004
  modified: 2026-12-18T14:50:51.508Z
---

Dan, 2026-12-18 (WV-11 R8 prompt): "Going forward, I want to eliminate Fable review on all videos unless I specifically request Fable review because it uses too much usage."

**Why:** Fable reviews burn too much of his Claude usage.

**How to apply:** Never assign, launch or wait for a Fable review on any video (ads, VSLs, upsells, content, client). Use Opus, Astra, Neon and Duet as the job's rules allow. Only Dan's own explicit request naming that video reopens Fable, for that one review. The xreview launcher already enforces this (conservation.py FABLE_PAUSE, guard.py). Rule home: Docs/rules/claude-review-budget.md. Related: [[claude-review-budget]].

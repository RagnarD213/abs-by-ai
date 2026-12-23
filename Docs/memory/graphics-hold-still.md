---
name: graphics-hold-still
description: Full-screen cards, corner panels and lists must hold exactly still once they have animated in; no slow upward drift (Dan, 2026-12-22)
metadata:
  type: feedback
---

Once a graphic has animated in, nothing on it may keep creeping. Dan on RO-41 R3 at 1:15: "everything is slightly edging upwards or moving upwards. It looks weird. Fix that so it stays in place."

**Why:** a slow 6 to 8 px drift over the life of a card reads as a mistake, not as polish.
**How to apply:** set `drift` to 0 on side-list and title-card configs, and leave out any whole-group `y` tween after the entrance. The moving blue field and the thin light sweep are fine. The shared HyperFrames templates still default to a drift (left alone on 2026-12-22 because other sessions had open edits there). Check it by tracking the title text across the card: shift must be 0 px. Related: [[old-graphics-retired-soft-blue-hyperframes]], [[hyperframes-decision]].

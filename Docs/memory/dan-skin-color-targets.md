---
name: dan-skin-color-targets
description: Dan rejected a warm grade as "too orange" (2026-12-23); match his skin to the approved All American Greens ads and VSL using these measured numbers
metadata:
  type: feedback
---

Dan, 2026-12-23, on RA-57 Round 3 (All American Greens L10): "I look too orange. Show me options more like the other ads and VSL's color correction." He had picked that warm look himself from stills two rounds earlier.

**Why:** the look was offered as a plain "warmer" option and never measured against his approved masters. It was the most orange of 14 finished videos. Stills on a pick page hide this; he only felt it in the full ad.

**How to apply:** before offering color looks, measure his face (cheeks and forehead), body (neck, shoulders, arms) and the black tank in Lab on approved masters, and fit every option to a named approved video. Median Lab a / b / L:
- VSL R12: face 20.4 / 27.6 / 54.6, body 21.5 / 33.8 / 53.6
- L04 to L08 wide ads: face 18.9 / 26.3 / 54.7, body 20.3 / 33.6 / 55.4
- L09 pan ad (the warm end he approved): face 22.4 / 30.8 / 56.1, body 23.8 / 37.9 / 56.5
- Rejected: face 24.1 / 35.1 / 54.1, body 25.8 / 41.5 / 54.4
- Black tank stays at L 7.7. A fit on skin alone lifts it to gray, so fit the tank too.
Keep face b under about 31. Show each option beside real frames of the approved videos. Scripts: M2 job folder RA-57 `r4/recipe/` (`fit_look.py`, `stills4.py`, `skin.py`). Related: [[broll-always-colour-corrected]], [[chroma-key-standard]].

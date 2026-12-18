---
name: aag-green-and-gold-graphics-standard
description: "2026-12-18: All American Greens videos use Codex's Tub Forest Green + Gold graphics set with higher transparency (frosted translucent glass over footage), replacing Soft Blue Light for the All American Greens line."
metadata:
  node_type: memory
  type: feedback
  modified: 2026-12-18T14:40:00Z
---

# All American Greens graphics: Tub Forest Green + Gold with higher transparency (Dan, 2026-12-18)

During Round 1 review of All American Greens L06 (*Stop Eating Artichoke Hearts! Eat This Instead*, RA-41), Dan established a standing brand-wide rule:

> "For the graphics we've changed our graphics set for the All American Greens. I want you to change it for this video and for all All American Greens videos you make going forward. Look at what Codex did with the All American Greens VSL graphics. Change all the graphics to that green and gold set with a higher transparency that Codex used."

## Exact reference implementation (Codex VSL / RA-55 / RA-36)

- **Reference recipes (read-only on M2):**
  - `/Volumes/Extreme/_edit_work/RA-55/r3/recipe/forest/green_theme.py` (Tub Forest Green + Gold palette)
  - `/Volumes/Extreme/_edit_work/RA-36/r2/gfx/plan.py` and `src/forest-support.template.htm` (frosted translucent support cards)
  - `/Volumes/Extreme/_edit_work/WV-08/r6/src/r2/green/GREEN.md` and `r3/R3_PLAN.md` (VSL transparent green-glass frosted panels and lower thirds)
- **Palette (matched to the All American Greens tub label, delta E 0.3):**
  - Deep forest fill: `#0B3022` (`rgb(11, 48, 34)`)
  - Frosted glass tint: `#173D2B` (`rgb(23, 61, 43)`)
  - Full-screen moving field: base `#04110C`, drifting glow `#063A24` / `#041E12`, warm gold radial accent `rgba(229, 200, 134, ...)`
  - Tub gold border: `rgba(201, 167, 102, 0.71)` (`#C9A766`)
  - Gold accents, eyebrows, chips and icons: `#E5C886` (`rgb(229, 200, 134)`)
  - Specular highlight sweep: `#F0D696` (`rgb(240, 214, 150)`)
  - Hairline divider: `#968052` (`rgb(150, 128, 82)`)
  - Warm white body text: `#FAF7EE` (`rgb(250, 247, 238)`)
  - Dark text on gold badge: `#122216` (`rgb(18, 34, 22)`)
- **Higher transparency (frosted glass over footage):**
  - Overlay, study and support cards over footage: **75% frosted forest-green glass** (`rgba(11, 48, 34, 0.75)` or `rgba(23, 61, 43, 0.72)`) composited with real `sigma=14` Gaussian backdrop blur of the underlying kitchen footage behind the rounded card mask, plus a soft dark text halo (`0 0 2px rgba(3,12,8,0.95), 0 0 6px rgba(3,12,8,0.85)`) so text remains crisp and high-contrast even over bright white kitchen cabinets.
  - Lower thirds and slim bars over footage: **54% frosted forest-green glass** (`rgba(23, 61, 43, 0.54)`) with `sigma=14` backdrop blur, slim gold accent rail, and crisp dark text shadow/stroke.
- **Spacing and typography guardrails:**
  - Verify exact rendered text width of every line against `card_w - 2 * padding` (`>= 44px` symmetric left and right padding on 16:9 cards, so text never crowds the right edge).
  - Keep Title Capitalization on all full-screen graphic text and main lines; eyebrows stay in ALL CAPS. Never use em dashes.
  - Leave AI disclosures (`#C8CDD1` light gray) and meaningful red bad/down teaching icons un-recolored.

## Scope

- Applies to **all All American Greens videos going forward** (VSL, upsells, 16:9 ads, 9:16/1:1 ad variants, organic videos for All American Greens).
- Supersedes Soft Blue Light for the All American Greens brand line only; other Abs By AI and non-AAG videos keep Soft Blue Light unless Dan changes them.
- Existing already-approved videos are not reopened automatically.

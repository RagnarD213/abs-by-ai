---
name: flow-upscale-sparkle-trap
description: "12-19: never cut people from Flow's \"1080p Upscaled\" download (hair/beard glitter); native 720p + bicubic; run framecheck/sparkle.py before any review"
metadata:
  node_type: memory
  type: feedback
  originSessionId: deec1e0d-a584-452e-866e-24e2b424b004
  modified: 2026-12-19T20:39:39.110Z
---

In WV-11 R8/R9, Claude used Google Flow's "1080p Upscaled" download for the plate and fridge clips. Codex's R7 pipeline used the native 720p take with a plain bicubic resize. The upscaler invents hair and stubble detail that changes every frame. Dan saw the hair and beard "go sparkly / glittery" right away and called it awful quality, well below Codex's standard. Astra, Neon and Claude's still-based checks all passed it, because xreview sheets are 2 fps at 480 px and stills look sharp.

Measured face-box flicker: camera 4.7, native 720p 5.4, 1080p upscale 13.9 (plate) and 1.96x camera (fridge).

**Why:** Dan judges AI clips in motion at full size. A reviewer SHIP on stills is not proof. He questioned the $200/month Claude subscription over this gap against Codex.

**How to apply:**
- Never use the Flow 1080p upscale for a shot of a person. Use the native take.
- Run `.claude/skills/_shared/framecheck/sparkle.py CLIP CAMERA_REF`; the ratio must be 1.35 or less.
- Watch hair, skin and hands at 100% frame by frame before any page.
- Don't change a proven Codex pipeline step without A/B testing it.
- Composited props (the R9 gummies) need contact shadow, occlusion, relighting and motion blur, or they read as floating graphics.

Related: [[no-fable-video-reviews]], [[google-flow-uploads-and-generations-always-authorized]].

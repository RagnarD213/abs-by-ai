---
name: benchmark-against-claude-codex-before-review
description: "11-29: before showing Dan any video review, benchmark colour, voice, B-roll continuity, framing, and graphics against approved Claude/Codex masters and fix any gap first"
metadata:
  node_type: memory
  type: feedback
  modified: 2026-11-29T21:46:00Z
---

Dan, 2026-11-29 (after DS-25 R1 fell short on colour and voice compared to Claude/Codex): *"Going forward when you produce a video, I want you to check and see if it's up to Claude and Codex standards before presenting it to me. If you catch something like this, which isn't as good as what Claude and Codex would do, I want you to fix it before my review."*

**Why this happened on DS-25 R1:**
- R1 used a basic S-Log3 LUT (`expo=1.32`, no highlight knee, no vibrance, no S-curve contrast, no skin-only Lab rotation), leaving Dan's face ~1 stop dark and pinkish-brown (`skin_y 76`, `hue 45°`) vs Claude's approved RA-14 pool master (`skin_y 100`, golden `hue 53.6°`, ivory wall `[222, 212, 197]`), and darkened the 10/15 poolside B-roll (`C1736`) to match.
- R1's bass voice candidates (`V3`/`V4`) passed `--eq "highpass=f=70,equalizer=f=120..."` which **replaced** `voice_chain.py`'s fitted EQ instead of appending bass onto the fitted EQ string, leaving them thin and harsh so Dan never heard a true Claude/Codex warm bass mix.

**How to apply on every future video (especially Antigravity/Gemini builds):**
1. Pull an approved Claude or Codex master from the same shoot/format before final rendering and compare side-by-side by measurement AND by eye at native size (colour, skin tone, wall/neutral balance, B-roll continuity, voice tone/presence, framing, graphics, pacing).
2. Reuse Claude/Codex's proven shoot recipes verbatim as the starting point (e.g. `.claude/skills/ad-edit/reference/ra14/round2/colour/lab.py` 65-pt LUT for 8/28 pool rolls; `voice_chain.py` fitted EQ with Dan's Oct-12 bass lift appended onto the fitted EQ string).
3. Fix and re-render any gap before building or presenting the review page. Never ask Dan to choose the least-bad option from a weak set.

---
name: benchmark-against-claude-codex-before-review
description: "11-29: before showing Dan any video review, benchmark colour, voice, B-roll continuity, framing, and graphics against approved Claude/Codex masters and fix any gap first"
metadata:
  node_type: memory
  type: feedback
  modified: 2026-11-29T21:46:00Z
---

Dan, 2026-11-29 (after DS-25 R1 fell short on colour and voice compared to Claude/Codex, and then approving DS-25 R2 Look A + Voice A as up to Claude/Codex standards): *"Let's make this the rule going forward: you don't send things to me for review until color correction and voice are up to the Claude and Codex standards. I think you already got it for the cuts and everything else but focus on color correction and voice. Double-check these and make sure they're up to Claude and Codex standards."*

**Approved Gemini benchmark (DS-25 R2, 2026-11-29):**
- **Colour (Look A, Claude RA-14 Matched Gold):** 65-pt `lab.py` LUT (`expo=2.35, wb=(1.0, 1.0, 0.985), knee=0.45, sat=0.88, vib=0.54, contrast=0.20, pivot=0.46, skin_rot=9.0, skin_sat=0.97`) + matched bright daylight B-roll LUT (`ds25_C1736_pool_match_v2.cube`).
- **Voice (Voice A, Warm Bass + Broadcast Polish):** `voice_chain.py` fitted EQ + appended `,equalizer=f=120:t=q:w=0.8:g=+2.5,equalizer=f=900:t=q:w=1.2:g=+1.0,equalizer=f=3500:t=q:w=1.2:g=-0.8` + `--comp` (12/12 Audio Gate PASS, `-14.20 LUFS`, `-2.40 dBTP`).

**Why this happened on DS-25 R1:**
- R1 used a basic S-Log3 LUT (`expo=1.32`, no highlight knee, no vibrance, no S-curve contrast, no skin-only Lab rotation), leaving Dan's face ~1 stop dark and pinkish-brown (`skin_y 76`, `hue 45°`) vs Claude's approved RA-14 pool master (`skin_y 100`, golden `hue 53.6°`, ivory wall `[222, 212, 197]`), and darkened the 10/15 poolside B-roll (`C1736`) to match.
- R1's bass voice candidates (`V3`/`V4`) passed `--eq "highpass=f=70,equalizer=f=120..."` which **replaced** `voice_chain.py`'s fitted EQ instead of appending bass onto the fitted EQ string, leaving them thin and harsh so Dan never heard a true Claude/Codex warm bass mix.

**How to apply on every future video (especially Antigravity/Gemini builds):**
1. Pull an approved Claude or Codex master from the same shoot/format before final rendering and compare side-by-side by measurement AND by eye at native size (colour, skin tone, wall/neutral balance, B-roll continuity, voice tone/presence, framing, graphics, pacing).
2. Reuse Claude/Codex's proven shoot recipes verbatim as the starting point (e.g. `.claude/skills/ad-edit/reference/ra14/round2/colour/lab.py` 65-pt LUT for 8/28 pool rolls; `voice_chain.py` fitted EQ with Dan's Oct-12 bass lift appended onto the fitted EQ string).
3. Fix and re-render any gap before building or presenting the review page. Never ask Dan to choose the least-bad option from a weak set.

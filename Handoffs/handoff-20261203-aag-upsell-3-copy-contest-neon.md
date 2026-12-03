# Handoff: All American Greens Upsell 3 (ACV Detox Gummies) copy contest, Neon entry

**Date:** 2026-12-03
**For:** Gemini 4 Neon, High effort, in the official Antigravity app. Dan starts this session himself.
**This is a contest.** Name this chat `GREENS UPSELL 3 - NEON` at the start.
**Business goal:** more revenue per order in the All American Greens funnel for the January 2027 launch.

## Your job, and only this
You are one of two blind writers. Write the complete 12-section script for the third upsell in the All American Greens funnel, ACV Detox Gummies, and save it as your contest entry. A separate coordinator chat (Claude Opus) runs the contest: it gets the other entry written, builds the blind review page, takes Dan's picks and stitches the winners. You do none of that.

## What Dan decided
- **Fire this only after Dan approves the outline** (`Docs/ALL_AMERICAN_GREENS_UPSELL3_OUTLINE_20261203.md`). If he changed it, the coordinator rebuilds the brief first.
- Dan (2026-12-03): write it "in a similar style as the electro creatine upsell" in the Great Again T funnel, same bundle structure, and present the gummies as complementary to All American Greens: digestion, detox, "the same benefits that you already bought with All American Greens, but better."
- Name: ACV Detox Gummies (Dan's). Ships in the same box as the greens. Same full-year guarantee.
- Two entrants only: Fable (High) and Neon (High). Blind, section by section.

## Read these, in this order
Everything is already on this Mac. All paths are inside `/Users/danrrose/Projects/Claude/Projects/Abs By AI/`.
1. `Contest/copy-contest-aag-upsell-3-20261203/packets/CONTESTANT-BRIEF.md` (the whole brief: locked decisions, rules, the 12 sections, your checks). The other writer gets this same file and nothing more.
2. `Contest/copy-contest-aag-upsell-3-20261203/packets/gat-upsell-3-reference.txt` (the model script)
3. `Contest/copy-contest-aag-upsell-3-20261203/packets/aag-vsl-reference.txt` (the video the buyer just watched)
4. `.claude/skills/dan-copywriting/SKILL.md` (voice rules; the section "Upsell scripts: act as the winner")
5. `.claude/skills/copy-contest/references/contestant-learning.md` (read the Upsell 1 and Upsell 2 entries for what Neon won and lost. Apply them here.)
6. `Docs/memory/all-american-greens-audience-framing.md`

## Write
- One file: `Contest/copy-contest-aag-upsell-3-20261203/entries/neon.json`, matching `entries/_template.json`, with `"contestant": "neon"`, `"round": 1` and `sec-01` through `sec-12`.
- Total spoken length 1,300 to 1,600 words.

## Hard limits
- Do NOT open or read any file in `entries/` except `_template.json`. If `fable.json` is there, leave it closed.
- Do NOT call the Claude CLI, Codex or any other model. Do NOT build a review page, stitch, or make a Google Doc.
- Do NOT put the model name in the entry's `spoken` or `notes` text.
- Do NOT commit or push the `Contest/` folder (it stays local).

## Done looks like
`entries/neon.json` exists, parses, holds all 12 sections, and passes `check_entry.py` (word count, banned words, early-reveal check, voice check). Then tell Dan in one line that the Neon entry is ready, with the word count, and stop.

## Starter prompt
```text
Name this chat "GREENS UPSELL 3 - NEON".
This is a copy contest. You are the Neon contestant in a blind two-writer contest for All American Greens Upsell 3 (ACV Detox Gummies). Follow Handoffs/handoff-20261203-aag-upsell-3-copy-contest-neon.md. Read Contest/copy-contest-aag-upsell-3-20261203/packets/CONTESTANT-BRIEF.md and the files it lists. Do NOT open any file in entries/ except _template.json. Write your complete 12-section entry to Contest/copy-contest-aag-upsell-3-20261203/entries/neon.json, run the brief's checks, then tell me it is ready. Do not build a review page, do not stitch, do not call the Claude CLI.
```

**Model and effort:** Gemini 4 Neon, High.

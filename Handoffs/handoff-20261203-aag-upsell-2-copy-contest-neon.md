# Handoff: All American Greens Upsell 2 (Eternal Burn AM + PM) copy contest, Neon entry

**Date:** 2026-12-03
**For:** Gemini 4 Neon, High effort, in the official Antigravity app. Dan starts this session himself.
**This is a contest.** Name this chat `GREENS UPSELL 2 - NEON` at the start.
**Business goal:** more revenue per order in the All American Greens funnel for the January 2027 launch.

## Your job, and only this
You are one of two blind writers. Write the complete 12-section script for the second upsell in the All American Greens funnel, Eternal Burn AM + PM, and save it as your contest entry. A separate coordinator chat (Claude Opus) runs the contest: it gets the other entry written, builds the blind review page, takes Dan's picks and stitches the winners. You do none of that.

## What Dan decided
- Dan approved the outline on 2026-12-03 ("the outline is looking good"). It is locked.
- Pitch Eternal Burn the same way as the Great Again T funnel's Eternal Burn upsell. Same product, same benefits. The one change: it now completes All American Greens, the product the buyer just bought.
- Two entrants only: Fable (High) and Neon (High). Blind, section by section.

## Read these, in this order
Everything is already on this Mac. All paths are inside `/Users/danrrose/Projects/Claude/Projects/Abs By AI/`.
1. `Contest/copy-contest-aag-upsell-2-20261203/packets/CONTESTANT-BRIEF.md` (the whole brief: locked decisions, rules, the 12 sections, your four checks). The other writer gets this same file and nothing more.
2. `Contest/copy-contest-aag-upsell-2-20261203/packets/gat-upsell-2-reference.txt` (the model script)
3. `Contest/copy-contest-aag-upsell-2-20261203/packets/aag-vsl-reference.txt` (the video the buyer just watched)
4. `.claude/skills/dan-copywriting/SKILL.md` (voice rules; the section "Upsell scripts: act as the winner")
5. `.claude/skills/copy-contest/references/contestant-learning.md` (the December 2 entry lists exactly why Neon lost six sections in Upsell 1: fused sentences, dropped signposts, stiff shorthand. Fix those here.)
6. `Docs/memory/all-american-greens-audience-framing.md`

## Write
- One file: `Contest/copy-contest-aag-upsell-2-20261203/entries/neon.json`, matching `entries/_template.json`, with `"contestant": "neon"`, `"round": 1` and `sec-01` through `sec-12`.
- Total spoken length 1,850 to 2,150 words.

## Hard limits
- Do NOT open or read any file in `entries/` except `_template.json`. If `fable.json` is there, leave it closed.
- Do NOT call the Claude CLI, Codex or any other model. Do NOT build a review page, stitch, or make a Google Doc.
- Do NOT put the model name in the entry's `spoken` or `notes` text.
- Do NOT commit or push the `Contest/` folder (it stays local).

## Done looks like
`entries/neon.json` exists, parses, holds all 12 sections, and passes the four checks at the end of the brief (voice check with `--hard`, the banned-word search, the word count, the JSON check). Then tell Dan in one line that the Neon entry is ready, with the word count, and stop.

## Starter prompt
```text
Name this chat "GREENS UPSELL 2 - NEON".
This is a copy contest. You are the Neon contestant in a blind two-writer contest for All American Greens Upsell 2 (Eternal Burn AM + PM). Follow Handoffs/handoff-20261203-aag-upsell-2-copy-contest-neon.md. Read Contest/copy-contest-aag-upsell-2-20261203/packets/CONTESTANT-BRIEF.md and the files it lists. Do NOT open any file in entries/ except _template.json. Write your complete 12-section entry to Contest/copy-contest-aag-upsell-2-20261203/entries/neon.json, run the brief's four checks, then tell me it is ready. Do not build a review page, do not stitch, do not call the Claude CLI.
```

**Model and effort:** Gemini 4 Neon, High.

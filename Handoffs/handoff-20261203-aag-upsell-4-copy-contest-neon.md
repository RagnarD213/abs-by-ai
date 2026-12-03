# Handoff: All American Greens Upsell 4 (Abs By AI) copy contest, Neon entry

**Date:** 2026-12-03
**For:** Gemini 4 Neon, High effort, in the official Antigravity app. Dan starts this session himself.
**This is a contest.** Name this chat `GREENS UPSELL 4 - NEON` at the start.
**Category:** sales copy for a checkout upsell video (website video, not an ad, not organic).
**Business goal:** more revenue per order in the All American Greens funnel for the January 2027 launch.

## Your job, and only this
You are one of two blind writers. Write the complete 10-section script for the fourth and last upsell in the All American Greens funnel, the Abs By AI app, and save it as your contest entry. A separate coordinator chat (Claude Opus) runs the contest: it gets the other entry written, builds the blind review page, takes Dan's picks and stitches the winners. You do none of that.

## What Dan decided (2026-12-03)
- The outline is approved: "Okay, the outline is approved. Let's proceed to the contest."
- The pitch: present Abs By AI "as complementary to All American Greens, just like we did the Great Again Tea Abs By AI upsell. I want to sell them again on the benefits they already bought and talk about how following the right eating plan and workout program will: assist with detoxification, make it faster to lose belly fat, make them look more attractive, give them more energy, give them all the benefits that we previously promised them, but better than just doing it without a workout program and eating plan."
- He wants two clearly different entries: "broad and general enough where we don't get two identical entries." The outline gives you jobs, not sentences. Where a section's Notes say "Writer decides", that choice is yours, and it is where your entry should differ from the other one.
- Two entrants only: Fable (High) and Neon (High). Each writes the whole entry in one assigned selling style. Yours is in your own style file. Do not tell Dan or anyone else which style you have; he is judging blind and will learn it after his picks.

## Read these, in this order
Everything is already on this Mac. All paths are inside `/Users/danrrose/Projects/Claude/Projects/Abs By AI/`.
1. `Contest/copy-contest-aag-upsell-4-20261203/packets/CONTESTANT-BRIEF.md` (the whole brief: rules, the rules for this script, the 10 sections as jobs, your check command). The other writer gets this same file.
2. `Contest/copy-contest-aag-upsell-4-20261203/packets/STYLE-neon.md` (your style, and the style guide and transcripts it names). Yours only.
3. `Contest/copy-contest-aag-upsell-4-20261203/packets/model-reference.txt` (Great Again T Upsell 4, the model: beats and pacing, not sentences)
4. `Contest/copy-contest-aag-upsell-4-20261203/packets/aag-vsl-reference.txt` (the sales video the buyer just watched)
5. `.claude/skills/dan-copywriting/SKILL.md` (Dan's voice rules; the section "Upsell scripts: act as the winner")
6. `.claude/skills/copy-contest/references/contestant-learning.md` (read the Upsell 1 and Upsell 2 entries for what Neon won and lost, and apply them)
7. `Docs/memory/all-american-greens-audience-framing.md`

## Write
- One file: `Contest/copy-contest-aag-upsell-4-20261203/entries/neon.json`, shaped like `entries/_template.json`, with `"contestant": "neon"`, `"round": 1` and `sec-01` through `sec-10`.
- Sections 8 and 9 are fixed text with one open slot each: return the whole section, every fixed line word for word, with the `[[OPEN: ...]]` marker replaced by your own copy.
- Total spoken length 950 to 1,300 words. Each section has its own range in the brief.
- Study links, fact flags and questions for Dan go in `notes`, never in `spoken`.

## Hard limits
- Do NOT open or read any file in `entries/` except `_template.json`. If `fable.json` is there, leave it closed.
- Do NOT open `STYLE-fable.md` or `START-fable.md`.
- Do NOT call the Claude CLI, Codex or any other model. Do NOT build a review page, stitch, or make a Google Doc.
- Do NOT put the model name or the style name in the entry's `spoken` or `notes` text, or in your reply to Dan.
- Do NOT commit or push the `Contest/` folder (it stays local).

## Done looks like
`entries/neon.json` exists, parses, holds all 10 sections, and this command prints PASS:
```bash
python3 .claude/skills/copy-contest/scripts/contest_check.py entry --dir "Contest/copy-contest-aag-upsell-4-20261203" --file "Contest/copy-contest-aag-upsell-4-20261203/entries/neon.json"
```
Then tell Dan in one line that the Neon entry is ready, with the total spoken word count and the check result, and stop.

## Starter prompt
```text
Name this chat "GREENS UPSELL 4 - NEON".
This is a copy contest. You are the neon writer in a blind two-writer contest for All American Greens Upsell 4 (Abs By AI). Follow Handoffs/handoff-20261203-aag-upsell-4-copy-contest-neon.md. Read Contest/copy-contest-aag-upsell-4-20261203/packets/CONTESTANT-BRIEF.md, your style file Contest/copy-contest-aag-upsell-4-20261203/packets/STYLE-neon.md, and everything they list. Never open any file in Contest/copy-contest-aag-upsell-4-20261203/entries/ except _template.json, and never open another writer's STYLE or START file. Write your complete 10-section entry to Contest/copy-contest-aag-upsell-4-20261203/entries/neon.json with "contestant": "neon" and "round": 1. Run the contest_check.py command in the brief and fix every failure. Then tell me only: done, total spoken words, check result. Do not tell me your style. Do not build a review page, do not stitch, do not call the Claude CLI.
```

**Model and effort:** Gemini 4 Neon, High.

# Handoff: All American Greens Upsell 3 (ACV Detox Gummies) copy contest, coordinator

**Date:** 2026-12-03
**For:** Claude Code, Opus 5.5, High effort. Dan starts this session himself.
**This is a contest.** Name this chat `GREENS UPSELL 3 - COORDINATOR` at the start (`set_session_title("self", ...)`).
**Business goal:** more revenue per order in the All American Greens funnel for the January 2027 launch.

## Objective
Run a blind, section by section `/copy-contest` for the third upsell in the All American Greens funnel, ACV Detox Gummies, with exactly two entrants:

1. **Fable, High effort.** You (Opus) call a Fable subagent to write it. You do not write an entry yourself.
2. **Neon, High effort.** Dan starts Gemini in the official Antigravity app with its own handoff. It writes `entries/neon.json` on this Mac.

You run everything else: check both entries, build and serve the blind review page, stop for Dan's picks, stitch the winners into one Google Doc, tell Dan who wrote each section, and log the lessons.

## Before anything else: is the outline approved?
**Dan had not approved the outline when this handoff was written.** Ask him in one line, or read his words in the starter prompt. If he approved it as is, go. If he gave changes: edit `Docs/ALL_AMERICAN_GREENS_UPSELL3_OUTLINE_20261203.md`, then update `packets/sections.json`, `contest.json` and `packets/CONTESTANT-BRIEF.md` to match (the 12 section blocks in the brief are copied from the outline; the locked decisions and the price lines repeat the outline's decisions) before any writer starts.

## What Dan said (2026-12-03)
- "The third upsell in our All American Greens funnel: the apple cider vinegar gummies. I've tried these, and they taste pretty good."
- "I want to keep that same bundle structure where people are heavily incentivized to get a bundle. I want to make it seem like it's complementary and follow a very similar structure to the electro creatine upsell."
- "Present this as complementary because it will help you with digestion, help you with detoxification, and essentially give you the same benefits that you already bought with All American Greens, but better."
- Name: "ACV Detox Gummies". "The gummies will ship in the same box as the GREENS." "Same full-year guarantee."
- His own use: "You take them by just eating two gummies. I've only taken them once." On benefits: "You can say, 'I have experienced these benefits because I've been taking apple cider vinegar, just not in this form.'"
- Prices: Dan did not answer the price question. Claude's default is in the outline and brief: normally $49, one $39, three $89, six $149. If Dan names other prices, change them in the outline, the brief (locked decision 1 and sec-10) and `sections.json`.
- Writers: Dan did not name them for this contest. Default is the same as Upsell 2: Fable High and Neon High, Opus coordinating.

## Current state (already done, do not redo)
The contest folder is built and initialized: `Contest/copy-contest-aag-upsell-3-20261203/` (local only, not in git).

| File | What it is |
|---|---|
| `contest.json` | 12 sections, contestants `fable` and `neon`, placeholder intro |
| `packets/CONTESTANT-BRIEF.md` | The one brief both writers get: product facts from the label, 10 locked decisions, the three allowed studies, rules, the 12 sections, self-checks |
| `check_entry.py` | One command per entry: word counts, banned words, early-reveal check (sections 1 to 4 must not say vinegar, ACV or gummies), voice check |
| `packets/gat-upsell-3-reference.txt` | Great Again T Upsell 3 (Electro Creatine), the model script, taken from the captions of the filmed Round 5 master |
| `packets/aag-vsl-reference.txt` | All American Greens VSL (from Doc `1ou_totUDpxO4OIijJZfjtDGxpiEIfpHvxBQuSdpexNg`, read 2026-12-03) |
| `packets/sections.json`, `packets/intro.txt` | Inputs used by `init_contest.py` |
| `packets/NEON-START-HERE.md` | Neon's starter prompt (same as in its handoff) |
| `entries/_template.json` | Entry shape |

Not started: no entries, no review page, no decisions, no stitched script, no Google Doc.

Outline: `Docs/ALL_AMERICAN_GREENS_UPSELL3_OUTLINE_20261203.md` (no Google Doc copy). Neon's handoff: `Handoffs/handoff-20261203-aag-upsell-3-copy-contest-neon.md`.

## Decisions already made (do not re-open unless Dan does)
All ten are spelled out in `packets/CONTESTANT-BRIEF.md`. In short: prices $39 / $89 / $149, normally $49; the link to the greens is the gut (absorb more, clear more); the mystery holds until the reveal in sec-05; the villain is the liquid shot, never sugary gummies (ours has 4 g of sugar a serving); Dan takes apple cider vinegar himself, no length of time stated; no "exact dose used in the studies"; beet and pomegranate named once with no claim; "add it to your box" stays word for word; no men-only wording; no gym beats. Only three studies are allowed (Ostman 2005, Kondo 2009, Hadi 2021). The retracted 2024 Lebanese study is out.

## Steps

### 1. Read first
`.claude/skills/copy-contest/SKILL.md`, `.claude/skills/copy-contest/references/contestant-learning.md`, `packets/CONTESTANT-BRIEF.md`, and memories `copy-contest-blind-review-ui`, `aag-upsell-1-copy-contest-lessons`, `all-american-greens-audience-framing`.

### 2. Fable entry (subagent)
Call the Agent tool once: `subagent_type: "general-purpose"` (not a fork, a fork ignores the model), `model: "fable"`, `effort: "high"` (Dan asked for high by name). Give it only this brief, in your own words:

> You are the Fable contestant in a blind two-writer copy contest for All American Greens Upsell 3 (ACV Detox Gummies). Working folder: `/Users/danrrose/Projects/Claude/Projects/Abs By AI`. Read `Contest/copy-contest-aag-upsell-3-20261203/packets/CONTESTANT-BRIEF.md` and every file it lists under "Required reading". Do NOT open or read any file in `Contest/copy-contest-aag-upsell-3-20261203/entries/` except `_template.json`. Write your complete 12-section entry to `Contest/copy-contest-aag-upsell-3-20261203/entries/fable.json` with `"contestant": "fable"`, `"round": 1`. Run the brief's checks and fix any failure. Report only: done, total spoken word count, and the check results. Do not paste the script back.

Do not add coaching, your own opinions on the copy, or anything Neon does not also get. Both writers must have the same information.

### 3. Neon entry (Dan launches it)
Never call `agy`, the `gemini` CLI or any Antigravity bridge. If `entries/neon.json` is not there when Fable finishes, tell Dan in one line that the Fable entry is in and the page will build as soon as Neon's is saved, give him the Neon starter prompt again (below), and stop. Carry on when he says Neon is done or the file appears.

### 4. Check both entries (same checks for both)
For each of `fable.json` and `neon.json`: parses as UTF-8 JSON, has `sec-01` to `sec-12`; then run `python3 Contest/copy-contest-aag-upsell-3-20261203/check_entry.py <entry>`: voice check passes, banned-word search and early-reveal check return nothing, total spoken words 1,300 to 1,600. If one fails, send only the failing section back to that same writer (Fable: a new Fable subagent with the same blindness rule; Neon: a one-line note for Dan to paste into the Neon chat). Never fix a contestant's copy yourself and never show one writer the other's text.

### 5. Build and serve the blind review page
```bash
python3 .claude/skills/copy-contest/scripts/build_review.py --dir "Contest/copy-contest-aag-upsell-3-20261203" --round 1 --allow-partial
```
The stock page does not yet meet Dan's review standard. Bring `review-r1/index.html` up to the Upsell 2 page (`Contest/copy-contest-aag-upsell-2-20261203/build_dark_review.py` built the Upsell 2 page: reuse it):
- white text on a black background;
- each section shows its name with Entry A and Entry B side by side (stacked on a narrow pane; test at 800 and 1150 px);
- inline word-difference highlights with an on/off toggle;
- a blind "What's Different (what to look for)" box under each section;
- "identical" (100%) and "nearly identical" (85% or more) badges. Expect a few in the offer, guarantee and close, which are word for word from the model;
- a "No preference" button on every section, plus pick and "None of these, revise all" with a notes box;
- the placeholder intro box hidden, so the page opens on section 1;
- writer `notes` hidden, and no model names or per-writer word counts anywhere in the HTML, JS, file names, your progress steps or chat.

Serve it with `python3 .claude/skills/_shared/review_server.py <FREE_PORT> "Contest/copy-contest-aag-upsell-3-20261203/review-r1"` (check the port is free first; many 98xx to 104xx ports are in use). Open it yourself in the browser pane, confirm it loads and a pick saves, then give Dan the `http://127.0.0.1:<PORT>/` link and stop for his picks.

### 6. After Dan's picks
- Save his export as `decisions-r1.json`. Resolve each "No preference" to one entry (alternate between writers, or longer match to the model) in `decisions-r1-resolved.json`, as Upsell 1 did, because `stitch.py` only knows picked and revise_all.
- Any `revise_all` section: run a Round 2 on only those sections with both writers, Dan's notes word for word, same blindness.
- When all 12 have a winner:
```bash
python3 .claude/skills/copy-contest/scripts/stitch.py --dir "Contest/copy-contest-aag-upsell-3-20261203" --round 1 --decisions "Contest/copy-contest-aag-upsell-3-20261203/decisions-r1-resolved.json"
```
- Strip the one-line placeholder intro from the stitched files. Re-run the voice check and banned-word search on `stitched/vsl-spoken-only.txt`. Read the joins between sections by different writers; show Dan any join that needs a word changed rather than changing it silently.
- Create the Google Doc "All American Greens Upsell 3 Script: ACV Detox Gummies, stitched draft". In Claude there is no `gdocs` CLI: build clean HTML from the stitched markdown and use the Drive connector's `create_file` (text/html), then `share_file` anyone with the link, viewer. Put the offer line at the top (one bottle $39, three $89, six $149; regular $49 a bottle) and the "Facts to confirm before filming" from the outline at the bottom. Read the Doc back to confirm it is populated.
- Tell Dan who wrote each section: a 12-row table (section, winning label, writer, words) and the tally.
- Log the result: add a dated entry to `.claude/skills/copy-contest/references/contestant-learning.md` (what won, why the other lost, per writer) and a memory entry, run `scripts/sync-memory-to-repo.sh`, and push those shared files with `scripts/git/safe-push.sh`. Mark this handoff and the Neon one executed in `Handoffs/README.md`.
- Polish (`/copy-edit`) comes after Dan has read the stitched Doc. Do not start it in the same turn as the reveal.

## Things to avoid
- Do not write an entry yourself, and do not edit either entry's wording.
- Do not call `agy`, `gemini` or any Google subscription bridge. Do not start the Antigravity session for Dan.
- Do not reveal which entry is which before Dan's picks are in.
- Do not commit or push the `Contest/` folder.
- No em dashes in the script, the review page copy or the Google Doc.
- The outline's open facts (how long Dan has taken apple cider vinegar, "GMP certified" versus Rocktomic's "GMP-compliant", the Hippocrates line, button wording) stay flagged in the Doc; do not guess them into the script.

## Starter prompts

**Coordinator (new Claude Code chat, Opus 5.5, High):**
```text
Name this chat "GREENS UPSELL 3 - COORDINATOR". Run Handoffs/handoff-20261203-aag-upsell-3-copy-contest-coordinator.md with /copy-contest. I approved the outline. This is a two-writer blind copy contest for All American Greens Upsell 3 (ACV Detox Gummies): Fable high effort and Neon high effort. The contest folder and the shared brief are already built. Call a Fable subagent at high effort to write the Fable entry. I am starting Neon myself in Antigravity. When both entries are in, check them, build the blind side by side review page and give me the link. After my picks, stitch the winners into one Google Doc and tell me who wrote each section.
```

**Neon (new Antigravity chat, Gemini 4 Neon, High):**
```text
Name this chat "GREENS UPSELL 3 - NEON".
This is a copy contest. You are the Neon contestant in a blind two-writer contest for All American Greens Upsell 3 (ACV Detox Gummies). Follow Handoffs/handoff-20261203-aag-upsell-3-copy-contest-neon.md. Read Contest/copy-contest-aag-upsell-3-20261203/packets/CONTESTANT-BRIEF.md and the files it lists. Do NOT open any file in entries/ except _template.json. Write your complete 12-section entry to Contest/copy-contest-aag-upsell-3-20261203/entries/neon.json, run the brief's checks, then tell me it is ready. Do not build a review page, do not stitch, do not call the Claude CLI.
```

## Model and effort
| Session | Model | Effort |
|---|---|---|
| Coordinator | Claude Opus 5.5 | High |
| Fable entry (subagent of the coordinator) | Claude Fable 5.2 | High |
| Neon entry (Dan starts it in Antigravity) | Gemini 4 Neon | High |

If Claude usage is tight: keep the Fable subagent (one script of about 1,450 words is small). The coordinator could drop to Sonnet 5 for the page build, but Dan chose Opus, so stay on Opus unless he says otherwise.

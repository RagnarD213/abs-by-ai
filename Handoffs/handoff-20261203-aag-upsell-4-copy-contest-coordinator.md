# Handoff: All American Greens Upsell 4 (Abs By AI) copy contest, coordinator

**Date:** 2026-12-03
**For:** Claude Code, Opus 5.5, High effort. Dan starts this session himself.
**This is a contest.** Name this chat `GREENS UPSELL 4 - COORDINATOR` at the start (`set_session_title("self", ...)`).
**Category:** sales copy for a checkout upsell video (website video, not an ad, not organic).
**Business goal:** more revenue per order in the All American Greens funnel for the January 2027 launch.

## Objective
Run a blind, section by section `/copy-contest` for the fourth and last upsell in the All American Greens funnel, the Abs By AI app, with exactly two entrants:

1. **Fable, High effort.** You (Opus) call a Fable subagent to write it. You do not write an entry yourself.
2. **Neon, High effort.** Dan starts Gemini 4 Neon in the official Antigravity app with its own handoff. It writes `entries/neon.json` on this Mac.

You run everything else: check both entries, build and serve the blind review page, stop for Dan's picks, stitch the winners into one Google Doc, check the joins, tell Dan who wrote each section in which style, and log the lessons.

## What Dan said (2026-12-03)
- The brief: "I want to outline the fourth upsell for All American Greens Abs By AI. I want to present this as complementary to All American Greens, just like we did the Great Again Tea Abs By AI upsell. I want to sell them again on the benefits they already bought and talk about how following the right eating plan and workout program will: assist with detoxification, make it faster to lose belly fat, make them look more attractive, give them more energy, give them all the benefits that we previously promised them, but better than just doing it without a workout program and eating plan."
- On the outline: "Make the outline broad and general enough where we don't get two identical entries in the copy contest we're about to do."
- Approval: "Okay, the outline is approved. Let's proceed to the contest." "Entrant 1 is Fable. Entrant 2 is Gemini Neon." "Use high effort for Fable and Neon."
- Styles: "I also want to have one write in Testo Green style and one write in V Shred style." "Look at the Greens Upsell 3 coordination task and see which model uses which style. Reverse it for this one so that we have a test of each model with each style."

## Styles (done, keep blind)
The Upsell 3 pairing was read from that contest's own records (`contest.json`, both `STYLE-<writer>.md` files and `style-rotation.json`, all three agree) and reversed for this contest. The pairing is in `contest.json` (`styles`) and in `packets/STYLE-fable.md` and `packets/STYLE-neon.md`. **Dan does not know which model had which style in Upsell 3 or here. Do not say or write the pairing in chat, in progress steps, on the review page or in any file name until the reveal after his picks.**

## Current state (already done, do not redo)
The outline is approved: `Docs/ALL_AMERICAN_GREENS_UPSELL4_OUTLINE_20261203.md`, Google Doc `18i5Rdejg8ucdlxY2SgiqnzyirozyTxEx3xhFxt0dg3k`.

The contest folder is built and initialized with `init_contest.py`: `Contest/copy-contest-aag-upsell-4-20261203/` (local only, never in git).

| File | What it is |
|---|---|
| `contest.json` | 10 sections in 4 blocks (8 open, 2 slots), writers `fable` and `neon`, private styles, word range 950 to 1,300, banned patterns |
| `packets/CONTESTANT-BRIEF.md` | The one brief both writers get: rules, the rules for this script, required reading, the 10 sections as jobs with facts, hand-offs and lengths |
| `packets/STYLE-fable.md`, `packets/STYLE-neon.md` | One per writer. A writer never sees the other's |
| `packets/START-fable.md`, `packets/START-neon.md` | Starter prompts |
| `packets/model-reference.txt` | Great Again T Upsell 4 (Abs By AI), from the captions of the approved R4 film. Beats and pacing only |
| `packets/aag-vsl-reference.txt` | The All American Greens sales video the buyer just watched |
| `sections.json`, `banned.json` | Inputs used by `init_contest.py` |
| `entries/_template.json` | Entry shape |

The entry checker was tested on this folder with a throwaway entry and passes the fixed price and guarantee text. Not started: no entries, no review page, no decisions, no stitched script, no script Doc.

## Decisions already made (do not re-open unless Dan does)
- **Structure:** same ten beats in the same order as Great Again T Upsell 4. Only the price (sec-08) and the guarantee (sec-09) carry fixed text, each with one open slot. The other eight sections are open and written as jobs.
- **The angle:** how you train, eat and sleep decides how much you get out of every scoop. The greens put the good stuff in; the body does the clearing (liver, gut, sweat, overnight repair); the app is the plan for all three.
- **Offer (Claude's default, same as the Great Again T funnel; Dan approved the outline without changing it):** lifetime access for one payment of $67 against $19.99 a month. Full-year money-back guarantee.
- The greens are never run down. No other upsell product is named. No gendered wording and no testosterone. No workout length promised. Nothing takes back the sales video's "you don't have to live in the gym or starve yourself."
- Section 4 has a pool of seven proofs; each writer uses two or three.

## Steps

### 1. Read first
`.claude/skills/copy-contest/SKILL.md`, `.claude/skills/copy-contest/references/contestant-learning.md`, `packets/CONTESTANT-BRIEF.md`, and memories `copy-contest-two-styles-process`, `copy-contest-blind-review-ui`, `aag-upsell-2-copy-contest-lessons`, `all-american-greens-audience-framing`.

### 2. Fable entry (subagent)
Call the Agent tool once: `subagent_type: "general-purpose"` (not a fork, a fork ignores the model), `model: "fable"`, `effort: "high"` (Dan asked for high by name). Give it only this, in your own words:

> You are the fable writer in a blind two-writer copy contest for All American Greens Upsell 4 (Abs By AI). Working folder: `/Users/danrrose/Projects/Claude/Projects/Abs By AI`. Read `Contest/copy-contest-aag-upsell-4-20261203/packets/CONTESTANT-BRIEF.md`, your style file `Contest/copy-contest-aag-upsell-4-20261203/packets/STYLE-fable.md`, and everything they list. Never open any file in `Contest/copy-contest-aag-upsell-4-20261203/entries/` except `_template.json`, and never open `STYLE-neon.md` or `START-neon.md`. Write your complete entry to `Contest/copy-contest-aag-upsell-4-20261203/entries/fable.json` with `"contestant": "fable"` and `"round": 1`. Run the `contest_check.py` command in the brief and fix every failure. Report only: done, total spoken words, check result. Do not paste the script back.

Do not add coaching, your own view of the copy, or anything Neon does not also get.

### 3. Neon entry (Dan launches it)
Never call `agy`, the `gemini` CLI or any Antigravity bridge. If `entries/neon.json` is not there when Fable finishes, tell Dan in one line that one entry is in and the page will build as soon as the other is saved, give him the Neon starter prompt again (below), and stop. Carry on when he says Neon is done or the file appears.

### 4. Check both entries (same command for both)
```bash
python3 .claude/skills/copy-contest/scripts/contest_check.py entry --dir "Contest/copy-contest-aag-upsell-4-20261203" --file "Contest/copy-contest-aag-upsell-4-20261203/entries/fable.json"
python3 .claude/skills/copy-contest/scripts/contest_check.py entry --dir "Contest/copy-contest-aag-upsell-4-20261203" --file "Contest/copy-contest-aag-upsell-4-20261203/entries/neon.json"
```
Also read each entry once against the "Rules for this script" block in the brief (greens never run down, no other product, two or three studies in sec-04 and only from the pool, all seven features in sec-06, no workout length). If an entry fails, send only the failing section back to that same writer (Fable: a new Fable subagent with the same blindness rule and its style file; Neon: a one-line note for Dan to paste into the Neon chat). Never fix a writer's copy yourself and never show one writer the other's text.

### 5. Build, gate and serve the blind review page
```bash
python3 .claude/skills/copy-contest/scripts/build_review.py --dir "Contest/copy-contest-aag-upsell-4-20261203" --round 1
python3 .claude/skills/copy-contest/scripts/contest_check.py diffs --dir "Contest/copy-contest-aag-upsell-4-20261203" --round 1
```
- **Near-identical gate:** if three or more contested sections are 85% alike or differ by 8 or fewer words (sec-08 and sec-09 will be close by design, since only one slot is open in each; do not count those two), send those sections back before Dan sees the page, as the skill describes.
- Write blind "What's Different" notes to `diff-notes-r1.json` using only Entry A and Entry B, then run `build_review.py` again (the blind key is reused).
- Serve with `python3 .claude/skills/_shared/review_server.py <FREE_PORT> "Contest/copy-contest-aag-upsell-4-20261203/review-r1"` (check the port with `lsof` first). Open it in the browser pane at 800 and 1150 px, confirm it loads, that "Pick Entry A for this whole block" works and that a pick saves. No writer, model or style name anywhere in the HTML, your steps or chat.
- Give Dan the `http://127.0.0.1:<PORT>/` link and stop for his picks.

### 6. After Dan's picks
- Save his export as `decisions-r1.json`. Apply any mix he asks for as `coordinator_edits`. Any `revise_all` section goes to a Round 2 with both writers, his notes word for word, same blindness.
- Stitch:
```bash
python3 .claude/skills/copy-contest/scripts/stitch.py --dir "Contest/copy-contest-aag-upsell-4-20261203" --round 1 --decisions "Contest/copy-contest-aag-upsell-4-20261203/decisions-r1.json"
```
- Read every join in `stitched/joins.md` aloud. Show Dan any join that needs a word changed as a suggestion; never change it silently. Re-run the voice check and banned-pattern search on `stitched/vsl-spoken-only.txt`.
- Create the Google Doc "All American Greens Upsell 4 Script: Abs By AI, stitched draft" (clean HTML, Drive connector `create_file` as text/html, `share_file` anyone with the link as reader, then read it back). Offer line at the top. At the bottom, "Facts to confirm before filming" from the outline: the $67 price for the greens funnel, the button wording (the script assumes "Accept Offer"), whether the meal plans steer toward vegetables, the two study caveats (P1 small study; P4's percentages come from the university's release), and that the fixed price text came from the film's captions.
- **Reveal:** a 10-row table (section, winner, writer, style, words), the tally (ties and identical sections are not wins), each writer's share of the final script, and one line on how each model did in each style across Upsell 3 and Upsell 4, since Dan set this contest up as that test.
- Write `FEEDBACK-r1.md`, send it to the Fable subagent and give Dan a one-paragraph note for the Neon chat. Add a dated entry to `.claude/skills/copy-contest/references/contestant-learning.md` and a memory entry, run `scripts/sync-memory-to-repo.sh`, push the shared files with `scripts/git/safe-push.sh`. Mark this handoff and the Neon one executed in `Handoffs/README.md`.
- `/copy-edit` comes after Dan has read the stitched Doc. Do not start it in the same turn as the reveal.

## Things to avoid
- Do not write an entry yourself, and do not edit either entry's wording.
- Do not call `agy`, `gemini` or any Google subscription bridge. Do not start the Antigravity session for Dan.
- Do not reveal which entry is which, or which writer has which style, before Dan's picks are in.
- Do not re-run `init_contest.py` (it would record a second style rotation).
- Do not commit or push the `Contest/` folder.
- No em dashes in the script, the review page copy or the Google Doc.

## Starter prompts

**Coordinator (new Claude Code chat, Opus 5.5, High):**
```text
Name this chat "GREENS UPSELL 4 - COORDINATOR". Run Handoffs/handoff-20261203-aag-upsell-4-copy-contest-coordinator.md with /copy-contest. I approved the outline. This is a two-writer blind copy contest for All American Greens Upsell 4 (Abs By AI): Fable high effort and Neon high effort, each in a different style, reversed from Upsell 3. The contest folder, the shared brief and the style files are already built. Call a Fable subagent at high effort to write the Fable entry. I am starting Neon myself in Antigravity. When both entries are in, check them, build the blind side by side review page and give me the link. Do not tell me which writer has which style until after my picks. After my picks, stitch the winners into one Google Doc and tell me who wrote each section and in which style.
```

**Neon (new Antigravity chat, Gemini 4 Neon, High):**
```text
Name this chat "GREENS UPSELL 4 - NEON".
This is a copy contest. You are the neon writer in a blind two-writer contest for All American Greens Upsell 4 (Abs By AI). Follow Handoffs/handoff-20261203-aag-upsell-4-copy-contest-neon.md. Read Contest/copy-contest-aag-upsell-4-20261203/packets/CONTESTANT-BRIEF.md, your style file Contest/copy-contest-aag-upsell-4-20261203/packets/STYLE-neon.md, and everything they list. Never open any file in Contest/copy-contest-aag-upsell-4-20261203/entries/ except _template.json, and never open another writer's STYLE or START file. Write your complete 10-section entry to Contest/copy-contest-aag-upsell-4-20261203/entries/neon.json with "contestant": "neon" and "round": 1. Run the contest_check.py command in the brief and fix every failure. Then tell me only: done, total spoken words, check result. Do not tell me your style. Do not build a review page, do not stitch, do not call the Claude CLI.
```

## Model and effort
| Session | Model | Effort |
|---|---|---|
| Coordinator | Claude Opus 5.5 | High |
| Fable entry (subagent of the coordinator) | Claude Fable 5.2 | High |
| Neon entry (Dan starts it in Antigravity) | Gemini 4 Neon | High |

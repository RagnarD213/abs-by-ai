---
name: copy-contest
description: "Blind sales-copy comparison for VSLs, upsells and sales letters. Matches “copy contest,” competing versions from a locked outline, picking sections or stitching winners into a Google Doc. Separate from outlines and final polish. Codex is excluded from this work."
---
For Abs By AI, first read `Docs/rules/copy-and-scripts.md`, `Docs/rules/handoffs-and-models.md` from the project root.

## When to use

Run a blind sales-copy contest for VSLs, upsell videos, sales letters, or ads: two writers on two
different models, each assigned a different proven winner's style (TestoGreens, V Shred), writing only the open
parts of Dan's contest-ready outline while locked text stays fixed. Builds the dark side-by-side review page where
Dan picks per block or per section, stitches the winners into one Google Doc, checks every join between writers,
reveals who wrote what and logs the lessons. Use whenever Dan invokes /copy-contest, asks for a copy contest, wants
writers or models to compete on a VSL or upsell script, or wants contest winners stitched. For the outline itself
use /vsl-outline (or the upsell outline step in /dan-copywriting); for final polish use /copy-edit.


# Copy Contest (/copy-contest)

Created 2026-12-01 (All American Greens VSL, Dan: "a substantial improvement"). **Rebuilt 2026-12-03** after Dan saw
4 of 12 sections come back word for word identical and 5 more nearly identical on All American Greens Upsell 2: "I
want to get your advice on how we can improve these copy contests so that we have two more substantially different
entries." The cause: the outline was already finished copy and the brief locked the product text, so both writers
transcribed it. Dan approved the fix the same day: job-style outlines, locked text taken out of the contest, two
models in two different styles swapped every contest, block picking and a join check.

## Dan's opening and offer are fixed

- Use Dan's latest prompt and approved outline as the source. Keep his opening words verbatim and in order, preserve the authored first frame and action, and write only the open beats. If more than his first sentence needs time, carry the rest into the next beat without rewriting it. Style references guide the open copy.
- Carry every promise Dan explicitly asks for into the spoken script and CTA. Keep dictated wording verbatim and keep the promised deliverable exact when he gives a direction in outline form. A delicious green smoothie recipe, the full set of superfoods, specific food swaps, and a personalized detailed detox plan are distinct deliverables. A handoff, style reference, draft VSL, or prototype cannot override them.
- If the funnel lacks something the script promises, record a separate **Build task** with the promised deliverable, where the buyer should receive it, and what is missing. Keep Dan's offer in the draft. For the personalized detox quiz, a shared detailed plan can include a first step selected from the viewer's answers. Verify that the destination delivers the promise before launch. Surface any material issue with exact authored wording to Dan separately and change it only with his direction.
- Put these rules and the project-specific opening and promises in every coordinator, writer, and revision handoff. Before sending any writer prompt or giving Dan a paste-ready packet, run the [writer handoff check](references/writer-handoff-check.md) on the exact final text, including any launch additions or revision messages. Compare the resulting drafts with the same source before review. Check placement as well as wording. Keep build notes outside the blind copy.

## The process at a glance

0. **Port or new?** A *port* moves a proven script to a new product (Upsell 2 was Great Again T's Eternal Burn upsell
   moved to the greens funnel): most text is locked, the contest is only on the gaps. A *new* script contests nearly
   everything. Decide first; it sets how much is locked.
1. **Contest-ready outline** from `/vsl-outline` (VSLs) or the upsell outline step in `/dan-copywriting`, written to
   the format in "Outline format" below. Dan approves it.
2. **Set up** with `init_contest.py`: writers, styles (swapped automatically from the last contest), locked text,
   blocks, word range, banned patterns. It writes the shared brief, one STYLE file and one starter prompt per writer.
3. **Check and send the actual writer prompts:** follow the [writer handoff check](references/writer-handoff-check.md) before dispatching any writer or providing paste-ready text. Writers work blind: Claude writers as subagents (Agent tool, `model` set, never a fork); Neon via official `agy -p`; Astra through the Codex CLI. Each runs `contest_check.py entry`.
4. **Coordinator checks** every entry with the same `contest_check.py entry` command, then
   `contest_check.py diffs`. Near-identical gate below.
5. **Build and serve** the review page (`build_review.py`, then `review_server.py`), write blind diff notes,
   rebuild, test in the browser pane at 800 and 1150 px, confirm a pick saves, give Dan the link and stop.
6. **Stitch** Dan's export with `stitch.py`, apply any mix he asked for as `coordinator_edits`, read every join in
   `stitched/joins.md`, create the Google Doc, read it back.
7. **Reveal and learn:** per-section table (section, winner, writer, style, words), the tally, the share of the final
   script; feedback file to both writers; log in `references/contestant-learning.md` and memory.

## Writers and styles (Dan, 2026-12-03)

- **Two writers on two different models**, default **Fable 5.2 High** (Claude subagent) and **Gemini 4 Neon High**
  (official Antigravity CLI). Different models give different word choice and rhythm; neither model has won
  everything (Neon ~70% of the greens VSL, Opus 6 to 3 on Upsell 1, Fable 5 to 3 on Upsell 2).
- **Each writer gets a different style** from `references/styles/` (TestoGreens, V Shred; Healthy Back as a third
  option). A style changes the selling moves, never Dan's voice: his voice rules apply to every style.
- **Swap the pairing every contest** (`init_contest.py` does it from `references/style-rotation.json`) so the
  scorecard separates "which writer" from "which style". After three or four contests, if one model wins more than
  about 70% of the sections Dan actually decided, drop the other model and run that model in both styles.
- **Fallback when Dan is short on time or does not want to launch Neon:** one Claude model writing both styles
  (two subagents, one style each).
- **Not four entries per section.** Two strong, clearly different entries is the right size for Dan's review time.
- Writers never learn each other's style or text. Dan sees only Entry A / Entry B; styles and writers are revealed
  after his picks.

## Outline format (contest-ready)

The outline describes **jobs, not sentences**. Each section in `sections.json`:

| Field | What it holds |
|---|---|
| `block` | Story and problem / Mechanism and proof / Product / Offer and close (or the outline's own groups) |
| `mode` | `open` (writers write it), `slots` (fixed text with `[[OPEN: slot-id \| job]]` gaps), `locked` (coordinator text, not contested) |
| `job` | What the viewer must feel or believe by the end of the section |
| `facts` | The facts, studies, prices and product details allowed |
| `opening` | Dan's exact first spoken lines when this section is a full ad or starts an authored opening (machine-checked at the start of spoken copy) |
| `quoted` | Dan's other exact lines, including verbatim offer wording where supplied (machine-checked) |
| `promises` | The deliverables Dan directed the script to promise, copied into the brief and checked against the spoken offer by the coordinator |
| `handoff_in` / `handoff_out` | What it picks up from and sets up |
| `length` | Spoken word range (about 0.8x to 1.4x the model passage for open sections) |
| `model_ref` | The winner's matching passage and time, for pacing |
| `locked_text` / `model_text` | For locked and slots sections: the final text, and the model passage it came from |

Rules: no section may call back a story or image from a section in another block (Dan picks blocks from different
writers, so the callback breaks; Upsell 4's close lost its payoff this way). Callbacks stay inside a block or point at
the sales video the buyer already saw. Unquoted outline text must not be speakable copy (that is what made Upsell 2's entries identical). Product
copy that must stay word for word is `locked` or `slots`, never an open section with "keep it word for word".

## Near-identical gate (before Dan sees the page)

- Word for word identical sections are settled automatically and collapsed on the page.
- A contested section is near-identical at 85% alike or 8 or fewer differing words. If **three or more** contested
  sections are near-identical, send those sections back before building: a Claude writer gets a new subagent with
  its style restated and "write this section fresh in your style, do not follow the outline's sentence order"; Neon
  gets one complete revision task via official `agy -p`. Otherwise build and let the badge mark them.
- Never fix or merge a writer's copy yourself to create a difference.

## Review page (Dan's standard, 2026-12-02 and 12-03)

`build_review.py` renders `assets/blind-review-dark.html`: white text on black; Entry A and Entry B side by side
(stacked under 760 px); inline word-difference highlights with an on/off toggle; similarity and differing-word
badges; a blind "What's Different (what to look for)" box per section from `diff-notes-rN.json`; Select, "No
preference" and "None of these, revise all" with a notes box per section; **block headers with "Pick Entry A for this
whole block"** (labels are shuffled once per block, so a label is one writer for the whole block); locked and
identical sections collapsed; live stitched preview; Copy/Download decisions JSON. Writer notes, model names, style
names and per-writer totals never reach the HTML (the builder refuses to write the page if a writer name appears).

The blind key is reused on rebuilds so diff notes stay correct; `--reshuffle` draws a new one (then rewrite the
notes). Write diff notes only after the first build, from `contest_check.py diffs`, using Entry A / Entry B.

Serve with `python3 .claude/skills/_shared/review_server.py <FREE_PORT> "<contest>/review-r1"` (many 98xx to 104xx
ports are taken; check with `lsof` first).

## Stitching and joins

- `no_preference` sections are resolved automatically (alternating writers); identical text is credited to neither.
- Dan's mixes ("use B but add A's sentence") go in the decisions file as
  `"coordinator_edits": [{"section": "sec-03", "after": "<exact anchor line>", "insert": "<text>"}]`, then a
  `picked` status for the base entry. To swap a line use `{"section": "sec-04", "replace": "<exact old text>", "with": "<new text>"}`.
  Do this only when Dan asks for it; otherwise run a revision round. If Dan marks "revise all" but his note is a mix
  ("go with B, but change the first sentence to ..."), treat it as a mix, not a Round 2.
- `revise_all` sections produce `round-2-revision-brief.md` with Dan's notes word for word and the locked lines on
  each side; run them with both writers, same blindness, then `build_review.py --round 2`.
- `stitched/joins.md` lists every seam between different writers (identical text is not a seam). Read each aloud;
  show Dan any join that needs a word changed as a suggestion, never change it silently. Style changes should fall
  at block boundaries; a style jump inside a block is worth flagging.
- Re-run the voice check and banned-pattern search on `stitched/vsl-spoken-only.txt`.
- **Google Doc:** in Claude there is no `gdocs` CLI. Build clean HTML (title, offer line at the top, section headings,
  cues in bold gray, study links and "Facts to confirm before filming" at the bottom), upload with the Drive
  connector's `create_file` (`contentMimeType: text/html`, base64 file reference), `share_file` anyone with the link
  as reader, and read it back with `read_file_content`.

## Reveal and learning loop

- Reveal only after Dan's picks: a table of section, winner, writer, style, words; the tally (ties and identical
  sections are not wins); the share of the final script by writer.
- Write `FEEDBACK-rN.md` in the contest folder: what won each section and why, what each writer should do next time.
  Send it to the Claude writer (SendMessage to its agent, ask for a 3-line reply) and use one complete Neon feedback task if needed.
- Add a dated entry to `references/contestant-learning.md` and a memory entry; run `scripts/sync-memory-to-repo.sh`;
  push shared files with `scripts/git/safe-push.sh`. Mark the contest handoffs executed in `Handoffs/README.md`.
- `/copy-edit` comes after Dan has read the stitched Doc, never in the same turn as the reveal.

## Standing safety and orchestration rules (non-negotiable)

- Use the official unmodified `agy -p` on Dan's main subscription for one complete task at a time per Mac (2026-12-11). Stop on any warning, suspension, verification or unusual activity on either Mac and tell Dan. No separate Gemini CLI, gemini.sh, token reuse, proxies, wrappers, tiny-call loops, alternate accounts, paid Gemini API or Vertex. Dan starts interactive handoffs. Codex remains excluded from marketing writing, copy contests and outline contests, including coordination and handoffs.
- **Never start handoffs yourself** (memory `never-start-handoffs-yourself`) unless Dan authorized it in the request.
  Calling a Claude writer subagent from inside the coordinator chat is part of the contest, not a handoff.
- **Contest chat names** (Dan, 2026-12-03): every contest chat is named `<BRIEF DESCRIPTION> - <MODEL>` in caps
  (`VSL COPY - NEON`, `GREENS UPSELL 2 - COORDINATOR`); every starter prompt says so. Never put model or style names
  in blind files, HTML, URLs or chat before the reveal.
- **Voice and claims guardrails for every writer:** `.claude/skills/dan-copywriting/SKILL.md`; no em or en dashes,
  no staccato runs, no insulting the prospect, no hedging, no invented testimonials, sales numbers or offer terms, no
  claims for ingredients not in the product. Study links and fact flags in `notes`, never in `spoken`.
- Keep the `Contest/` folder out of git (private copy, prices, research).

## Folder layout

```text
Contest/copy-contest-<slug>-YYYYMMDD/
  contest.json              kind, contestants, styles (private), word_range, banned_patterns, sections
  entries/<writer>.json     one per writer (+ _template.json); entries-r2/ for revision rounds
  packets/CONTESTANT-BRIEF.md   shared brief
  packets/STYLE-<writer>.md     one per writer, never shown to the other writer
  packets/START-<writer>.md     ready-to-paste starter prompt per writer
  checks/                   spoken-only text from contest_check.py
  blind-key-rN.json         label -> writer per block (hidden)
  diff-notes-rN.json        coordinator's blind "What's Different" notes
  review-rN/index.html      the review page
  decisions-rN.json         Dan's export (+ coordinator_edits when he asks for a mix)
  stitched/                 vsl-unified-draft.md, vsl-spoken-only.txt, joins.md, batch.json, scorecard-hidden.md
  FEEDBACK-rN.md            per-section feedback for both writers
```

Entry JSON: `{"contestant": "neon", "round": 1, "sections": {"sec-01": {"spoken": "...", "notes": ["..."]}}}`,
contested sections only. Cues in caps in square brackets on their own lines inside `spoken`.

## Commands

```bash
# 2. set up (styles swap automatically; --styles fable=vshred,neon=testogreens to choose)
python3 .claude/skills/copy-contest/scripts/init_contest.py --dir "Contest/copy-contest-<slug>-YYYYMMDD" \
  --title "<Product> Upsell 2" --kind port --sections-file sections.json --word-range 1850,2150 \
  --banned-file banned.json --reading "Contest/.../packets/model-reference.txt"
# 4. check an entry, then see the differences
python3 .claude/skills/copy-contest/scripts/contest_check.py entry --dir "<contest>" --file "<contest>/entries/fable.json"
python3 .claude/skills/copy-contest/scripts/contest_check.py diffs --dir "<contest>" --round 1
# 5. build (run again after writing diff-notes-r1.json; the blind key is reused)
python3 .claude/skills/copy-contest/scripts/build_review.py --dir "<contest>" --round 1
# 6. stitch
python3 .claude/skills/copy-contest/scripts/stitch.py --dir "<contest>" --round 1 --decisions "<contest>/decisions-r1.json"
```

## Mixed-passage packets (optional)

When Dan wants to combine passages inside a section rather than pick whole sections, use
`scripts/build_packet_review.py` with `assets/review.html` (see `references/review-packet.md`): whole-entry picks,
appended highlighted excerpts, an editable assembly, autosave and export with a source map. Its JSON schema differs
from the blind page's; do not pass one helper's export to the other's stitcher.

## References

- `references/contestant-learning.md`: every contest's result and lessons (read before writing or briefing).
- `references/styles/`: the style guides and `style-rotation.json`.
- Worked examples: `Contest/copy-contest-aag-upsell-1-20261202/`, `Contest/copy-contest-aag-upsell-2-20261203/`
  (local only).

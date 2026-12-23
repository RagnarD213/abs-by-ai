# Two-video test of the cross-family reviewers

Written 2026-12-11 by Claude (Opus 5.5). **Owner: Codex GPT-6.3 Astra, High effort, M6, main project folder.** Dan starts it **only after** `Handoffs/handoff-20261211-cross-family-review-build.md` is done and pushed.

## Goal

Find out which AI reviewers actually catch the problems Dan catches. Then confirm or adjust the routine and critical review pairs from the rule "Video reviews: cross-family reviewers" in `AGENTS.md`. Dan approved two videos, one long-form and one short.

## Method: run all four reviewers on both videos, then score every combination

Run Opus, Fable, Astra and Neon on both videos, one blind report each. From the same eight reports, score:
- each reviewer alone
- the routine pair the rule assigns
- the critical trio the rule assigns
- all four together

This answers three questions with one set of runs:
- Does the routine pair catch enough?
- What does Fable add on critical videos?
- Does a same-family reviewer add anything?

That last one decides whether the "two other families" rule holds.

## The two videos (old rounds Dan has already noted)

| | Short | Long-form |
|---|---|---|
| Video | DS-51 R1 (dedicated Short) | RO-40 R6 (long-form) |
| Editor | Claude Opus 5.5 high | Codex |
| Routine pair | Astra + Neon | Opus + Neon |
| Critical trio | Fable + Astra + Neon | Fable + Opus + Neon |
| Exact file | rejected R1 preserved in `.claude/skills/_shared/qc_corpus/` (hash there); job folder `/Volumes/Extreme/_edit_work/DS-51/round1` | `/Volumes/SSK SSD/_edit_work/RO-40/r6/review/media` (verified R6 picture + SRT) |
| Reviewer gets | `DS-51-R1-BRIEF.md` (the plan before Dan's notes) | the R6 brief/plan in the job folder (before Dan's notes) |
| Answer key (Dan's notes) | `/Volumes/Extreme/_edit_work/DS-51/round2/dan-decisions.json` + `DS-51-R2-BRIEF.md` | `RO-40-R7-BRIEF.md` (Dan's R6 notes) |

- Use each video's recognizable title in every report and in chat.
- If either file's hash does not match its record, stop and say so.
- If RO-40 R6 turns out to be a poor fit (for example, too few notes from Dan), pick another long-form round that Dan noted in writing and say why.

## Rules

- **Reviewers never see the answer key.** That means no next-round briefs, no `dan-decisions.json`, no editor notes, and no other reviewer's report.
- **Every reviewer gets the same brief and returns the same schema** (`xreview.py run ... --only opus,fable,astra,neon`).
- **Run order:** one agy job at a time. The Claude reviews run one after another. Expect about 1.2M to 1.6M Claude tokens across the four Opus and Fable passes; Dan approved this.
- **Subscriptions only.** No fast or priority tier. Stop on any Antigravity warning.

## Scoring

1. **Split the answer key** into numbered issues. Each issue gets a timestamp and Dan's exact words.
2. **Anonymize the eight reports** as X1 to X8 before scoring.
3. **Score each report against the answer key.** For each of Dan's issues, mark it **caught**, **partly caught** (right moment, wrong cause or fix) or **missed**.
4. **Sort every finding that is not on Dan's list** into one of three groups:
   - **real issue Dan didn't mention** (provable from the file: a measured fault, a broken rule)
   - **false alarm**
   - **unsure**
   Put the unsure ones in a short list for Dan. Do not guess.
5. **Record each reviewer's** wall time, usage, and SHIP / DOES NOT SHIP verdict. Note whether that verdict matched Dan's.
6. **Compute the scores** for each reviewer, the routine pair, the critical trio and all four. Each score shows: issues caught (of Dan's total), real extras, false alarms, and time and usage.

## Deliverable

A short scorecard page that Dan can open on his phone, served with `.claude/skills/_shared/review_server.py`. On it:
- A table of the scores, with reviewer names revealed.
- Each of Dan's issues, with who caught it.
- The unsure extras for Dan to call.
- A recommendation: keep the rule as approved, or change a specific pairing, with the numbers behind it.
- A note that two videos is a small sample. If a decision hinges on one or two issues, say so.

Record the result in memory `cross-family-video-reviews`, run `scripts/sync-memory-to-repo.sh`, and push with `safe-push.sh`. Notify Dan with `notify_review.py`. Remove this handoff from `Handoffs/README.md` OPEN.

## Done means

- All eight reports are filed under each job's `xreview/` test folder.
- The scorecard is live and Dan has the link.
- The recommendation is in chat.
- Nothing in any rule changes until Dan decides.

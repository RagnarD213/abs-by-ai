# Historical video revision analysis

Find the recurring revisions Dan could avoid across CONTENT and AD videos using written feedback only.

December 11, 2026. Dan starts this in a fresh Codex chat on M6. Recommended model is GPT-6.3 Astra, High effort, Standard speed. Work from `/Users/danrrose/Projects/Claude/Projects/Abs By AI`. This is a standalone research or software task. No video production, independent film review, setup, marketing writing or contests.

## Protect the edits on both Macs

Dan said “Also just confirm that these won't require any render slots or local compute. I have a lot of edits going on right now”.

- Zero edit slots, zero render slots. Never join a queue, claim a slot, launch a helper session or change any running job. No work on the M2 or external drives, including checking media paths. No new background services, watchers or scheduled jobs.
- Use hosted Codex reasoning and hosted tools for substantial work. On the M6 allow only ordinary chat overhead, small targeted text reads and writes and brief single-process text checks. No local bulk processing, crawling, full-drive or whole-repo scans, media access, playback, decoding, hashing footage, transcription, AI inference, embeddings, builds, package installs, browser automation or parallel workers. No paid services. If work would cross this limit, finish the light portion, record the exact gap and stop there. Do not automatically resume the heavy portion later.
- Read existing sources without changing them. Keep the private deliverables together in `/Users/danrrose/Projects/Codex/2026-12-11/revision-analysis/` outside the shared checkout. Create that folder if needed. Reuse progress on resume. No changes to live apps, shared production tools or media catalogs. No publishing or sending anything externally.
- Complete the deliverables, including the working data and checks. Give Dan direct links, the most useful result first and specific coverage gaps. Distinguish tests actually run from future checks.

## The question to answer

Which changes would have prevented the most repeat work before Dan saw a draft? Lead with three specific changes an editor can apply on the next job. Explain each with an actual past example, how often it happened and a way to check it. Separate errors that could have been caught from ordinary choices between good options.

## Evidence and method

1. Start with `.claude/skills/_shared/qc_corpus/corpus.json` as text only, `Docs/SL36_REVIEW_DECISIONS_20261130.md` and `Docs/DS46_R4_REVIEW_RECEIPT_20261202.md`. Expand through targeted filenames under Docs and Handoffs/video-editing, archived coordination notes, dated feedback in Docs/memory and project review records. Follow specific references to accessible written feedback. Skip unrelated chats and personal material. Do not run the corpus, open media, commission reviews or expose historical answers to blind reviewers.
2. Cover as much documented history as possible. Aim for at least 40 distinct videos spanning Shorts, long-form, paid ads and website sales videos. Include approvals as well as rejections. Label client feedback separately if present. Report date range, videos, rounds and evidence gaps by format. Never pad the sample or assume missing records mean approval.
3. Build one row per issue per video and round with title, ID, date, format, revision, timecode when supplied, source file and line or section, speaker, short exact feedback where available, issue type, requested outcome, later result and confidence. Identify summaries as summaries. Keep original notes private. Avoid reproducing sales scripts. Link repeated mentions of the same issue and distinguish persisting problems from new occurrences.
4. Classify causes such as take choice, pacing, narration, mix, color, framing, graphics, B-roll, captions, incorrect asset or missed direction. Separate later preference changes, creative choices, technical defects and failures to apply an existing rule. Check dates against the written production rules. Never apply a newer rule retroactively. Record an outcome as fixed only with evidence.
5. Rank recurring problems by distinct affected videos and documented extra rounds. Show counts and denominators. Do not sum overlapping rounds or infer labor hours from calendar gaps. Flag selection bias from the rejection archive. For each high-impact finding, identify an existing safeguard that was missed or a proposed check, where it belongs, what it should catch and when it would give a false alarm. Keep aesthetic decisions separate.
6. Use earlier records to develop the proposed checks and reserve the most recent fifth of videos for a retrospective test. Compare predictions against written outcomes without leaking later notes into the earlier analysis. Label anything that would require watching the footage as untested. No changes to editor instructions or quality gates.

## Deliver

- A readable `index.html` with ranked findings, examples that link to source records, filters by format and issue, and a short next-edit checklist.
- `revisions.csv`, an evidence and coverage log and a one-page proposed improvement list. Give each recommendation a measurable success criterion for future edits.
- Check duplicates, totals and sources for the top findings against the originals. Report disagreements and unconfirmed outcomes honestly.

## Starter for Dan

```text
Read and execute "/Users/danrrose/Projects/Claude/Projects/Abs By AI/Handoffs/handoff-20261211-historical-video-revisions.md". Use zero edit or render slots. Keep both Macs free of heavy work. Follow the resource limits in the handoff throughout.
```

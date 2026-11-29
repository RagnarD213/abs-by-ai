# Antigravity (agy) re-edit test: long-form chroma key film, from scratch

**Category: LFC (long-form content), green screen. Test only, nothing ships, nothing is uploaded or scheduled.**
Date 2026-11-24. Completed test. The original test brief below is kept for reference.

## Goal
Dan wants to know if Gemini in Antigravity (`agy`, agentic, on his Google AI subscription, never the paid key) edits a long-form chroma key film better than the Gemini desktop app did. Rebuild a film we already finished from scratch, then compare it with our approved master.

## Test subject (the control)
Reacting To Celebrity Ozempic Transformations (RO-24), the long-form green-screen standard. Approved master: `claude edited long form content/25 - Reacting To Celebrity Ozempic Transformations/`, the `claude round 5 | 16x9 | RO-24` file, SHA-256 `950120846b3b9a3b3d7ad418995a4138a998cefb10deacd281858dfe4703e2d3` (1920x1080, 8:35.58, -14.5 LUFS). Raw footage and clip windows: from that job's work files and `.claude/skills/longform-edit/reference/longform-greenscreen-standard/`. Locate the raw first; if it is gone from the drives, stop and report instead of picking another film.

## Rules for the Gemini run
- Give `agy` ONLY: raw footage, the final script/transcript, and the written standards (`_shared/chroma-key/README.md`, `longform-greenscreen-standard/README.md`, `_shared/greenscreen-bg/README.md`, `_shared/VIDEO-RULES.md`). It must NOT see the approved master or our build files (blind test).
- The original agentic run used `~/Projects/_edit_work/AGY-RO24/`. The edit-cap and render-queue rules applied to heavy steps.
- The test budget was limited to the subscription. Timing and usage were recorded for comparison.
- Key to the house standard (Claude R2 key, calibrated per source). Do not let Gemini invent its own key recipe.

- Model (default picked by Claude, Dan can change): `gemini-4-neon-high`. On a failed step retry that step on `gemini-4-neon-xhigh`; one optional rerun on `gemini-4-carbon-high` to see if the model matters. Record the model per call.
- Gemini desktop app attempt: Dan has not named its model or file. Search Drive (Dan's recent Gemini/green screen files) and `~/Downloads`, `Media/` for it; if found include it on the review page and record its model, else report that it is missing and compare against R5 only.

## Compare (write `Docs/AGY_CHROMA_TEST_20261124.md`)
1. Key quality, measured with `mcflicker.py` and `measure_r2.py` on both: edge flicker (bar 0.69), dark rim (bar 2.7%), see-through over watch/glasses, specks, strands.
2. Structure vs R5 table: hook, per-person sequence, corner reactions, background changes on words, cards, recap, close.
3. Audio loudness/true peak; captions; graphics motion (Soft Blue Light).
4. Effort: hours, human fixes needed, number of retries.
5. Review page with the Gemini cut, the approved R5 and (if the Gemini desktop app attempt exists, ask Dan for its file) that one, three unlabeled, shuffled, silent-checks rule applied. Dan picks; reveal sources only when he asks.

## Done means
A review page link for Dan, the measurement table, and a one-line verdict (better / same / worse than the desktop app, with evidence). Slot released with `--review`. No upload, no schedule, no board entry beyond one line.

## Status

The blind rebuild is complete. See the [RO-24 test receipt](../Docs/AGY_CHROMA_TEST_20261124.md) for the measured results and review link. For any future Antigravity test, prepare a fresh handoff for Dan to start in the official app, following [AGENTS.md](../AGENTS.md).

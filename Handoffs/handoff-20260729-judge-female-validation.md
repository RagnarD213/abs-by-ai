# Handoff: Validate the judge on female labels

**Date:** 2026-07-29
**Project:** Abs By AI
**Business goal this serves:** Technical excellence → profitability (the judge decides which image every female user is served; if it disagrees with Dan's taste on women, the Seedream swap and the Subtle retune are only half-protected)

## Objective

Measure how well the production judge (the AI that scores the two candidate images and picks the winner) agrees with Dan's own picks on **female** photos, using the 14 blind labels Dan already gave. The judge was validated only on round-1 **male** labels (80.5% held-out pairwise); its female behavior has never been measured, and women now run a brand-new model pair (Gemini + Seedream 4.5). Deliverable: a female pairwise/case-level agreement number, a comparison against the male baseline, and — only if it clearly underperforms — a tuned fix that does not regress the male eval.

## Current State

- The rebuilt judge (`judge-v2`) is live in production (`server.js`, shipped commit `4996b1a`): per-candidate 1–5 rubric (identity/photoreal/skin_tone/definition/bulk/change), weighted composite in our code, two order-swapped passes averaged, 9 few-shot exemplar images in `assets/judge-exemplars/`.
- The eval harness already exists and is reusable: `bakeoff/judge-eval.js` (agreement scoring), `bakeoff/judge-v2.js` (the judge itself), `bakeoff/judge-tune.js` (offline weight sweep — free, no API calls), `bakeoff/judge-lib.js`. Male ground truth: `bakeoff/round1/labels.json` + `bakeoff/round1/key.json`. All male judge calls are disk-cached in `bakeoff/round1/judge-cache/` (committed), so re-running the male baseline is $0 with `CACHE_ONLY=1 HELD_OUT_ONLY=1 node judge-eval.js`.
- Female ground truth is on disk and unused for judging: `bakeoff/round2-female/out/labels.json` + `out/key.json` (6 rows) and `bakeoff/round3-female/out/labels.json` + `out/key.json` (8 rows incl. the `fem-lean-real` subject). 14 rows total: Seedream best ×10, Gemini ×2, neither ×2. Candidate images are in each round's output folders; **round-3 photos are git-ignored real private individuals — never commit them or any derived image.**
- Known female label pattern the judge must reproduce: Gemini fails by under-changing (9× "not enough change"), Seedream by overshooting ("too muscular/too much/fake" ×8, concentrated at Subtle). Skin tone was right on essentially every candidate from both models.

## Key Decisions Already Made

- The judge stays a **2-way** pairwise chooser — N-way top-1 was only 42.9% held-out; do not expand beyond 2 candidates.
- `claude-sonnet-5` is the judge model — Opus was tested and scored **worse** on every measure; do not re-test bigger models.
- The shipped weights sit at the median of a 4,320-setting sweep and were chosen a priori; do not adopt the sweep's "best" setting (it wins by deleting the bulk/under-change penalties, i.e. by deleting Dan's taste).
- Exemplars earn their keep on pairwise/case-level (the production metric); keep them. All 9 current exemplars are male — a female exemplar is the most likely fix if female agreement is low.
- `labels.json` (male) is the permanent regression test — any change must re-run it unchanged (80.5% held-out, 100% case-level).

## Detailed Plan

1. Build a female eval set in the same shape `judge-eval.js` consumes: decode `round2-female` and `round3-female` labels against their `key.json` files into {case, Dan's best (or "neither"), all candidates with image paths}. "Neither" rows: score pairwise only among labeled-acceptable vs not; don't force a best.
2. Run the judge (real API calls, both orders, exemplars on) over all female pairings {Dan's pick vs each other candidate} × both orders. ~2 candidates × 14 rows → small spend, well under $5. Cache every call to disk exactly like `bakeoff/round1/judge-cache/` so re-runs are free.
3. Report: female pairwise %, case-level %, order-flip rate — side by side with the male baseline (80.5% / 100% / 13.8%). Break misses down by tier (Subtle vs Ripped) and by failure direction (did the judge under-penalize Seedream overshoot? under-penalize Gemini no-op?).
4. Re-run `judge-tune.js`-style offline weight sweep on the female pairings ($0 — reuses the cached rubric scores) to see whether any weight setting fixes female misses **without** dropping the male eval below 80%. If yes and the setting is principled (doesn't zero out a taste penalty), propose it; if not, propose a female exemplar instead (a labeled best/rejected pair from the 14 rows, with Dan's one-line reason, added to `assets/judge-exemplars/` — Dan must approve committing any image, and round-3 subjects are OFF LIMITS for the public repo).
5. Nothing ships to `server.js` without: female agreement improved, male `CACHE_ONLY=1 HELD_OUT_ONLY=1 node judge-eval.js` unchanged at 80.5%/100%, and Dan's go. If female agreement is already ≥ ~80%, record the number in `AI_COORDINATION.md` and ship nothing — that is a real, valuable answer.

**OPEN:** whether a low female score triggers a weight change, an exemplar, or both — decide from the miss pattern, not in advance.

## Things to Avoid / Lessons Learned

- The harness stubbing gotcha: `server.js` does `const fetch = require('node-fetch')` at line 4 — patching `globalThis.fetch` does NOT reach it; stub via the require cache.
- Don't send `temperature`/`top_p` to Claude-5-family models (the judge broke in prod once on exactly this).
- Position bias is real (17.2% order-flips on the old judge) — always run both orders.
- Round-3 photos are identifiable private individuals; the repo is public. Keep them and every generated image out of git (`bakeoff/round3-female/.gitignore` already does this — don't defeat it).
- Prompt caching: keep the exemplar prefix byte-stable across calls or every call pays full price.

## Relevant Files & Locations

- `bakeoff/judge-v2.js`, `bakeoff/judge-eval.js`, `bakeoff/judge-tune.js`, `bakeoff/judge-lib.js`
- `bakeoff/round1/labels.json`, `bakeoff/round1/key.json`, `bakeoff/round1/judge-cache/` (male regression)
- `bakeoff/round2-female/out/{labels.json,key.json}`, `bakeoff/round3-female/out/{labels.json,key.json}` + each round's generated images
- Production judge: `server.js` (`JUDGE_SYSTEM`, `judgeComposite`, exemplars in `assets/judge-exemplars/`)
- `ANTHROPIC_API_KEY` needed for real judge calls (Railway holds prod's; a local key works too)

## Model & Effort Recommendation

| Scenario | Recommendation |
|---|---|
| **If Claude usage is low right now** | Claude Opus, extended thinking — evaluation design + interpreting miss patterns is judgment-heavy, and a wrong conclusion here quietly mis-serves every female user |
| **If Claude usage is high / approaching a limit** | Claude Sonnet 5, standard thinking — the harness and eval already exist; this is mostly careful execution |

Task-type override: this touches the Anthropic-API judge code and its evaluation — **always Claude, not Codex**.

## Starter Prompt for the Next Task

> Read `handoff-20260729-judge-female-validation.md` in the Abs By AI project root, plus the judge sections of `AI_COORDINATION.md`. Task: measure the production judge's agreement with Dan's 14 female blind labels (`bakeoff/round2-female/out/` and `bakeoff/round3-female/out/`) using the existing eval harness pattern in `bakeoff/judge-eval.js`, with disk caching for every API call. Report female pairwise/case-level/order-flip numbers against the male baseline (80.5%/100%/13.8%) and diagnose any misses by tier and failure direction. Do not change `server.js` yet. First action: decode the two female label files against their `key.json` files and enumerate the pairings.

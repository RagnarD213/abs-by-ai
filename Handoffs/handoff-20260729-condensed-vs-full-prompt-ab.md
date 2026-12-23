# Handoff: Condensed-vs-full prompt A/B (should condensed replace the full prompt?)

**Date:** 2026-07-29
**Project:** Abs By AI
**Business goal this serves:** Technical excellence → profitability (image quality is the product; this answers whether we're still sending a worse prompt to half the pipeline)

## Objective

Answer the open question deferred since Phase 4 (2026-07-25): should the **condensed** prompt (built by `condenseForKontext`, currently sent only to the Replicate leg — FLUX for men, Seedream for women) simply replace the **full** prompt everywhere, including the Gemini leg? In Dan's round-1 blind labels, 8 of his 10 best picks came from the condensed variant — but that was **before** the tan-block removal, muscle-anchor halving (commit `14b4790`), and the female Subtle retune (`d948f93`) landed, all of which removed exactly the language the condensed variant was dropping. The two variants may have converged. Cheap A/B, then either simplify to one prompt or record that full still matters.

## Current State

- Both variants are generated client-side in `public/index.html`: `goalSystemPrompt()` assembles the full prompt (with `[[MUSCLE_*]]`/`[[FEM_*]]` markers stripped by `muscleAxisPlan()`), and the server's `condenseForKontext` (in `server.js`) reduces it to ≤1800 chars of directive + fixed ~250-char tail for the Replicate leg.
- A run-grid harness pattern already exists and has been rebuilt several times: extract the real prompts via prod `/api/generate-prompt`, call providers directly, **no `deviceId`** (no credit spend, no data-file commit, no redeploy churn). See `bakeoff/round2-female/run.js` and `bakeoff/round1` for the shape; `bakeoff/build-gallery.js` variants build the blind gallery.
- Prompt-variant A/B was run once in round 1 on 4 cases — that's where the 8/10 condensed finding comes from — but under the old (pre-retune) full prompt.
- Blind-gallery invariant: `build-gallery.js` PINS letter assignments of rows already in `key.json`; the salt search must assert slot balance (a naive shuffle put one variant in slot A on all rows once).

## Key Decisions Already Made

- Ground truth is **Dan's blind labels**, not the judge and not Claude's eyeball — the judge can be run as a secondary signal but doesn't decide.
- Grid stays small and cheap (~$2–6): use the proof photos + `fem-lean-real`; both tiers (Subtle=`dramatic`, Ripped=`max`); male on Gemini+FLUX, female on Gemini+Seedream — i.e. test the variant on the model that would actually serve it.
- Round-3 private photos stay out of git; any new generated images of them too.
- Whatever wins, `[[MARKER]]`-scoping stays — prose-only scoping has leaked three times; a "condensed-everywhere" world still assembles from the marker-scoped full prompt (condense is a transform, not a hand-written second prompt).

## Detailed Plan

1. Rebuild the small harness (recipe: extract `SYSTEM_PROMPT`/`goalSystemPrompt()` from `public/index.html`, drive prod `/api/generate-prompt` for each case, then call Gemini + Replicate directly with keys read from Railway into a 0600 scratchpad env file). For each case run the serving model twice: once with the full prompt, once with the condensed one. ~8–12 cases × 2 variants.
2. Replicate production's Gemini safety retry (`SAFE FITNESS EDIT` preamble, `server.js` ~2601) in the harness — without it Gemini's block rate is overstated (learned 2026-07-28).
3. Build a blind gallery (pinned-letters + slot-balance-asserted, per `build-gallery.js`), publish as an artifact, and hand Dan the link. He labels; decode against `key.json`.
4. Decision rule: if full and condensed are statistically indistinguishable on Dan's picks → **replace full with condensed everywhere** (one prompt, lower latency, one thing to tune) and ship that in `server.js`/`public/index.html` with the usual verify/commit/push/live-verify. If full still wins anywhere, record where and ship nothing.
5. Secondary (free-ish) signal: run the shipped judge over the same pairs and note agreement with Dan — doubles as extra female-judge validation data.

**OPEN:** exact case list — pick to cover male lean/moderate/heavier and female moderate/heavier/lean at both tiers within budget.

## Things to Avoid / Lessons Learned

- iPhone photos carry EXIF orientation; `sips -r` rotates pixels but leaves the tag — Gemini ignores it, Seedream honors it (looked like an upside-down Seedream defect). Use PIL `ImageOps.exif_transpose` and save without EXIF.
- Seedream hard-rejects prompts >4000 chars (422) — condensed is structurally capped at ~2050, but assert it (as `bakeoff/round3-female/build-prompts.js` does).
- Gemini's female safety blocks are non-deterministic — a block on one attempt can pass on the next; don't over-conclude from single cells.
- No `deviceId` on any harness call, ever — otherwise every generation commits `credits-data.json` and redeploys prod.
- Don't relitigate model routing (female=Seedream, male=FLUX) — settled by 14 blind labels.

## Relevant Files & Locations

- `public/index.html` — `SYSTEM_PROMPT`, `goalSystemPrompt()`, `muscleAxisPlan()`
- `server.js` — `condenseForKontext`, `callSeedream`, `callFluxViaReplicate`, Gemini retry preamble (~2601)
- `bakeoff/` — harness patterns (`round2-female/run.js`, `build-gallery.js`, `adapters.js`), archived prompts in `bakeoff/round*-female/prompts/`
- Photos: `public/img/proof/*`, `example pictures/lean white girl before.webp` (fem-lean-real; private — keep generated images out of git)
- Keys: `GEMINI_API_KEY` / `REPLICATE_API_TOKEN` from Railway env

## Model & Effort Recommendation

| Scenario | Recommendation |
|---|---|
| **If Claude usage is low right now** | Claude Sonnet 5, standard thinking — the harness pattern is documented; execution + a careful gallery |
| **If Claude usage is high / approaching a limit** | Claude Sonnet 5 anyway — the prompt-assembly code and the decision about replacing `SYSTEM_PROMPT` handling are Anthropic-prompt-adjacent and gallery blinding has bitten before; not a good Codex fit |

Task-type override: touches the transformation prompt system (the core product prompt) — keep on Claude.

## Starter Prompt for the Next Task

> Read `handoff-20260729-condensed-vs-full-prompt-ab.md` in the Abs By AI project root. Task: re-run the condensed-vs-full prompt A/B now that the tan-block removal, muscle-anchor halving, and female Subtle retune have shipped — small grid, each case generated with both prompt variants on the model that would actually serve it (male: Gemini+FLUX, female: Gemini+Seedream), no deviceId on any call. Build a blind, slot-balanced gallery for Dan to label; decode against key.json; if the variants have converged, propose replacing the full prompt with the condensed one everywhere. First action: rebuild the harness per the recipe in the handoff and enumerate the case grid within a ~$2–6 budget.

# Handoff: Ensemble bake-off continuation (FLUX vs Gemini testing)

**Date:** 2026-07-23
**Project:** Abs By AI
**Business goal this serves:** App adoption (transformation quality is the product's core promise; the heavier-body segment was its biggest quality failure)

## Objective

Continue validating and tuning the two-model generation ensemble (Gemini + FLUX Kontext via Replicate + Claude judge) that went fully live on 2026-07-23. Three concrete goals: (1) run a larger head-to-head batch (~20 runs on more varied photos) to firm up the FLUX-vs-Gemini win-rate beyond today's 7-run sample, (2) investigate/fix FLUX's failure on female photos (Replicate moderation refuses them), and (3) monitor real-traffic telemetry and decide whether the judge's chooser threshold needs tuning (it currently shows the chooser on 4 of 7 two-model runs).

## Current State

- **The ensemble is live and verified on absbyai.com.** Round-3 batch (2026-07-23, ~4:50 PM CDT): 7 of 10 runs ran both models; judge voted FLUX 6/7 (2 clear-margin FLUX auto-serves, 1 Gemini win when FLUX's face drifted, 4 chooser cases). Visual report with all side-by-sides: https://claude.ai/code/artifact/36d7819f-550d-4b47-8ee2-80ad9db77f11
- **Headline result:** FLUX broke the Gemini heavier-body ceiling (the A3.1 finding). On the heavier male at max intensity, Gemini returned its usual tan-plus-faint-abs; FLUX returned a genuine transformation with identity preserved. This was the product's biggest unsolved quality problem.
- **Three production bugs found and resolved today:**
  1. Judge was 100% broken since Phase 3 shipped — sent `temperature: 0` to `claude-sonnet-5`, which the Claude 5 family rejects with a 400. Fixed in commit `e39ac7c` (one-line removal, server.js ~line 2339).
  2. Every credit spend redeployed production (server commits `credits-data.json` to GitHub → Railway auto-deploys → in-flight generations 502). Fixed via Railway **Watch Paths** on the abs-by-ai service: `/**` plus `!/`-negations for all 8 server-committed data files. Verified both directions (data commits show "SKIPPED — No changes to watched files"; code commits still deploy).
  3. Replicate account ran out of credit (402s). Dan added $20 (~500 FLUX images at ~$0.04 each) on account `ragnard213`, token `absbyai-prod`, env var `REPLICATE_API_TOKEN` in Railway.
- **Known gap:** both female proof-photo runs came back Gemini-only — Replicate's moderation flags the female swimwear photos as sensitive (`E005 "flagged as sensitive"` in Railway logs). Fail-open works (users get Gemini), but women get no ensemble benefit.
- **Telemetry is flowing:** server logs `GEN_TELEMETRY {...}` per generation (Railway logs) and returns the same object to the client, which forwards it to PostHog as `generation_verifier` (fields: `models_run`, `judge_ran`, `judge_identity_a/b`, `judge_winner`, `judge_margin`, `chooser_shown`, `served_model`). Client also fires `chooser_shown` and `chooser_choice` events on the chooser screen.
- Test harness from this session lives in the session scratchpad (not committed): a Node script that extracts `goalSystemPrompt()` from `public/index.html`, calls prod `/api/generate-prompt` then `/api/generate-image` with the proof photos. Trivial to recreate — see Detailed Plan step 1.

## Key Decisions Already Made

- **Keep FLUX — do not revert.** Dan asked whether to revert; verdict (backed by round-3 data + the heavier-body result) is keep. Don't relitigate.
- **Chooser routing stays as approved 2026-07-22:** identity broken → never shown; one survivor → single; clear margin + both identities good → auto-pick; anything else → chooser. Locked/paywalled users get judge's best, no chooser.
- **Fix passes stay single-model; ensemble runs only on normal generations** (`isFix`/`prevImageBase64` excluded).
- **Replicate (not BFL direct) is the FLUX provider** — account shared with other uses; `BFL_API_KEY` would take precedence if ever set.
- **Judge model is `claude-sonnet-5`** — never pass `temperature`/`top_p`/`top_k` to Claude 5-family models (400).
- **Railway Watch Paths, not `[skip ci]`** — Railway doesn't support commit-message skips.

## Detailed Plan

1. **Recreate the test harness** (15 min). Node script: read `public/index.html`, slice from `const SYSTEM_PROMPT = \`` through the end of `function goalSystemPrompt()`, eval with a fake `state` (`{gender, condition, intensity, effectiveIntensity, description:''}`) to build the system prompt; POST `{systemPrompt, userJson}` to `https://absbyai.com/api/generate-prompt`; POST the returned prompt + base64 JPEG photo to `/api/generate-image` with `{prompt, photoBase64, photoMime:'image/jpeg', intensity, sex, startCondition, attemptId: uuid, distinctId:'<label>'}`. **Omit `deviceId` entirely** — that skips the credit block (no charge, no lock, chooser reachable). Proof photos: `public/img/proof/*.webp` (convert to JPEG with `sips`). Pace requests ≥8s apart (sitewide 10 AI-calls/min limiter).
2. **Bigger head-to-head batch (~20 runs).** Reuse the four proof photos plus any new test photos Dan supplies (more variety = better signal; today's sample was 3 photos). Keep the 80/20 male/female mix. Tally: two-model rate, judge winner distribution, margins, chooser rate, identity flags per model. Compare against round 3 (FLUX 6/7).
3. **Female-photo FLUX investigation.** Confirm cause in Railway logs (`Replicate terminal status: failed ... (E005)` = moderation; distinguish from 402 = credit). Options to test, in order: (a) try `safety_tolerance` input parameter on Replicate's flux-kontext-pro (BFL models expose 0–6; check the model's schema at replicate.com/black-forest-labs/flux-kontext-pro/api — values above the default may pass swimwear; keep it conservative, this is a consumer app), (b) test with a more-covered female photo (sports bra + shorts like `female-before.webp` vs swimsuit) to map what the filter tolerates, (c) if neither works, document that women are Gemini-only and consider BFL direct API later (its moderation classes may differ). OPEN: whether Dan wants to spend on (c).
4. **Chooser-rate assessment.** Pull PostHog `generation_verifier` + `chooser_choice` events after a week of real traffic (or from the batch in step 2). If chooser rate stays >50% and/or users overwhelmingly pick one model, consider loosening the auto-pick rule (e.g., treat `borderline` FLUX identity + clear margin as auto-pick of the winner, or have the judge only send truly-near-tie cases to the chooser). Any judge change touches `server.js` `judgeCandidates`/routing (~lines 2325–2410) — verify with the harness before shipping.
5. **Watch Replicate spend.** $20 ≈ 500 images. Each generation now costs ~4¢ extra. If Dan's volume grows, set up Replicate auto-reload (Dan action, payment) or add a budget alert.
6. **Report to Dan** with the same artifact format (side-by-side before/Gemini/FLUX images) — he responds to visuals, not tables.

## Things to Avoid / Lessons Learned

- **Never pass `temperature` (or `top_p`/`top_k`) to Claude 5-family models** — hard 400. This silently killed the judge for a full day because the call fails open.
- **`models_run:"gemini"` telemetry cannot distinguish "FLUX not configured" from "FLUX call failed"** — always check Railway logs (`Replicate submit failed`, `Replicate terminal status`, `FLUX error`) before concluding anything about config.
- **Railway logs are per-deployment and deployments used to churn every ~2 min** — that's fixed now, but use the project-level log explorer (`railway.com/project/f44b4c7e-.../logs?filter=<term>`) rather than per-deploy views. The Railway CLI is installed at `~/.npm-global/bin/railway` (not on PATH — prefix `export PATH="$HOME/.npm-global/bin:$PATH"`) and is authenticated; `railway logs` works.
- **Don't run prod test batches with a `deviceId`** — each spend used to redeploy prod (fixed), but it still burns free credits and hits the per-IP cap (6/day), locking later runs. No-deviceId requests are the clean path.
- **Replicate starts with a small credit that silently runs out** — 402s look like moderation failures in telemetry. Check billing first.
- **Gemini judge/self-checks pass "identical-looking" images** — trust the comparative verifier + judge, not first-glance telemetry; eyeball the actual images.
- **The chooser payload only exists when the judge calls a near-tie** — for guaranteed side-by-side comparisons in testing, you need chooser cases or two separate runs; auto-pick responses discard the loser server-side.

## Relevant Files & Locations

- `server.js` — ensemble: `callFluxViaReplicate` (~2190), `callFluxKontext` (~2235), `ensembleEligible` (~2289), `judgeCandidates` + routing (~2325–2410), telemetry (~2537), credit gating (~2508). Judge fix commit: `e39ac7c`.
- `public/index.html` — `SYSTEM_PROMPT`/`goalSystemPrompt()` (~2899–3076), `callGeminiImage` (~9032), chooser UI (`showChooser`, ~8759+).
- Proof photos: `public/img/proof/{male-before,male-after,male2-before,female-before,female-after}.webp` (male-after = lean/muscular hard case; male2-before = heavier male; female-before = heavier female).
- Railway: project `invigorating-liberation` (f44b4c7e-78af-4c82-8138-37b035088dbf), service `abs-by-ai`. Env vars: `REPLICATE_API_TOKEN`, `GEMINI_API_KEY`, `ANTHROPIC_API_KEY`. Watch Paths under service Settings.
- Replicate: account `ragnard213`, billing at replicate.com/account/billing, model `black-forest-labs/flux-kontext-pro`.
- PostHog: project 458833 (us.posthog.com), events `generation_verifier`, `chooser_shown`, `chooser_choice`.
- Results artifact: https://claude.ai/code/artifact/36d7819f-550d-4b47-8ee2-80ad9db77f11
- Coordination: `AI_COORDINATION.md` → "Ensemble prod verification" section (2026-07-23).

## Model & Effort Recommendation

This task touches the Anthropic judge code and requires vision-based image-quality judgment, so it's **always-Claude** (Codex is a poor fit for both).

| Scenario | Recommendation |
|---|---|
| **If Claude usage is low right now** | Claude Sonnet 5, standard thinking — the harness, batch, and log-reading are routine; Sonnet's vision is sufficient for image eyeballs |
| **If Claude usage is high / approaching a limit** | Still Claude (always-Claude override), but keep it to Sonnet 5 and defer the judge-threshold redesign (step 4) to a later session |

Escalate to Opus with extended thinking only if step 4 (judge-threshold redesign) turns out to need real design work — it's the only genuinely tricky part.

## Starter Prompt for the Next Task

> Continue the FLUX/Gemini ensemble testing for Abs By AI. Read `handoff-20260723-ensemble-bakeoff-continuation.md` in the project root first — it has the full context, harness recipe, and lessons (especially: no `deviceId` on test requests, no `temperature` on Claude 5 calls). Start with step 1–2: rebuild the prod test harness and run a ~20-generation head-to-head batch (80% male / 20% female, proof photos in `public/img/proof/`) against absbyai.com, then tally judge winners, margins, and chooser rate versus the round-3 baseline (FLUX 6/7). Then investigate the female-photo Replicate moderation failure (step 3). Deliver results as a side-by-side image artifact for Dan.

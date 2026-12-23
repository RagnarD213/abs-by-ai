# Handoff: Extended Model Bake-off v2 — multi-model testing, judge retraining, Kino aesthetic

**Date:** 2026-07-24
**Owner when executed:** Claude Code
**Goal:** Question the assumptions behind the two-model ensemble (Gemini + FLUX Kontext), test a wider roster of image-editing models, show Dan ALL candidates per generation (not just the judge's pick), retrain the judge from Dan's own labeled picks, kill the fake-tan problem, and steer output toward the "Kino body" aesthetic (shredded and dramatic abs, NOT excessively muscular).

---

## 1. Key findings from research (2026-07-24)

### Finding A — the "dramatic tan" is OUR OWN instruction, not a Gemini quirk
`public/index.html` SYSTEM_PROMPT contains a SKIN TONE RULES block (~line 3061) that explicitly scales tan by intensity — at max/peak it instructs: *"add a warm sun-kissed bronze tan — approximately 2 shades deeper than the natural skin tone."* FLUX Kontext receives a **condensed** prompt (`condenseForKontext`) that drops this block — which is exactly why FLUX preserved skin tone and Gemini tanned. This is likely a one-line-ish fix, and "tan vs. no tan" should be an explicit test dimension in the bake-off (Dan has now said he prefers the preserved skin tone).

### Finding B — the judge is misaligned BY INSTRUCTION, not broken
The judge prompt (`server.js` ~2349) tells Claude to pick *"the MORE dramatic, more impressive body transformation... (leaner, more muscular, more defined)"*. That definition rewards exactly what Dan does NOT want: over-muscled, over-tanned Gemini outputs. When Dan disagrees with the judge picking Gemini, the judge is faithfully following a spec that doesn't match Dan's taste. The fix is to write Dan's actual aesthetic into the judge (and prompts), and validate against his labeled picks.

Other judge weaknesses to fix:
- Binary winner + coarse "clear/close" margin — no per-dimension scores, no skin-tone criterion, no "too muscular" penalty.
- No position-bias control (LLM judges measurably favor one slot; we never swap A/B and compare).
- Judge model (claude-sonnet-5) and prompt were never evaluated against ground truth. Zero labeled data exists.

### Finding C — the model landscape moved substantially since we built the ensemble
Current roster candidates (all verified available mid-2026):

| Model | Access | ~Cost/image | Why include |
|---|---|---|---|
| Gemini 2.5 Flash Image ("Nano Banana") | current Gemini key | ~$0.04 | **Control** — current baseline |
| **Nano Banana Pro** (`gemini-3-pro-image-preview`, GA June 2026) | same Gemini API key | $0.134 (1–2K) | Direct successor to our baseline; Google's flagship editor; likely the easiest production upgrade (same API shape, same safety behavior familiarity) |
| **GPT Image 1.5** (Dan requested) | Replicate `openai/gpt-image-1.5` or OpenAI direct | ~$0.01–0.13 by quality tier; **high input_fidelity costs ~10× tokens** | `input_fidelity: "high"` is specifically designed to preserve faces across edits — exactly our identity requirement. Must use high fidelity or faces will drift. OpenAI has a prompting guide (cookbook: "image-gen-1.5 prompting guide") — read it before writing the adapter |
| FLUX Kontext Pro | current (Replicate) | ~$0.04 | **Control** — current second model; Dan already likes its skin-tone behavior |
| **FLUX 2** (edit mode, BFL) | Replicate | ~$0.018–0.02 ($0.009/MP in+out) | Kontext's successor, cheaper |
| **Seedream 4.5 Edit** (ByteDance) | Replicate / fal / WaveSpeed | $0.04 | Top-tier on image-editing arenas; strong identity preservation reputation; unknown moderation behavior on fitness photos — worth testing, may pass the female photos Replicate-FLUX refuses |
| (optional wildcard) Qwen-Image-Edit 2511 | Replicate | ~$0.01–0.03 | Cheap open model; include only if roster feels thin |
| (skip for now) MAI-Image-2.5 (Microsoft) | limited availability (Azure/Arena) | — | #2 on editing arena, explicitly identity-preserving — revisit if it lands on Replicate |

Recommended round-1 roster: **6 models** — the two controls + Nano Banana Pro + GPT Image 1.5 (high fidelity) + FLUX 2 + Seedream 4.5. Nearly everything runs through the already-funded Replicate account; Nano Banana Pro uses the existing Gemini key. **Top up Replicate first** (last balance check was under $5 and throttling at <$5 silently degrades runs — see 2026-07-23 coordination notes; enable auto-reload if possible).

### Finding D — moderation is a first-class test dimension
Replicate-FLUX refuses the female proof photos ~75% of the time (E005). Each new model has its own moderation posture on shirtless/sports-bra fitness photos. The bake-off must record per-model block rates on male AND female photos — a model that wins quality but blocks women may still only be usable for men, and vice versa.

---

## 2. Bake-off harness v2 design

Rebuild/extend the scratchpad harness from the 2026-07-23 rounds (recipe in `handoff-20260723-ensemble-bakeoff-continuation.md` step 1: extract real `goalSystemPrompt()` from `public/index.html`, drive prod `/api/generate-prompt` for the prompt text, then call models directly; NO `deviceId` so no credit spend / no redeploy loop).

Key changes from v1:
1. **Model adapters, one per roster entry**, all returning `{ok, imageBase64, latencyMs, cost, blocked?}`. Run all models in parallel per test case. 90s AbortController each (GPT Image can be slow — allow 120s).
2. **Per-model prompt variants.** Do NOT assume one prompt fits all (the condensed-Kontext assumption was never A/B tested). For round 1: run each model with (a) the full production prompt and (b) the condensed directive-first variant; record which performs better per model. GPT Image 1.5 additionally follows its own prompting-guide idioms.
3. **Test grid (round 1):** the 4 proof photos (lean male, moderate male, heavier male, heavier female) + Dan's own pool photo + Dan's selfie (the known-hard composition) = 6 photos × 2 intensities (Subtle, Ripped) = **12 cases × 6 models × ~1–2 prompt variants ≈ 90–140 images ≈ $6–12 total.** Acceptable; trim variants if cost balloons.
4. **Report artifact shows EVERYTHING:** one row per case — BEFORE photo, then every candidate image. Current judge's verdict displayed as a footnote per case (for auditing the judge), but never hides an image.
5. **BLIND labeling:** candidate images are labeled with letters randomized per case (never model names) so Dan's picks aren't biased by brand. The model↔letter key is stored in the harness output and revealed only after Dan submits labels.
6. **Dan's labeling task per case:** pick the best image, optionally flag "acceptable" alternates, and note WHY in a few words (e.g. "skin tone right", "too muscular", "face drifted"). These labels are the ground-truth dataset — save them to a JSON file in the repo (e.g. `bakeoff-labels/round1.json`) so they persist across sessions and accumulate over rounds.

---

## 3. Judge overhaul methodology

**Step 1 — measure the current judge first.** Run the existing judge on every labeled pair and compute agreement with Dan. This is the baseline number everything must beat (and tells us how bad the problem actually is).

**Step 2 — rewrite the judging spec around Dan's actual taste.** From Dan's labels + notes, write an explicit aesthetic rubric. Known criteria going in (confirm/refine from labels):
- **Identity** — same face, unmistakably the same person (existing, keep as a gate).
- **Photorealism** — reads as an unretouched phone photo (existing, keep).
- **Skin-tone fidelity — NEW:** matches the BEFORE photo's skin tone; penalize added tan/bronzing/warmth. (Also fix the SYSTEM_PROMPT tan block — see §4.)
- **Aesthetic target — NEW ("Kino body"):** very low body fat, sharply cut and dramatic six-pack, V-taper, dense/athletic — explicitly NOT bodybuilder mass. "More muscular" beyond athletic proportions is a DEMERIT, not a win. Replace the current "more dramatic, more impressive (leaner, more muscular)" instruction with this.
- **Transformation magnitude** — clearly changed vs BEFORE (keep, but subordinate to aesthetic match).

**Step 3 — structural improvements to the judge call:**
- **Per-candidate rubric scores (1–5 per dimension) instead of a bare winner** — scores compose across N>2 candidates, give tie-break logic we control in code, and make verdicts auditable.
- **Position-bias control:** run the pairwise/final comparison twice with candidate order swapped; if the two runs disagree, that IS the "close margin" signal (replaces the model's self-reported margin, which we never validated).
- **Few-shot exemplars:** embed 3–5 of Dan's labeled cases (BEFORE + winner + loser images + his one-line reason) directly in the judge prompt as vision few-shot examples. This is the "training" — no fine-tuning needed, and we can iterate the exemplar set as labels accumulate.
- **Judge model bake-off:** evaluate claude-sonnet-5 vs claude-opus-4-8 (and current-best available) on agreement-with-Dan per dollar. Judge cost is pennies vs image cost, so if a bigger judge buys accuracy, take it.

**Step 4 — validate:** target ≥80% agreement with Dan on his "clear" cases before shipping any judge change to prod. Keep the labeled set as a permanent regression eval — every future judge/prompt tweak reruns it.

**Production routing note:** in prod we will still auto-pick or offer the 2-way chooser (users shouldn't see 6 images), but the bake-off harness always renders everything for Dan. Whether prod moves to >2 models is a Phase-4 cost/latency decision, not assumed.

---

## 4. Aesthetic + prompt work (independent of model choice)

1. **Tan fix:** rewrite the SKIN TONE RULES block — default to "preserve the exact natural skin tone; a healthy glow at most; NO added tan/bronzing at any intensity." Test as a toggle dimension in round 1 to confirm it doesn't reduce perceived definition (shadow/contrast lighting from the 2026-07-21 shipped work should carry the "shredded" read, not tan).
2. **Kino-body language:** add to SYSTEM_PROMPT for male paths: target physique is shredded-athletic — dramatic, sharply separated abs, visible obliques/serratus, V-taper, but natural athletic muscle volume; explicitly forbid bodybuilder-scale mass. Reconcile with the existing muscle-anchor table (+lb figures) — the anchors may need to shrink for the fit/very_lean path since "bigger" is no longer the goal there (this partially revisits, with data this time, the `ca2e5b9` aesthetic-retarget direction).
3. **Model-specific prompts:** keep per-model prompt variants as a permanent structure if round 1 shows models respond differently (highly likely).

---

## 5. Execution phases (each = own session-sized chunk, own verification)

1. **Phase 1 — Harness + adapters** (½ day): build 6 adapters, verify each returns one good image on the lean-male proof photo before running the grid. Dan action first: top up Replicate (auto-reload if available).
2. **Phase 2 — Round 1 grid + blind gallery artifact** (1 run, ~$6–12): run full grid, publish artifact, Dan labels blind. Record block rates + latency + real per-image cost per model (billing-page check — nominal prices have been wrong before).
3. **Phase 3 — Judge rebuild + eval**: baseline current judge vs labels → rubric/swap/few-shot judge → judge-model comparison → hit ≥80% agreement.
4. **Phase 4 — Decide + ship**: pick production roster (likely 2 models, chosen by wins-per-dollar and per-segment coverage incl. female photos), ship new judge + tan fix + Kino prompt language, live-verify, watch PostHog chooser/judge telemetry.
5. **Phase 5 (optional) — Round 2** with the tuned prompts to confirm the aesthetic changes moved the win pattern.

## 6. Risks / cautions
- Replicate throttles accounts to 6 requests/min ("burst of 1") when the balance is near-empty OR simply below Replicate's comfort threshold — their docs say keep the balance **above $20** (auto-reload) for normal limits, and no-card-on-file accounts are throttled regardless of balance. Confirmed 2026-07-24: an $18 balance is enough to be throttled during parallel batches even though single requests work. Keep the balance well above $20 before every batch, or run batch requests sequentially with ~10s spacing.
- GPT Image 1.5 without `input_fidelity: "high"` will drift faces — never run it on low.
- Female-photo moderation must be recorded per model — do not extrapolate from male runs.
- Never run batches with a `deviceId` (credit spend + data-file commit; watch-paths now prevents redeploys but the spend is real).
- The judge "training" is prompt-side few-shot, not fine-tuning — cheap to iterate, but exemplar images inflate judge-call cost slightly; measure it.

## 7. Starter prompt for the executing session

> Execute `handoff-20260724-model-bakeoff-v2.md` (project root). Start with Phase 1: rebuild the bake-off harness with adapters for all 6 roster models (Gemini 2.5 Flash Image, Nano Banana Pro `gemini-3-pro-image-preview`, GPT Image 1.5 via Replicate with `input_fidelity:"high"`, FLUX Kontext Pro, FLUX 2 edit, Seedream 4.5 edit), verify each adapter returns one image on the lean-male proof photo, then run the Phase 2 grid (12 cases × 6 models, no deviceId) and publish the blind-labeled gallery artifact for Dan to label. Check the Replicate balance before the batch and tell Dan if it needs topping up. Do not change any production code in this phase.

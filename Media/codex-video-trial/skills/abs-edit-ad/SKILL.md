---
name: abs-edit-ad
description: Edit or revise filmed Abs By AI ads from raw camera footage and a spoken script, using the accepted ad treatment and shared video standards. Use for original ad editing; an approved master needing new dimensions or a shorter cut uses the existing adaptation workflow.
---

For every edit, run the [smudge check](../../../../.claude/skills/_shared/smudge/README.md) on new and reused layers before compositing. Inspect the actual export in motion in every framing and record coverage in the existing review.

For any smoothie promise, use the [approved sip and smile or a similar shot](../../../../Docs/rules/video-editing.md#smoothie-promises-dan-2026-12-15).

**Round 1.** If anything sits on a virtual counter, [compare many realistic setups first](../../../../Docs/rules/video-editing.md#first-round-realism-for-virtual-counters). After required intake and admission, make this the first creative task. Give every option maximum effort on the actual footage. Preserve approved setups unless a change is requested.

**Technical reuse (2026-12-15).** For authorized edits use .claude/skills/_shared/production/README.md at intake and before export. Start retained native ranges when known, use verified intermediates and keep every admission, approval and independent review. Only Dan starts rounds.

For Abs By AI, first read `Docs/rules/video-editing.md`, `Docs/rules/ads.md` from the project root.

For high-priority edits with difficult or connected actions, use the [complex motion review template](../../../../.claude/skills/_shared/CRITICAL-MOTION-REVIEW.md). Apply the [presenter and photo checks](../../../../Docs/rules/video-editing.md#presenter-and-photo-checks) before choosing a before image or adding an AI label.


Before delivering before-and-after cards, apply the shared “Verify the original photo, not an inherited crop” check. Record original/crop/reference data and inspect every panel for centering and intact arms in the final film; inherited derivative crops do not count as approved framing.


For transformation photos, use the framing, live-camera break and first-person labels in the shared VIDEO-RULES.md section “Transformation photos in every video edit.” Check each subject’s centering, arm room and visible clothing in the rendered card.

For sales-video work, follow the [direct-response editing rule](../../../../.claude/skills/_shared/VIDEO-RULES.md#direct-response-video-editing). Preserve the approved delivery, make routine proof decisions in the edit and use Dan’s review time for choices that affect conversion.
For sales-video work, follow the [direct-response editing rule](../../../../.claude/skills/_shared/VIDEO-RULES.md#direct-response-video-editing). Preserve the approved delivery, make routine proof decisions in the edit and use Dan’s review time for choices that affect conversion.

Apply the shared “Study details do not hold up approved edits” rule: preserve approved lines, close resolved study questions in the packet and queue, and continue production without another citation or pickup gate.

When establishing Dan’s Six Pack Shortcuts or SixPackAbs.com channel history, use the [two-shot desktop YouTube credibility standard](../../../../.claude/skills/_shared/VIDEO-RULES.md#sixpackabscom-channel-credibility): Dan speaking, then Dan exercising shirtless, with genuine view and subscriber counts visible in both.

For transformation photos, use the framing, live-camera break and first-person labels in the shared VIDEO-RULES.md section “Transformation photos in every video edit.” Check each subject’s centering, arm room and visible clothing in the rendered card.

For scenes that warrant disclosure, use the [shared wording and placement](../../../../.claude/skills/_shared/VIDEO-RULES.md#ai-generated-scene-disclosures) on the finished composition.

Choose the next review milestone using [daytime and overnight review pacing](../../../../.claude/skills/_shared/PRE-RENDER-APPROVAL.md#daytime-and-overnight-review-pacing). Apply it when starting, resuming and before pausing an edit. Check the [overnight rule](../../../../Docs/rules/video-editing.md#overnight-editing-and-provisional-motion-tests-dan-2026-12-17) before stopping on frames, including an unanswered evening request. Finish the full review cut once critical decisions such as new backgrounds and counters are settled. This timing takes precedence over older routine approval stops below. Respect explicit holds and required permissions.


Follow the [review handoff](../../../../.claude/skills/_shared/VIDEO-RULES.md#send-every-review-round-to-the-requesting-chat) for every reviewable round, including a separate worker on either Mac.

## Proposed spoken-line cuts: full transcript with strikethrough (Dan, 2026-12-02)

Whenever proposing spoken-line cuts, trims, or cutdowns (to fit a Short under 66 s / 60 s, tighten a Short from long-form, or trim an ad, long-form video, or VSL), **always paste the full continuous word-for-word transcript and mark every proposed deletion inline with strikethrough** (`~~cut text~~` in Markdown, `<del>...</del>` on HTML review pages), never just timestamp bullets or isolated snippets. Put the concise runtime math (current length, seconds cut, `1.0x` length, and accelerated speed/length if speeding up) directly below the transcript. Applies across Claude, Codex and Antigravity (`AGENTS.md`, `_shared/VIDEO-RULES.md`, memory `proposed-cuts-full-transcript-strikethrough`).

## Video editing task names (Dan, 2026-12-12)

Use the [shared video editing sidebar naming rule](../../../../.claude/skills/_shared/VIDEO-RULES.md#video-editing-task-names-dan-2026-12-12) at the start of an editing or review task. Support work within an existing edit keeps that task's name and round.

## Edit slot first (Dan, 2026-10-21)

At most 5 edits (Claude and Codex together) do production at once. Before this edit's first production step
(render-queue job, AI generation, build) and on every resume, run `python3 .claude/skills/_shared/editcap/editcap.py
acquire <JOB> --title "<title>" --type <LFC|SFC|SFL|AD>` from the project folder. Exit 3 = waiting: no rendering,
generating, building or spending (read-only prep is fine). Report the queue position and wait in the requesting chat for the existing job to advance. Review page up or stopping for
Dan: `editcap.py release <JOB> --review`. Edit finished: `editcap.py release <JOB>`. Rule: [VIDEO-RULES.md](../../../../.claude/skills/_shared/VIDEO-RULES.md),
"Active edit cap"; tool: `.claude/skills/_shared/editcap/README.md`.

## Current shared editorial rules (Dan, 2026-10-16)

Read the live project [VIDEO-RULES.md](../../../../.claude/skills/_shared/VIDEO-RULES.md) before the historical recipes. In every new first round, including studio footage, show colour and level-matched voice options; offer the broad, entertaining AI clip selection described there; use title capitalization for new graphic copy with rare all-capital emphasis. An internal audio ranking is not a substitute for Dan's audition options. If he requests text ideas before frames, keep that order. Preserve source-specific locks and the existing frame/motion approval gates.

## Shared HyperFrames graphics (2026-10-03)

For every new build or graphics revision, read the project's [shared HyperFrames method](../../../../.claude/skills/_shared/hyperframes/README.md). Lower thirds, before/fact cards, 3A side lists and cycles use that folder through `from_plan.py`, the shared `composite.py` and `checks.py`, pinned to **hyperframes 0.8.97**. Do not copy or fork its templates. `orglib` and `modern_graphics` panels are superseded for those four kinds; historical recipes remain reproduction records.

Cut first, map the finished words, and store graphics as data in `plan_resolved.json`. Resolve graphic in/out and every part from spoken phrases, never hand-picked whole seconds. Use the maintained Codex integration `scripts/video/hyperframes_graphics.py` for build, per-frame composition and verification. The RO-10 recipe in `.claude/skills/longform-edit/reference/ro10/` is the framing/build reference. New-video adapters copied from older recipes must replace their old panel path with this integration before rendering.

Record each graphic's template, generated config, text and `driven_by` words in the edit sheet, then run the shared sheet validator. Vertical and square adaptations redraw the same configs with shared `vertical.py` / `square.py`. Kinds without an approved template stay on `softblue.py`; new templates need their own graphic-lock approval. Preserve approved videos, source-specific picture/audio, captions and delivery gates. Check actual composite frames for arms, face and colour before presenting them.


## Default jump-cut and junk-footage QC (Dan, 2026-09-29)

Follow [the shared cut-continuity and junk-footage pass](../../../../.claude/skills/_shared/CUT-CONTINUITY-QC.md) during source selection, before approval previews, and on the exact final candidate. Inventory and inspect every actual join, including reused composite internals. Fix uncovered presenter jumps with distinct fixed wide/tight cuts or complete approved clip cover, then inspect all repaired boundaries. Verify unscripted sounds, empty lead-ins, unnecessary pauses and camera-away resets against the actual source before removing them. Preserve complete words, normal breaths, teaching action, approved framing/color/audio and all still/frame, motion and full-render approval gates. Use native consecutive frames plus moving/audio context; detector scores, sparse sheets and ASR alone are insufficient.


For complex generated scenes, apply the [human performance check](../../../../.claude/skills/_shared/VIDEO-RULES.md#realistic-human-performance-in-complex-ai-scenes) to the moving shot in the edit. Regenerate visible failures in skin, weight transfer, contact or background behavior before presenting the shot.

## Scene-content and freeze review (Dan, 2026-10-09)

Follow section 5 of the Abs By AI project's `.claude/skills/_shared/CUT-CONTINUITY-QC.md` before assembly and on the exact final candidate. Check required scenes against independently approved components, not references extracted from the candidate or a suspect flattened parent. Review every `scan.frozen` entry, including declared graphic spans, and record the actual static asset or open defect. Compare every pickup entry/exit in moving original and candidate context. A missing required phone/image, accidental talking-head hold or same-framing hand/pose reset remains open even if inherited or declared. Reused identical evidence cannot preserve a contradicted judgment. Keep incomplete checks and existing automated gate failures explicit.


# Edit a filmed Abs By AI ad

Run assigned Neon High reviews and retries automatically. Never ask Dan for permission to review. See [Automatic Neon reviews](<../../../../Docs/rules/video-editing.md#automatic-neon-reviews-dan-2026-12-14>).

Use this project's accepted original-ad components, with the source-specific limits preserved. Canonical private sources live in `Media/codex-video-trial`; this discoverable skill is an adapter over the existing production code, not an alternate audio chain or quality gate.

Use **Soft Blue Light for all new or revised graphics** and the approved **Motivation format for all lower thirds**. Read the [current graphics standard](references/shared/standards.md#approved-graphics-and-layout-standards-updated-2026-09-26) before choosing graphic components. This overrides older ad palettes and olive/white graphic recipes; preserve source-specific audio, camera color and caption rules.

1. Read [shared standards](references/shared/standards.md) and [ad workflow](references/workflow.md). Confirm the script, raw footage, requested formats and ownership. One editor owns planning through self-QA; one independent reviewer enters only after a complete candidate exists. Do not add recurring planner/supervisor loops. Routine take/graphic choices are delegated in the Codex trial.
2. Choose the accepted recipe through [the registry](references/recipes/recipe-registry-v1/recipe.json). Preserve Ad 1's accepted sound/color, but exclude its four known picture errors. Calibrate microphones, color and framing for new footage.
3. Create the per-video manifest and scene map using [the runner guide](references/runner.md). Keep one short authoritative list of requested changes and approved elements to preserve. For a near-final revision, treat that change list as exhaustive and protect approved elements with hashes or decoded-frame evidence. Check the spoken claim, person, action, before/after role, demonstrative referent and label treatment before rendering.
4. Follow the [complete pre-render approval workflow](references/shared/standards.md#approval-before-a-full-render). Show the first 30 seconds for color/audio and opening approval, every graphic with surrounding speech, clips in context and authorized AI start/end frames. Lock all graphics and finished clips before full assembly; reuse unchanged approvals or an explicit sample waiver. Pending choices stay in the plan or isolated auditions, not a full placeholder film.
5. Run preflight in an isolated directory. Reuse fingerprint-matching scenes, accepted audio, transcripts and assets. After approval, insert the exact approved choices and rebuild only affected scenes/layers/joins. Submit long renders to the existing edit queue, save the packet and keep the requesting chat attached through review delivery.
6. Remove every placeholder before delivery. After editor self-QA, obtain one independent full-candidate review with one consolidated verdict. Keep all exact-file gates and full picture/audio review requirements. Report the revision number, provider charges and available editor/reviewer usage; mark measurements unavailable when the runtime does not expose them.

For format adaptation, cutdowns and specifically filmed short-form, read [workflow boundaries](references/shared/workflow-boundaries.md). Do not silently add formats, publish a trial, or claim the small replay proves a new full-film edit.

## Standard 9:16 centering (Dan, 2026-10-03)

For every vertical talking-head build, read the shared section **Vertical talking head: land on him, then hold** in `.claude/skills/_shared/framing-motion.md` in the Abs By AI project. Use its shared `.claude/skills/_shared/cut/landing.py`, never a private smoother.

1. Split at every picture cut, punch-in and return from graphics. Never smooth across cuts.
2. Land exactly on his measured head centre on the first frame. Measure the actual cut frame.
3. Hold while he is within 3.3% of crop width of centre.
4. Outside it, follow only to the band edge, eased over 0.75 seconds, capped at 28% of crop width per second.
5. Takes wandering less than 6.6% of crop width keep one first-frame-anchored centre.
6. Never recenter the exit.

Call `landing.vertical_track(n, raw_head_x, picture_segments, crop_width, fps)`. This uses `landing.track` with scaled 170/608 speed, 40/608 fixed range, 20/608 tolerance and k=3. Report total crop travel, p90 pan speed, time moving, and median/maximum head distance from centre via `landing.motion_stats`. Inspect actual cut landings and head clearance at the original frame rate. These instructions supersede any continuous vertical recentering or unconditional fixed vertical take in older recipes. Square rules, static horizontal framing and the delivery gate remain unchanged. Approved videos stay untouched.

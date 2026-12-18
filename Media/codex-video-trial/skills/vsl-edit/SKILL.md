---
name: vsl-edit
description: Edit or revise Abs By AI website video sales letters from filmed footage using detailed asset approval rounds before a full render. Use for website VSLs with a sales story, proof, product demonstration, offer and CTA. Organic teaching videos, paid ads and speed or aspect changes to an approved master use their own workflows.
---

For every edit, run the [smudge check](../../../../.claude/skills/_shared/smudge/README.md) on new and reused layers before compositing. Inspect the actual export in motion in every framing and record coverage in the existing review.

For any smoothie promise, use the [approved sip and smile or a similar shot](../../../../Docs/rules/video-editing.md#smoothie-promises-dan-2026-12-15).

**Round 1.** If anything sits on a virtual counter, [compare many realistic setups first](../../../../Docs/rules/video-editing.md#first-round-realism-for-virtual-counters). After required intake and admission, make this the first creative task. Give every option maximum effort on the actual footage. Preserve approved setups unless a change is requested.

**Technical reuse (2026-12-15).** For authorized edits use .claude/skills/_shared/production/README.md at intake and before export. Start retained native ranges when known, use verified intermediates and keep every admission, approval and independent review. Only Dan starts rounds.

For Abs By AI, first read `Docs/rules/video-editing.md` from the project root.

For high-priority edits with difficult or connected actions, use the [complex motion review template](../../../../.claude/skills/_shared/CRITICAL-MOTION-REVIEW.md). Apply the [presenter and photo checks](../../../../Docs/rules/video-editing.md#presenter-and-photo-checks) before choosing a before image or adding an AI label.


For transformation photos, use the framing, live-camera break and first-person labels in the shared VIDEO-RULES.md section “Transformation photos in every video edit.” Check each subject’s centering, arm room and visible clothing in the rendered card.

For sales-video work, follow the [direct-response editing rule](../../../../.claude/skills/_shared/VIDEO-RULES.md#direct-response-video-editing). Preserve the approved delivery, make routine proof decisions in the edit and use Dan’s review time for choices that affect conversion.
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


## Scene-content and freeze review (Dan, 2026-10-09)

Follow section 5 of the Abs By AI project's `.claude/skills/_shared/CUT-CONTINUITY-QC.md` before assembly and on the exact final candidate. Check required scenes against independently approved components, not references extracted from the candidate or a suspect flattened parent. Review every `scan.frozen` entry, including declared graphic spans, and record the actual static asset or open defect. Compare every pickup entry/exit in moving original and candidate context. A missing required phone/image, accidental talking-head hold or same-framing hand/pose reset remains open even if inherited or declared. Reused identical evidence cannot preserve a contradicted judgment. Keep incomplete checks and existing automated gate failures explicit.


# Edit an Abs By AI website VSL

Run assigned Neon High reviews and retries automatically. Never ask Dan for permission to review. See [Automatic Neon reviews](<../../../../Docs/rules/video-editing.md#automatic-neon-reviews-dan-2026-12-14>).

Use the WV-01 website video process: develop the sales presentation in small, reviewable rounds; get Dan's approval for material creative assets; render the complete film only after those choices are locked. The number of rounds follows the work. A long VSL can justify many rounds, while a revision reuses everything already approved.

## Start with the brief and standing rules

1. Read the project's [video rules](../../../../.claude/skills/_shared/VIDEO-RULES.md), [pre-render approval workflow](../../../../.claude/skills/_shared/PRE-RENDER-APPROVAL.md), [graphics standard](../../../../.claude/skills/_shared/GRAPHICS-STANDARDS.md), [cut and junk-footage QC](../../../../.claude/skills/_shared/CUT-CONTINUITY-QC.md), and [edit queue rules](../../../../Handoffs/video-editing/00-RULES.md). Read the job brief, latest handoff, decisions file and existing source map before changing a revision.
2. Confirm the page, audience, offer, recorded CTA, requested versions and deliverables. Build a speech-to-scene map that carries the viewer from the desired result through personal connection, mechanism, visible proof and product use to the offer and next step. Use the [reusable VSL structure](../../../../Handoffs/video-editing/WV-01-EDIT-PLAN-20260924.md#11-reusable-vsl-template-for-future-website-videos) as a planning reference, not a fixed script or runtime. Keep the video promise, on-screen offer and page CTA aligned.
3. For a revision, list the exact requested changes and the shots, graphics, audio, timing and subtitles they affect. Record the approved elements to preserve. Check the hashes of locked assets before reusing them. Work in a new round directory; never overwrite a reviewed round or apply an earlier cut twice.

## Approval rounds before the full render

Use one focused round per session, with a decisions file and handoff. The VSL-specific rule is explicit approval of material assets and integrated scenes before the full render. Do not impose a fixed count of rounds or Dan decisions on a website VSL. Group routine checks and clear choices so review stays manageable, but let Dan decide the opening, consequential graphics and copy, product demonstrations, proof clips, AI motion, offer treatment and CTA when these are new or changed. Keep approved assets locked unless he reopens them.

1. **Look and opening.** Show comparable frames and moving samples for source-specific color, crop and audio. Confirm the opening concept and treatment. Reuse a locked look for a revision unless Dan asks to change it.
2. **Graphics.** Use the approved Soft Blue Light system. Show each new or changed graphic as a still on its real graded frame, with exact text, output time and speech before, during and after it. Check phone readability and clearance over the full shot. After the still is approved, show its moving entrance, reveal and exit in context. Reuse unchanged graphic components.
3. **Footage and demonstrations.** Show the exact trim and crop of each material photo, stock clip, app demonstration and proof scene within surrounding narration. Check [VSL casting](../../../../Docs/rules/video-editing.md#casting-for-customer-scenes-2026-12-13) for every option. Get Dan’s action and frame picks before motion except for the private overnight tests above. Review all motion in context. Track generation costs across rounds.
4. **Integrated opening and close.** Show the finished first minute with approved audio, graphics and clips, plus any separately affected offer or CTA tail. Revisions should show only changed sections and joins. A labelled placeholder may appear in an opening review where the shared rules permit it; it never authorizes a complete placeholder film.
5. **Full-film authorization.** Confirm that all required choices are locked and Dan has approved moving to the complete render. Preserve requested deferrals between versions. A full render is the final assembly step, not an early draft used to discover the visual style.

Every review packet states what is locked, what changed, what Dan needs to decide, and the precise files being reviewed. Record his words, approval scope, file paths and hashes. Close each round with a concise handoff and ready-to-paste next prompt; stop while awaiting a decision rather than polling.

## Full candidate and delivery

Build from the locked components. Inspect the entire picture and audio in order, every native cut and repaired join, source junk, graphic timing, phone readability, subtitles, offer wording and the complete final CTA. Run the current audio and website delivery gates on the exact file to be delivered. Obtain one independent full-candidate review. Fix confirmed defects and rerun checks affected by a change. Report any remaining gate failure as a failure even if Dan accepts the creative choice.

Deliver the full master, a phone-friendly review copy, subtitle sidecar, recipe or source map, decision record, checks and known exceptions. Record provider costs. Mark a video finalized only after Dan approves the complete candidate. Uploading, website installation and publishing are separate tasks; leave any paused dispatcher paused unless Dan directs otherwise.

## Standard 9:16 centering (Dan, 2026-10-03)

For every vertical talking-head build, read the shared section **Vertical talking head: land on him, then hold** in `.claude/skills/_shared/framing-motion.md` in the Abs By AI project. Use its shared `.claude/skills/_shared/cut/landing.py`, never a private smoother.

1. Split at every picture cut, punch-in and return from graphics. Never smooth across cuts.
2. Land exactly on his measured head centre on the first frame. Measure the actual cut frame.
3. Hold while he is within 3.3% of crop width of centre.
4. Outside it, follow only to the band edge, eased over 0.75 seconds, capped at 28% of crop width per second.
5. Takes wandering less than 6.6% of crop width keep one first-frame-anchored centre.
6. Never recenter the exit.

Call `landing.vertical_track(n, raw_head_x, picture_segments, crop_width, fps)`. This uses `landing.track` with scaled 170/608 speed, 40/608 fixed range, 20/608 tolerance and k=3. Report total crop travel, p90 pan speed, time moving, and median/maximum head distance from centre via `landing.motion_stats`. Inspect actual cut landings and head clearance at the original frame rate. These instructions supersede any continuous vertical recentering or unconditional fixed vertical take in older recipes. Square rules, static horizontal framing and the delivery gate remain unchanged. Approved videos stay untouched.

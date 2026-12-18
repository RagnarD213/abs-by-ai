---
name: longform-edit
description: "Edit or revise raw long-form organic footage into a YouTube master. Use for “edit a longform,” rough cuts, flubs, split screens, color, Soft Blue Light graphics or subtitles. Excludes paid ads, website sales videos, extracting vertical Shorts and upload setup."
---

For every video edit, run the [smudge check](../_shared/smudge/README.md) on new and reused layers before compositing. Inspect the actual export in motion in every framing and record coverage in the existing review.

For any smoothie promise, use the [approved sip and smile or a similar shot](../../../Docs/rules/video-editing.md#smoothie-promises-dan-2026-12-15).

**Round 1.** If anything sits on a virtual counter, [compare many realistic setups first](../../../Docs/rules/video-editing.md#first-round-realism-for-virtual-counters). After required intake and admission, make this the first creative task. Give every option maximum effort on the actual footage. Preserve approved setups unless a change is requested.

**Technical reuse (2026-12-15).** For authorized edits use .claude/skills/_shared/production/README.md at intake and before export. Start retained native ranges when known, use verified intermediates and keep every admission, approval and independent review. Only Dan starts rounds.

For Abs By AI, first read `Docs/rules/video-editing.md` from the project root.

## When to use

Turn a folder of raw longform shoot footage into a finished YouTube-ready MP4 —
rough cut (retakes/flubs/dead air removed), screen-recording split screen, color
correction, Soft Blue Light graphics, and a subtitle file. Use whenever Dan asks to edit a
longform video, cut down raw shoot footage, add the screen capture to a video,
color correct a video, add graphics to a longform, or REVISE a longform that was
already cut — even if he doesn't say "/longform-edit". For vertical Shorts use
/shorts. For a fully AI-generated video ad use /make-ad. For upload setup (title,
description, five thumbnails) use /video-setup.


Run [xreview](../_shared/xreview/README.md) on the exact delivery after self-QA and the existing gates. Give the reviewers only the approved brief, checks and delivery. Resolve every merged finding and pass `xreview.py check` before showing Dan. The queue runs the review for unattended edits.

For transformation photos, use the framing, live-camera break and first-person labels in the shared VIDEO-RULES.md section “Transformation photos in every video edit.” Check each subject’s centering, arm room and visible clothing in the rendered card.

Keep the viewer’s reason for watching in focus. Handle routine study details within the edit, following the [shared rule for proof and owner questions](../_shared/VIDEO-RULES.md#direct-response-video-editing).
When establishing Dan’s Six Pack Shortcuts or SixPackAbs.com channel history, use the [two-shot desktop YouTube credibility standard](../_shared/VIDEO-RULES.md#sixpackabscom-channel-credibility): Dan speaking, then Dan exercising shirtless, with genuine view and subscriber counts visible in both.

For transformation photos, use the framing, live-camera break and first-person labels in the shared VIDEO-RULES.md section “Transformation photos in every video edit.” Check each subject’s centering, arm room and visible clothing in the rendered card.

For moving AI scenes that require disclosure, use **Dramatization - AI Generated Animation** in phone-readable gray type centered at the bottom of the generated picture for its full duration. Follow the [shared scene disclosure standard](../_shared/VIDEO-RULES.md#ai-generated-scene-disclosures), including for clips inside other footage. It supersedes older moving-scene label examples.

Choose the next review milestone using [daytime and overnight review pacing](../_shared/PRE-RENDER-APPROVAL.md#daytime-and-overnight-review-pacing). Apply it when starting, resuming and before pausing an edit. Check the [overnight rule](../../../Docs/rules/video-editing.md#overnight-editing-and-provisional-motion-tests-dan-2026-12-17) before stopping on frames, including an unanswered evening request. Finish the full review cut once critical decisions such as new backgrounds and counters are settled. This timing takes precedence over older routine approval stops below. Respect explicit holds and required permissions.


Follow the [review handoff](../_shared/VIDEO-RULES.md#send-every-review-round-to-the-requesting-chat) for every reviewable round, including a separate worker on either Mac.

## Proposed spoken-line cuts: full transcript with strikethrough (Dan, 2026-12-02)

Whenever proposing spoken-line cuts, trims, or cutdowns (to fit a Short under 66 s / 60 s, tighten a Short from long-form, or trim an ad, long-form video, or VSL), **always paste the full continuous word-for-word transcript and mark every proposed deletion inline with strikethrough** (`~~cut text~~` in Markdown, `<del>...</del>` on HTML review pages), never just timestamp bullets or isolated snippets. Put the concise runtime math (current length, seconds cut, `1.0x` length, and accelerated speed/length if speeding up) directly below the transcript. Applies across Claude, Codex and Antigravity (`AGENTS.md`, `_shared/VIDEO-RULES.md`, memory `proposed-cuts-full-transcript-strikethrough`).

## Narration check first (Dan, 2026-11-30)

Before acquiring an edit slot or building any cut, verify that spoken narration exists (filmed talking A-roll, recorded voiceover, or an explicitly approved narration track). If narration cannot be found on the drives or Google Drive, **STOP**, mark the job `blocked` in the Edit Queue, and tell Dan. Never edit or render a silent, music-only or text-card-only video unless Dan explicitly asks for one. Rule: `_shared/VIDEO-RULES.md`, "Never produce a silent video when narration is missing".

## Edit slot first (Dan, 2026-10-21)

At most 5 edits do production at once. Before this edit's first production step (render-queue job, AI generation,
build) and on every resume, run `python3 .claude/skills/_shared/editcap/editcap.py acquire <JOB> --title "<title>"
--type <LFC|SFC|SFL|AD>`. Exit 3 = waiting: no rendering, generating, building or spending (read-only prep is fine);
Report the queue position and wait in the requesting chat for the existing job to advance. Review page up or stopping for Dan: `editcap.py release <JOB>
--review`. Edit finished: `editcap.py release <JOB>` (if it prints `WAKE claude <id>`, send that session the message).
Rule: `_shared/VIDEO-RULES.md`, "Active edit cap"; tool: `_shared/editcap/README.md`.

**Which Mac (two Macs, 2026-11-14).** Before the first `acquire` of a new edit, run
`python3 .claude/skills/_shared/editroute/editroute.py pick <JOB> --kind LFC --round <N>` (`--chroma` for a full
chroma key; `--host m6|m2` only when Dan names one). It prints `m6`, `m2` or `wait` and why. If it names the other Mac,
start the edit there (Claude: new session on the SSH connection `m2`; Codex: `ssh m2 codex exec`) and do no
production here. On the M6, footage comes from the M2 with `editroute.py fetch`; on the M2, review pages open on the
M6 by themselves (same link) and finals go to the M6 with `editroute.py push`. Rule: VIDEO-RULES.md, "Two Macs".
If Dan names a Mac, follow that shared section's **Named Mac and recommendation before starting** rule: recommend a clearly better alternative before production and wait for his choice; never silently switch.
**Every existing-edit resume:** run `python3 .claude/skills/_shared/editroute/resume.py check <JOB>`. If remote (exit 5), keep this original chat as the editor and run commands through `resume.py run <JOB> -- <command>` on the owning Mac, including slot acquisition and build-file reads/writes. Exit 6 means ownership could not be verified: no production until resolved. Never ask Dan to add Mac instructions or start another chat. See editroute/README.md, "Continuing in the original chat".

## Locked tier-list format (Dan, 2026-11-01)

For tier-list/ranking long-forms, read [the RO-23 R3 standard](reference/tier-list-standard/README.md): its full layout and B-roll treatment are approved, with slow locked-arm full-extension ab-wheel action and unobstructed-stomach vacuum corrections mandatory. Audit every reused panel/background.

## Video editing task names (Dan, 2026-12-12)

Use the [shared video editing sidebar naming rule](../_shared/VIDEO-RULES.md#video-editing-task-names-dan-2026-12-12) at the start of an editing or review task. Support work within an existing edit keeps that task's name and round.

> **Image generation: Codex only (Dan, 2026-10-01).** Every still image this skill generates (backgrounds, plates, AI frames, thumbnails, covers, posts, retouch passes) is made with `.claude/skills/_shared/codex-image.sh` on the ChatGPT subscription. Where the steps below name Nano Banana Pro, Gemini, Seedream, FLUX, `gemini-image.js`, `rep-t2i.js` or `replicate-edit.js` for a still image, use the helper instead. Read `.claude/skills/_shared/IMAGE-GENERATION.md` first. AI video motion: VIDEO-RULES "AI video clips: Google Flow subscription first" (2026-10-17), through the background `flow-veo` agent.

Read `_shared/VIDEO-RULES.md` first.

## Audit 2026-10-20: rules that now govern

Older text further down that disagrees with these loses. Each rule lives in `_shared/VIDEO-RULES.md` under the section named.
- Builds: the render queue enforces the build cap; start jobs in the background, no `ps` counts or wait loops ("Video builds: the render queue", 2026-10-20).
- Rounds start automatically; the editor chooses same task or fresh task; new tasks default to the newest stable Sol at high effort ("Video rounds start automatically", 2026-10-20).
- Hair: at least 20 px verified clearance at 1080p on every presenter hold, before any review preview ("Head and hair clearance blocks review delivery", 2026-10-20).
- Stumbles and half-restarted words inside a kept take are cut or trimmed ("Stumbles inside a kept take get fixed", 2026-10-20).
- AI motion: Google Flow on Dan's subscription through the background `flow-veo` agent; paid Replicate only when Dan says rush ("AI video clips: Google Flow subscription first", 2026-10-17). Spend: "Video clip generation budget and frame approval".
- Graphics: Soft Blue Light built from the `_shared/hyperframes/` templates, moving for their whole screen time, in title capitalization ("All new or revised video graphics move in Soft Blue Light HyperFrames", 2026-10-17; "First-round options and AI ideas", 2026-10-16).
- Real photos: "Real photo(s) of me, not AI-generated" ("Real-photo labels include touched-up photographs", 2026-10-17).
- Round 1: playable first-minute draft, colour options and level-matched voice options (studio sets too), every graphic and clip playing in context ("Long-form round 1: first-minute draft and playable context", 2026-10-16).
- Decisions: at most 20 in round 1, 10 or fewer in later rounds ("Organic content approval budget", 2026-09-29).
- Takes: Claude picks them (last clean take by default) and lists them under "What I decided"; Dan hears only flagged groups (memory `take-selection-rule-approved`).
- Sound effects: none on graphics; a low, soft swoosh only on a visible picture transition ("Sound effects on transitions", 2026-10-08).
- No watermark and no AbsByAI.com end mark ("No AbsByAI.com mark at the end of a video", 2026-10-01); the app call to action reuses the RO-06 tour ("The app feature tour beside Dan is approved for reuse", 2026-10-10).
- Opening: plan 0:00 to 0:05 first; a camera open needs a stated reason ("The first 5 seconds get the most effort", 2026-10-08).
- Clips: clip library first, in the order our B-roll, existing AI clip, stock, new AI clip ("Clip library first", 2026-09-29); every B-roll clip colour corrected ("All B-roll is colour corrected", 2026-10-11); never B0437, B0430 (unless showing the mistake), standing-around or between-takes shots (2026-10-11, 10-09, 10-14, 10-16).
- Keep a fresh `frame-reviewer` on every AI frame pair and motion take. Use xreview for the full candidate.
- Voice: start from the +3 dB lift at 120 Hz ("A subtle bass lift on his voice is the standard", 2026-10-12).
- Review copies of 45 s or longer also go in `Videos to Review/`; pages are served with `review_server.py` ("Review videos also go in `Videos to Review/`", 2026-10-08).
- Studio shots: fit supporting media to the TV or video wall. Select a different genuine original at every separate after-photo beat. Check every studio appearance and use the [shared studio rule](../_shared/VIDEO-RULES.md#studio-graphics-stay-inside-the-screen) and [bottom-center disclosure](../_shared/VIDEO-RULES.md#ai-generated-scene-disclosures).
- Green screen: a long-form green-screen film is built the way Reacting To Celebrity Ozempic Transformations R5 was built; read `reference/longform-greenscreen-standard/README.md` first (Dan, 2026-10-30).
- After Dan finalizes: write the one `/video-setup` handoff with five Codex thumbnails, not /youtube-packaging ("Thumbnails: the five, each its own design", 2026-10-13).

## Scene-content and freeze review (Dan, 2026-10-09)

Follow section 5 of the project shared `.claude/skills/_shared/CUT-CONTINUITY-QC.md` before assembly and on the exact final candidate. Check required scenes against independently approved components, not references extracted from the candidate or a suspect flattened parent. Review every `scan.frozen` entry, including declared graphic spans, and record the actual static asset or open defect. Compare every pickup entry/exit in moving original and candidate context. A missing required phone/image, accidental talking-head hold or same-framing hand/pose reset remains open even if inherited or declared. Reused identical evidence cannot preserve a contradicted judgment. Keep incomplete checks and existing automated gate failures explicit.

## Default jump-cut and junk-footage QC (Dan, 2026-09-29)

Follow [CUT-CONTINUITY-QC.md](../_shared/CUT-CONTINUITY-QC.md) during source selection, before approval previews, and on the exact final candidate. Inspect every actual source/picture join, including reused composites, for a presenter jump without a distinct fixed wide/tight cut or complete approved clip cover. Fix uncovered jumps and recheck every boundary the repair creates. Detect and remove confirmed unscripted noises, empty lead-ins, unnecessary pauses and off-camera resets while protecting complete words, natural breaths and teaching action. Native consecutive frames plus moving/audio context are required; sparse scans and ASR alone cannot clear a join or authorize deletion. Keep the current still/frame, motion and full-render approval boundaries. This dated rule supersedes older suggestions that a pose match or audio fade alone clears a naked cut.

## Approval before the full render (Dan, 2026-09-26)

> **FIRST ROUND OVERRIDE (Dan, 2026-10-16, RO-26):** Include the playable first-minute draft, colour-correction options and level-matched audio options in round 1, even for studio footage. Every graphic/photo/existing clip plays with actual narration and 3–5 seconds either side in the shared floating context player. Do not wait for asset approval to build this limited draft; pending AI motion remains presenter footage and is identified on the page. Full-film and AI frame-before-motion gates remain. Read PRE-RENDER-APPROVAL.md’s new first-round override.

> **ROUND METHOD, READ FIRST (updated by Dan, 2026-09-29):** follow [PRE-RENDER-APPROVAL.md](../_shared/PRE-RENDER-APPROVAL.md) and the newer organic approval budget in [VIDEO-RULES.md](../_shared/VIDEO-RULES.md#organic-content-approval-budget-dan-2026-09-29). Never one-shot a video. Inspect every graphic as a still on its real frame and every clip in context, but choose routine assets yourself. Ask Dan only about material uncertain choices: at most 20 decisions in the first approval round, aiming for 10 or fewer in each later round. Show the finished first minute, then the complete film after required choices are locked. New AI clips need start/end-frame approval before motion, and no frame pair reaches Dan before `_shared/framecheck/gate.py --verify` passes it, and no motion take before `_shared/framecheck/clipcheck.py --verify` passes the part used (each: the check plus a fresh `frame-reviewer`; `_shared/framecheck/README.md`). Record Dan's actual decisions with hashes, reuse unchanged approvals, show at most 2-3 options per choice, and close each round per VIDEO-RULES "Video rounds start automatically" (2026-10-20): the editor chooses same task or fresh task. Graphics are [Soft Blue Light](../_shared/GRAPHICS-STANDARDS.md) ([how](../_shared/SOFTBLUE.md)). This overrides older item-by-item approval and one-shot directions below.

## Graphics: Soft Blue Light in every video (Dan, 2026-09-26)

Every new or revised graphic uses the approved Soft Blue Light family, and every lower third uses the Motivation format with a topic that fits the narration. Spec: [GRAPHICS-STANDARDS.md](../_shared/GRAPHICS-STANDARDS.md). Build every new or revised graphic from the `_shared/hyperframes/` templates through `from_plan.py`, moving for its whole screen time, in title capitalization (VIDEO-RULES "All new or revised video graphics move in Soft Blue Light HyperFrames", 2026-10-17). `softblue.py` ([SOFTBLUE.md](../_shared/SOFTBLUE.md)) is for re-exports of approved films only. Older palettes and graphic systems described further down (J2/olive, `motionlib` GREEN/J2AD/MIL/PAPER, graphics rebuilt from Muhammad's) are historical: use them only to reproduce or format-convert an approved export whose graphics are not being revised. Cutting, camera colour, audio, captions and transitions keep the rules below.

For long-form: full-screen cards, lists and photo displays come from the HyperFrames templates (title-card, recap-card, media-card, side-list, analysis-card); lower thirds come from `hyperframes/lower-third/`, on the graded, caption-free base. Step 7's J2 components and the Muhammad pill/title-card rebuild remain for approved legacy revisions only.

**Left-third text/list graphics (Dan, 2026-09-28):** use the approved 3A card in every horizontal video, built with `hyperframes/side-list/` and a fixed presenter position (GRAPHICS-STANDARDS, 2026-09-30 update); squares put the full-width card at the bottom; verticals keep the full-frame camera crop with the card over it at the bottom (locked 2026-09-28); never the card mid-frame over Dan. Spec and references: the 3A section of [GRAPHICS-STANDARDS.md](../_shared/GRAPHICS-STANDARDS.md). Adapt only the heading and points, and show one short contextual sample before a full edit.

> **READ FIRST: [`_shared/EDITOR-CARD.md`](../_shared/EDITOR-CARD.md)** — what Codex's approved C1652 R4 long-form and DS-17 short did that Claude's cuts did not (2026-09-17). Hold them for the whole build; start from the last approved recipe, not a blank directory.

> ## ⚠ RO-05 WAS REJECTED AS UNPUBLISHABLE (Dan, 2026-09-23). Read `_shared/VIDEO-RULES.md` "RO-05 rejection" first.
>
> Claude's salad cut passed the audio gate 13/13 and went through ten revision rounds, and Dan still called it *"not usable"*:
> washed-out colour (mids lifted to 0.38 against Muhammad's 0.22-0.27, saturation low), a synthesised swipe on every transition
> (now banned in `sfxlib`), home-made graphics instead of Muhammad's, no finished-product hook, and punch-ins that cropped hair the
> camera had captured. **None of those is measured by the delivery gate, and all of them decide whether Dan can publish.**
> The order of work is now the ROUND METHOD at the top of this file (Dan, 2026-09-28). The Fable recut that followed this banner
> (grade stills, style board, one 75 s sample, then the full 15-minute cut in one go) was rejected too: *"that intro is fucking
> awful"*, graphics to be redone one by one in Soft Blue Light, grade *"still looks washed out"* at median luma 0.28 / saturation
> 0.33 (push saturation and vividness further, show 2-3 grade options). A recipe video opens ON CAMERA ("What's up guys, today I'm
> going to show you how I make my daily salad"), then cuts to the finished dish and someone eating it, his audio running underneath. The failed build's recipe and lessons: `reference/ro05/README.md`; the from-scratch recut
> handoffs: `Handoffs/handoff-20260923-ro05-recut-fable.md`, `Handoffs/handoff-20260923-ro05-recut-astra.md`.
> The SFX guidance further down ("SFX on transitions", `riser` + `whoosh`) is superseded: never that bright swipe sound, and
> no sound on graphics. A low, soft swoosh on a picture transition is allowed when it works (Dan, 2026-10-08):
> `_shared/VIDEO-RULES.md`, "Sound effects on transitions".
>
> **The from-scratch recut that followed** (grade stills, Muhammad component board, sample packet, then the full cut on one
> code path) and every trap it hit: `reference/ro05-fable/README.md`. Its grade and transition notes still help; a new film starts from the per-set recipe below (ro08, ro12, ro17, ro18, ro20).
>
> **A long film (over about 25 minutes) or the 8/3 kitchen doorway set (2026-10-11):** start from `reference/ro20/` (RO-20, 53 minutes): the plan written in parts by parallel writers with a per-part checker, the keyless Pexels index, parallel lower-third renders, the grade curve for lifted blacks. Read its README first.
>
> **The 7/8 kitchen set, rolls C1484 to C1489 (2026-10-12):** start from `reference/ro08/` (RO-08, one roll; it sits on `reference/ro07/`, whose film Dan approved): the locked colour D and voice 4 for this set, the bass lift sized to this microphone, lower thirds that come on with their first words, and the hidden-retake check on the lav envelope. Read both READMEs first.
>
> **The 9/23 studio set (2026-09-30):** start from `reference/ro12/` (RO-12, review SHIP): the locked WV-01 look, word-anchored graphics, Gemini restart listen, bed/EQ traps, sliver and side-layout rules. Read its README first.
> A 9/23 roll edited after 2026-10-14 starts from `reference/ro17/` (RO-17: roll words mapped without a second ASR pass, per-shot hair
> crop lift, a context clip for every item, named AI pairs with their context on the page, two-at-a-time Codex frames). Read its README.
> Then `reference/ro14/` (RO-14, 2026-10-14): restarts that medium.en folds into one stretched word (level strip + word patch), the
> frame gate and reviewer on waist-up AI frames (people as may_change boxes), and the week, study and picture-list cards.
> The 9/23 set's last film, RO-15 (2026-11-04), is the newest single-roll recipe there: `reference/ro15/` (one roll back on RO-18's
> code, RO-31's round-1 options and blind frames, Pexels CDN downloads, the 17 page faults an independent check caught). Read its README.
> A 9/23 film cut from TWO rolls starts from `reference/ro18/` (RO-18, 2026-10-15): one virtual source timeline for both rolls,
> room tone per roll, the word-map traps after `patch_words.py`, and the AI frame traps (lockstill masks instead of boxes across
> a touched surface, Codex redrawing hair and gloves, people walking toward the camera).

# Editing a longform video from raw shoot footage

Run assigned Neon High reviews and retries automatically. Never ask Dan for permission to review. See [Automatic Neon reviews](<../../../Docs/rules/video-editing.md#automatic-neon-reviews-dan-2026-12-14>).

## Edit queue status — REQUIRED when this video is a job on Dan's edit queue

If the video is on `Handoffs/video-editing/00-MASTER.md` (IDs like `RA-01`, `DS-04`, `RO-02`, `SL-01`, `AV-05`, `AS-04`),
keep its status current on Dan's pinned **Abs By AI Edit Queue** page: `in_progress` when you start building,
`delivered` when the review copy goes to Dan, and **`finalized` the moment Dan says it is finalized / approved** (his
words, never a passed gate). Never set `uploaded` here; that is `/ad-setup` (ads) or `/video-setup` (organic), after
the upload. Procedure (one script call + one `Artifact write_db`): `.claude/skills/_shared/edit-queue/README.md`.

## Default staffing and asset approval

One editor owns planning through self-QA. Besides the fresh `frame-reviewer` on every AI frame pair and motion take (VIDEO-RULES "AI clips that make no physical sense, or do not show the line, never reach Dan", 2026-10-13/14), run one independent xreview round after a complete, placeholder-free candidate exists; do not keep a planner or supervisor active through the build. For clip records, follow [ASSET-APPROVAL.md](../_shared/ASSET-APPROVAL.md) within the complete pre-render approval workflow above. Keep pending slots in the plan or short auditions; do not render a full placeholder film.
For an edit-queue run, schema-1 `placeholders.json` and the queue's `draft_review` → `frames_approved` states are the authority; do not invent a chat-only approval or keep the editor session alive while waiting.

## Square and vertical camera movement — updated 2026-09-16

Read [the shared framing rule](../_shared/framing-motion.md) before choosing crop motion. Keep wider shots steady per shot where possible; track only when a very tight crop needs it. This supersedes any blanket tracking instruction below. For approved-master adaptations, preserve the existing zoom, framing height, edit and audio.

## Standing rule — label Dan's REAL pictures (Dan, 2026-09-11)

Wording, placement (never over his face or abs, measured on the rendered frame) and same-person before/after pairs: VIDEO-RULES "Real-photo labels include touched-up photographs" (2026-10-17), "Label Dan's real pictures" (2026-09-11) and "A before and after picture are the SAME PERSON" (2026-09-12). Label text: "Real photo(s) of me, not AI-generated". Real moving footage gets no label.

Built from one full pass: the **2026-08-03 meal-prep / Macro Tracker tutorial**
(`C1541.MP4`, 5:45 raw → 3:48 finished), taken end to end — bake-off, rough cut,
split screen, color, graphics, subtitles. Dan approved every stage.

**Proven again 2026-08-20 on the 8/14 ab-wheel video — the first cut assembled from FOUR SEPARATE
ROLLS** (`C1630`–`C1633`, 17:27 raw → 8:58). Every generic script here assumes ONE source and
breaks silently on a multi-roll video, because identical timecodes exist in every roll; the
multi-source variants are in `reference/` and are documented in its README. That video also added
the trailing-fricative rule and `tailcheck.py` in Step 3, the bright-outdoor grade in Step 6, and
the clipped-source loudness reality in Step 9.

**Proven again 2026-08-20 on a THREE-VIDEO batch from the same 8/3 shoot** — spray tan
(`C1512`, 30:42 → 19:00), Zepbound update (`C1513`, 40:16 → 30:26) and supplements
(`C1514`, 37:39 → 23:28), cut start-to-finish in one session for **$0.00**. That batch is
where the generic scripts in `reference/` come from: give them a `ranges.py` and a
`chips.py` per video and the rest of the pipeline is unchanged. It also added Step 0.5
(identify the videos before transcribing), three more Whisper-timestamp rules in Step 3,
per-roll grading in Step 6, and the SRT token rules in Step 8.

**Proven again 2026-08-21 on the SPRAY-TAN REVISION — the first cut to get a full
clip-and-graphics pass.** 19:00 -> 18:53 with **95 inserts** (71 Pexels cutaways, 19 J2
cards, 5 before/after panels) on top of the existing 26 chips, so no gap exceeds 18.8 s;
10 % zoom cuts on every join not already hidden by a cutaway; three hallucinated
sentences removed from the SRT. **$0.00** — Pexels needs no key. That round added
Step 5.5 (cutaways and cards), the SRT de-clumping rule in Step 8, and lessons 22-27.

**REBUILT 2026-08-24 after the ab-wheel video was rejected.** Dan on the cut this skill
produced: *"substantially better than what we made — it looks better, it sounds better,
and the graphics are better."* **Seven of the nine techniques the outside editor used were
ALREADY IN THIS REPO, and the video passed 6/6 of the QC anyway.** `motionlib.py` and
`sfxlib.py` had been written in August for exactly this; Step 5.5's coverage rule and
Step 5.6's microphone check were already written down. They were skipped.

> **THE META-LESSON, and it is the reason this skill was restructured:**
> **a quality bar that exists only in prose will be skipped under time pressure.
> If it matters, it fails the build.**
> This is the third time a metric or a rule — not the media — has been the problem.

So every style rule is now **code that fails**, in `reference/qc_style.py`. Run it before
you deliver. It was calibrated on three cuts of the same footage, and it separates them:

| | the editor's 6:58 cut | this skill's rebuild | the cut Dan rejected |
|---|---|---|---|
| gate result | 6 pass / 5 fail\* | **13 pass / 0 fail** | **5 pass / 7 fail** |
| visual changes | 68 (9.8/min) | 109 (15.1/min) | 19 (2.1/min) |
| longest static stretch | 41.3 s | 12.7 s | 79.2 s |
| cutaway coverage | 65% | 58% | 9% |
| voice centred (L/R) | +0.993 | +0.9996 | −0.002 |
| pace | 189 wpm | 188 wpm | 151 wpm |

\* his file is a 854x480 review copy, quieter than target and 0.31 dBTP over — and his
cut breaches Dan's own 30-second rule once, at 5:37. The gate is not "be like him"; it is
the floor below which a cut is not finished.

> ## ⚠ THE ORGANIC HOUSE STYLE IS NOW MUHAMMAD'S, NOT J2 — 2026-08-27
>
> Historical (superseded 2026-09-26 by Soft Blue Light and 2026-10-17 by HyperFrames motion; sound effects by VIDEO-RULES "Sound effects on transitions", 2026-10-08; the ending by "The app feature tour beside Dan is approved for reuse", 2026-10-10). Muhammad stays the reference for colour, audio, transitions and a dynamic bed only.
>
>
> Dan compared Muhammad Arsalan's organic ab-wheel round-2 (Drive
> `1lu_Im9st8XtDNXPnFOhpKyc7IA2Whf_J`) against this skill's 13/13-gate rebuild and
> called his **significantly better** — and the whole gap is in things the gate never
> measured. Dan's stated goal: *"edit all the organic videos and make it look like
> Muhammad did it."* A full reproduction of that cut was built from the raws as the
> proving ground (`/Volumes/Extreme/_edit_work/abwheel/mrepro/`, see its `notes.md`);
> its style system is `reference/orglib.py` (staged from that build).
>
> **The measured style, in order of visual weight:**
> 1. **Branded pill graphics, not label chips.** Poppins Bold; big rounded pills
>    top-center (white pill + olive #768642 text + olive left tab, or olive-gradient
>    pill (141,152,97)→(84,93,55) + white text); numbered chips bottom-left; thin
>    white form-cue bars top-center; frosted stack panels building one item at a time.
>    **Line 2 of every pill reveals with a per-character typewriter fade (~28 cps).**
> 2. **Title cards**: near-black grid field (10,11,5) + corner brackets/deco, olive
>    gradient plate, white BoldItalic caps wiping in with motion blur, key line in a
>    white highlight box. His organic cards DO hold static after the intro (42–53 %
>    static frames measured) — unlike his ads. Don't add pushes his cut doesn't have.
> 3. **Two b-roll registers**: instructional/demo media in a rounded **glow card**
>    (media never upscaled) on the grid field; story beats as **full-bleed cinematic
>    stock**. Whip-pans with real directional blur INSIDE cards; **white/blue flash
>    blooms** (double-pulse envelope) between scenes; SFX on transitions.
> 4. **Workout sets are ~3× time-lapses** with a ⏩ glyph top-right; live demo
>    sections run 1×. (Measured 2.87–3.07× on all four of his sets.)
> 5. **NO burned captions, no watermark** (Dan's explicit call, 2026-08-27) — clean
>    frame, `.srt` sidecar. See Step 8.
> 6. **Punch-ins drift** (1.28→1.31 over a shot = his slow push); wides may hold.
> 7. **Music bed is dynamic** — his LRA 13.6 vs our flat 8.1: the bed swells up in
>    the sets and ducks under speech. A flat constant bed reads as ours, not his.
> 8. End on the product: white field + phone mockup running the real app recording
>    (safe window 3.0–24.5 s — never the "Meet the new you" before/after or email
>    screens), then a YouTube subscribe animation + AbsByAI.com pill.
>
> Kept as history for approved legacy films only.

**Working scripts are preserved in `reference/`. Copy one and adapt; do NOT rewrite
from scratch.** They are in git on purpose: `Media/` and `YouTube Long Form Video
Content/` are git-ignored, and the original `/shorts` V4 pipeline was **lost** that
way once. Keep code here, keep media out.

**Cost: $0.00 for cutting, grading, audio and subtitles.** Local Whisper, static ffmpeg,
open-source analysis; never pay for transcription (Step 1). AI stills are made on the Codex
subscription and AI motion in Google Flow on Dan's subscription; any paid generation follows
VIDEO-RULES "Video clip generation budget and frame approval".

---

## Step 0 — get the footage and know its shape

Find the rolls yourself from the job's Edit Queue entry and the shoot's roll map in memory
(for example `shoot-923-format`, `shoot-1015-format`). Raw rolls are copied to the external
drives and Google Drive; use the local drive copy and download from Drive only when it is missing.

**Download with `curl`, not the browser.** Chrome stalls on multi-GB Drive files
(died at 503 MB in testing). If the folder is link-shared, this works unauthenticated
at ~660 Mbps and resumes:

```bash
curl -sS -L -C - -o "$DEST/C1541.MP4" \
  "https://drive.usercontent.google.com/download?id=<FILE_ID>&export=download&confirm=t"
```

Verify the byte count against Drive's reported `fileSize` before using the file.

**Never download the whole shoot.** The 8/3 shoot was 100+ GB across ~80 files against
~70 GB free. Read durations first — the `.XML` sidecars beside each Sony clip are 2 KB
and contain `<Duration value="FRAMES"/>` plus the exact codec/fps. Pick the one or two
long continuous rolls (the teleprompter takes); the short clips are b-roll.

`ffmpeg`/`ffprobe` are **not on PATH** on this Mac (no Homebrew). Use the static 6.0
builds at `Media/video_edit/bin/`. Symlink them into a dir and prepend to `PATH`.

### Step 0.5 — identify WHICH VIDEO each clip is, before transcribing anything

A shoot folder is unlabelled: 84 clips named `C1444…C1587`. Do **not** guess from
file size or read a whole transcript to find out. Extract a **100-second audio probe**
from every clip over ~55 s and transcribe the probes with Whisper **`base`**
(`reference/probe_identify.py`). Dan opens every take by saying what the video is
("Today I'm going to show you my full supplement stack"), so 40 probes map an entire
shoot in one pass, in minutes, for $0. Only then pull full audio for the chosen rolls.

`-t 100` after `-i` reads just the head of each file, so this costs ~1 % of the I/O
of decoding 118 GB.

**Two ffmpeg-in-a-loop traps, both hit here:**
- **ffmpeg eats stdin** and will swallow a `while read` loop's input, consuming the
  clip list and emitting `Parse error, at least 3 arguments were expected`. Pass
  `-nostdin` (and `</dev/null`) on every ffmpeg call inside a loop.
- **zsh does not word-split unquoted parameters.** `for p in "C1512 1842"; do set -- $p`
  leaves `$1` holding the whole string and `$2` empty. Pipe into `while read a b` instead.

**The long continuous rolls are the talking videos; everything else is b-roll.**
On the 8/3 shoot four rolls over 30 min held four complete videos, and the ~60 short
clips were the kitchen and workout demos.

---

## Step 0.4 — AUDIO: `_shared/audio` is the standard. Pick the lav per file, one chain, one gate, one stamp.

**Jeff's rolls are not stereo. They carry two different microphones**, and using both is the
single worst-sounding thing we have shipped: the 8/3 and 8/14 rolls as a hard-panned pair (lav
right, far mic ~2.6 m away and 7.4–7.9 ms late, polarity inverted on 8/14, left clipped), the 8/28
rolls as FOUR mono tracks (lav `a:1`, far mic `a:0`, `a:2`/`a:3` silent). Carrying both puts a dry
voice in one ear and a roomy, delayed copy in the other, and collapses to a comb filter on any
mono speaker. **It is heard as echo, and no EQ will fix it.** The three delivered 8/3 longforms
were all cut carrying both mics.

**"Right channel" is no longer a rule anywhere — it is WRONG on the 8/28 rolls.** The rule is:

    python3 .claude/skills/_shared/audio/pick_lav.py ROLL.MP4      # -> ROLL.MP4.audio_source.json

It probes every stream and channel, cross-correlates the live candidates within ±20 ms, scores
arrival, floor, post-word decay and clipping, and writes the exact `-map` + filter every build
script reads (`build_graded.py`, `build_split.py`, `build_*_singlemic.py`). It exits non-zero on
ambiguity. Then `voice_chain.py` (Step 5.6) and `audio_gate.py` (Step 7.6); the shared delivery gate
(`audio:stamp`) and `deliver.sh` refuse a file without the gate's stamp. Module README: `.claude/skills/_shared/audio/README.md`.

**Flag to Jeff before the next shoot:** the far mic is opposite polarity on at least one roll, and
the left input has been recorded hot enough to clip. Fix the polarity or drop the second mic, and
lower the gain.


## Step 1 — transcript with WORD timestamps (free)

`reference/whisper_run.py` → local Whisper `small`, word timestamps, **41s for 5:45
of audio** on the M2 Pro. Then `reference/whisper_to_scribe.py` converts it to the
ElevenLabs Scribe response shape.

**Why the converter exists:** it makes `video-use` usable without paying ElevenLabs.
`video-use`'s `transcribe_one()` returns early if `edit/transcripts/<stem>.json`
already exists, so writing a Scribe-shaped file there means Scribe is never called.
Its **unmodified** `pack_transcripts.py` then produces `takes_packed.md`. Verified.

**Do NOT buy an ElevenLabs key for this pipeline.**

---

## Step 2 — pick the beats (Claude picks; Dan hears only flagged groups)

Read the packed transcript, find retakes, flubs, dead air and stumbles, and build the
keep-list. Claude picks the takes (`_shared/cut/takes.py`: the last clean take by default,
memory `take-selection-rule-approved`) and lists them under "What I decided"; Dan hears only
the groups the picker flags "needs a listen", inside the decision budget (VIDEO-RULES
"Organic content approval budget", 2026-09-29).

**Find the ground truth first — it is usually explicit in the audio.** The 8/3 clip
contained three retakes including a verbal one: *"hold on… I'm going to redo that last
bit"* then a slate, *"Rolling."* Grep the transcript for `redo|hold on|again|rolling|
let me start over` before reading anything else. Record the retakes and dead air in a
`ground_truth.json` (see `reference/`) so the cut can be scored objectively instead of
by opinion.

---

## Step 2.5 — THE STYLE PASS IS NOT OPTIONAL. Read this before you cut.

These used to sit at Steps 5.5–8, which is where a session runs out of room, and that is
exactly why they got skipped on the ab-wheel video. **Every one of them is a hard failure
in the shared gate (`_shared/deliver`, the rows `qc_style.py` became).** Plan for them now, not after the cut is locked.

| # | requirement | gate | where |
|---|---|---|---|
| 1 | **The lav track only** (`pick_lav.py`, never a channel number), one shared chain, and the delivered file carries `audio_gate.py`'s PASS stamp. | stamp present, sha256 matches, PASS (L/R ≥ +0.97, comb, EDT ≤ 80 ms, tone, floor, dryness, −14 ±1 LUFS, spread, TP ≤ −1.0, no silence, length) | Steps 0.4 / 5.6 / 7.6 |
| 2 | **Pace.** Remove dead air; cuts must land BETWEEN two spoken words. | ≥ 170 wpm, dead air ≤ 25% | Step 3 |
| 3 | **Punch-ins.** A locked wide shot for nine minutes scene-detects as one cut. | ≥ 4 visual changes/min | Step 5.4 |
| 4 | **Coverage.** No long stretch of the same unbroken shot. | ≥ 40% coverage, longest static stretch ≤ 30 s | Step 5.5 |
| 5 | **Animated graphics** from the HyperFrames templates, not static PNG chips. | (visual-change and coverage gates) | Graphics section at the top |
| 6 | **Music bed**, licensed and ducked. | 2nd-percentile frame level ≥ −52 dBFS | Step 7 |
| 7 | **No burned captions**; `.srt` sidecar beside the master. | `captions:burned` absent, `srt:present` | Step 8 |
| 8 | **Loudness and peak.** | −14 LUFS ±1, true peak ≤ −0.5 dBTP | Step 7.6 |

**The gate measures the FINISHED FILE, not your build plan.** A `spec.py` can claim thirty
cutaways; only the file proves it. That is deliberate — the old QC read `chip_timings.json`
and would happily certify a plan that never made it to the picture.

```bash
python3 .claude/skills/_shared/deliver/gate.py FINAL.mp4 --format longform --plan plan.json
```

(`qc_style.py`'s rows are the gate's `style:*` and `cut:*` rows since 2026-09-11; the fork is deleted.)

### The three failures this gate exists to catch

1. **A dead or duplicated microphone.** Two separate shoots shipped with it (8/3: two mics
   hard-panned 7.5 ms apart; 8/14: the left input dead, SNR 0.6–1.4 dB). Both were
   inaudible to a QC that only measured LUFS. Both reached Dan.
2. **One locked shot for the whole runtime.** 2.1 visual changes per minute against the
   reference cut's 9.8.
3. **A plan that was written and then not built.** Steps 5.5 and 5.6 were correct, written
   down, and skipped.

---

## Step 3 — cut placement: word boundaries PLACE, silence VALIDATES

**This rule was established by a measured bake-off and then REVERSED. Read it before
touching cut points.**

The Phase 1 bake-off compared video-use's rule (cut on transcript word boundaries)
against the `/shorts` rule (snap into measured `silencedetect` silence), with an
identical keep-list so cut placement was the only variable. Result: both produced
**zero pops** (splice discontinuity 1.09–1.20× control, well under the 3× threshold)
and both hit −14.5 LUFS. But:

- **Silence-snapping CLIPPED THE OPENING WORD on 17 of 20 segments.** Worst case,
  *"Take a good shot of that."* rendered as *"of that."* — the in-point was 1080 ms late.
- **Cause:** `silencedetect` only ends a silence when level rises above the threshold
  (`-32dB`), but soft word onsets ("Take") *begin* below it. So `silence_end` already
  sits inside the word.
- It also dragged one out-point **1.56 s backwards**, silently dropping a clause, because
  no measured silence existed near the intended cut and the search window was ±1.6 s.

**The rule that ships:**

```
in-point  = first word's start − ~120 ms pad
out-point = last word's end + ~80 ms, may snap to silence (safe direction)
then ASSERT each edge is inside, or within ~80 ms of, a measured silence.
If not, keep the word boundary and FLAG the join. Never let the search reach
more than ~400 ms — at ±1.6 s it drops content silently.
```

Word boundaries still come from Whisper, which lies: it emitted **3 zero-length word
timestamps out of 882** (`'set.'` at 305.00–305.00), leaving one edge 190 ms short of
the real word end. That is exactly what the silence *assertion* catches. Use both — one
places, one checks.

**Three more Whisper-timestamp traps, all paid for on the 8/19 invest-health cut
(69-min roll, 98-range EDL — builder preserved as `reference/build_edl_investhealth.py`):**
1. **A CLUSTER of zero-length words is hallucinated text — never cut inside it.**
   Whisper emitted "not just a lot of stuff. And" as six zero-length words where the
   audio contains no such phrase; a different cluster around "Just electricity" carried
   garbage boundaries, and cutting on them rendered *"utility, tricity"*. When the words
   around a planned cut are degenerate, keep the region contiguous (a half-word
   self-correction in the audio beats a clipped joint) and listen-QC it.
2. **A stretched first word (>0.8 s) means Whisper folded the pre-retake pause INTO
   the retake's first word** — an in-point at `word.start − 0.12` lands mid-pause or
   clips the aborted take. Refine: last `silence_end` inside the word span − 0.10.
3. **Clamp every in-point to the previous word's end.** The −0.12 pad otherwise bites
   the tail of the CUT take's last word and puts an audible fragment at the segment head.
   Symmetrically, an out-point snapped forward must never cross the next word's onset.
4. **Do NOT clamp the in-point to a STRETCHED previous word.** Rule 3 backfires when the
   preceding word is itself stretched: Whisper set its `end` to the *next* word's onset,
   so clamping there starts the beat 10–20 ms INSIDE the word you meant to keep. Skip the
   clamp when the previous word's duration is > 0.8 s.
5. **A stretched LAST word is the mirror of trap 2 — its `end` is equally fake.** An
   end-based filter then drops the word entirely and the out-point lands on the word
   *before* it, clipping real speech ("…it should be nearly" instead of "…nearly
   painless"). Admit a stretched last word on its START, then snap the out-point to the
   first measured silence ≥ 0.25 s after that start.
6. **Measured silence outranks Whisper's claimed next-word onset.** Whisper has no
   silence model and routinely starts the next word early; clamping the out-point to that
   claim chops the tail off the last KEPT word ("nothing." cut 0.2 s short because "But"
   claimed to begin 0.12 s before the measured silence did). If the out-point already sits
   inside a measured silence, the silence is ground truth — skip the clamp entirely.

7. **A trailing FRICATIVE is the mirror of the soft-onset trap in rule (1), and `silencedetect`
   at −30 dB cannot see it.** On the 8/14 ab-wheel cut, "…beats crunches." had a −30 dB silence
   starting at 25.70 s, so the out-point at 25.75 passed every assertion — and the finished render
   said **"crunch"**. Re-measured at −45 dB, speech actually runs to 25.99: the unvoiced "-es" sits
   *between* −30 and −45 dB. Whenever the **stretched-last-word** rule fires and the word ends in
   s / sh / f / th / ch, snap the out past the −45 dB boundary (`reference/sil45.py`), or set it by
   hand with `rawout`. **Do NOT promote −45 dB to a general assertion** — on outdoor footage almost
   nothing is that quiet, and a blanket −45 dB audit on this video flagged 19 of 36 edges, nearly
   all room tone.

All six rules are implemented in **`reference/build_edl_generic.py`**, which takes a
`ranges.py` of approximate `(start, end, beat)` triples plus the grade and source path,
resolves every edge, prints the head/tail text of each beat, and **flags** every edge it
could not place in silence. Read the flags: on this batch they caught six genuinely
clipped words across three videos, and the rest were benign Whisper inflation.

**Re-transcribe EVERY beat's tail from the finished render, not just the flagged ones**
(the shared gate's `compliance:script_fidelity` row re-transcribes the FINISHED render and diffs it against the
script; `tailcheck.py`, its per-video ancestor hardcoded to the ab-wheel build, was deleted 2026-09-16). It is the
only check that sees a clipped trailing fricative, and on the ab-wheel cut it found the one real defect among 18
beats after every other metric passed.

**The window MUST extend ~1.5 s PAST the join.** Ending it at the join truncates Whisper's audio
and it silently drops the final word — that produced **7 false "last word missing" reports** on a
clean cut. The same truncation makes Whisper *stutter*: a 6 s window that ended mid-phrase
reported "So I'm going to run you. So I'm going to run you." and read as a doubled take; an 11 s
window over the identical audio was clean. **With trailing context the real signature is
different — the word is PRESENT but mis-spelled** (crunches → crunch).

**Validate flagged joints by transcribing 6 s of the FINISHED render around each one**
(qc script does this) — it caught the clipped joint that every duration/loudness metric
missed. Also: the full-roll transcript can *miss real words* inside a stretched-word
pause (a whole "a maid service" surfaced at a joint that looked like residue but was
genuine speech) — judge joints by the re-transcription, not by the source transcript.

## Junk-footage detection — run ALL of these before calling a cut done

**Also the 2026-10-20 stumble check:** every word over about 0.5 s inside a kept phrase and every
intra-phrase gap over about 0.4 s, in the first minute and at take joins (VIDEO-RULES "Stumbles inside a
kept take get fixed"). The thresholds below miss these.

Dan reviewed two rounds of the 8/19 invest-health cut and found junk both times.
The giveaways he listed: looking away from camera, immediately repeating the previous
take's line, adjusting glasses, >1 s pause then repeating, drinking, burping, drifting
off-center. Lessons that became mandatory passes:

1. **Pause-capper** — tighten every hold ≥1.3 s inside kept ranges to ~0.5 s
   (keep 0.30 s tail + 0.20 s lead-in). Use THREE detectors together, because each
   misses cases: `silencedetect -32dB` (defeated by kitchen room tone), word-timestamp
   gaps ≥1.5 s, and **stretched words ≥1.5 s** (Whisper folds the pause INTO a word —
   keep 0.65 s for the spoken word, cut the rest). Auto cuts must never merge across a
   hand-placed EXTRA_SPLIT — a merged cut swallowed a retake once.
2. **Re-transcribe every stretched-word region FROM SOURCE AUDIO** before cutting near
   it. A 4 s "word" at 527 s turned out to contain an entire aborted take ("deal with
   if you don't kee—") followed by its retake — invisible in the full-roll transcript.
3. **Phrase-level repeat scan, not sentence-level.** Sentence-fuzzy-matching found no
   repeats while Dan found several: "all kinds of problems" twice in 8 s, a doubled
   Oura-ring introduction. Scan for repeated 3-5-word shingles within a ±30 s window
   across the KEPT timeline and inspect each hit; his rhetorical repeats (anaphora)
   are deliberate, re-INTRODUCTIONS of the same item are junk.
4. **Visual junk pass**: 1 fps contact sheets around every joint and every capped
   pause — look for off-center framing, look-aways, glasses adjustments. The 14:30
   junk (off-center recomposure while already talking) had NO audio signature.
5. **Zoom cuts must be ≥10%.** A 6% alternating punch-in still read as a jump cut to
   Dan wherever his posture shifted between takes. Anchor each crop to the measured hair
   top with at least 20 px clearance at 1080p (VIDEO-RULES "Head and hair clearance blocks review
   delivery", 2026-10-20).
6. Shell hygiene that burned an hour: piping the EDL builder through `grep` swallowed
   its traceback and a **stale edl.json rode through a full re-render**. Run builders
   bare with `set -e`, and verify the changed range values in edl.json before
   rendering.
7. **Cut the whole repeated SENTENCE, not the aborted take inside it.** v2 cut only the
   flub out of "There's all kinds of problems that you have to deal with [abort] if you
   don't take care of your health." — and Dan flagged it again, because the *sentence*
   restates "all kinds of problems" from 6 s earlier. When a phrase-repeat hit is a
   restatement, the fix is to delete the restatement, not to clean up its delivery.
8. **A cut point Whisper says is impossible may still exist — measure the envelope.**
   Dropping "if you're middle class." meant cutting between "in" and "if", and Whisper
   had them butted at 3058.20/3058.21 with no gap. A 20 ms RMS profile (`-45 dB` floor)
   showed a real 0.12 s trough at 3058.13–3058.25: speech ends, then "if" starts at
   −27 dB. `silencedetect` never reports a gap that short. Profile the region before
   concluding a word can't be dropped.
9. **The SRT must drop words that STRADDLE a new cut, or the caption shows deleted
   speech.** `to_render()`'s ±0.02 s tolerance mapped the first word of a deleted
   sentence ("Your" from "Your three options are…") and the last word before a deletion
   ("if"), so the captions read text that is no longer in the audio. Map a word only
   when its **midpoint** is strictly inside a kept range.
10. **Never ship a political term Whisper invented.** It renders "GLP-1" as "GOP"
   throughout. Keep a brand/drug fix table in `make_srt.py` applied to the JOINED cue
   text (so multi-token names like "Aura ring" → "Oura Ring" are caught) and assert the
   forbidden strings are absent from the written SRT before the run exits.
11. **The <0.20 s "artificial mid-speech split" test is a PROXY — measure the notch
   before re-rendering.** It flagged two joins on v3. A 2 ms RMS envelope put their
   notches at 14.0 and 19.6 dB below the local median, against a 50-sample control
   distribution of p50 **18.6** / p90 **35.9** dB at ordinary non-join points — i.e. both
   joins were quieter-than-average dips, and re-transcribing them returned clean
   continuous speech. Fail on a **measured notch above the file's own p90**, and use
   **≥40 controls**: at N=6 the ceiling swung from 18.4 to 165.9 dB between seeds and
   produced a false failure. Same lesson as the splice metric — verify the metric first.
12. **Third-party b-roll: expect only 360p from YouTube.** Every DASH format for the
   Bryan Johnson clip 403'd at ~8 % of the download across every client and chunk size;
   only the `android` progressive 640×360 completed. Size the insert to the source
   (600×338 window, a slight DOWNscale) instead of blowing a soft 360p frame up to a
   large PiP. `composite.py` grew a `video_pip` overlay kind (placed at x,y instead of
   0:0) plus a separate full-frame PNG carrying the olive frame and the persistent
   "Bryan Johnson / YouTube" attribution.

## Cut-downs: deriving a shorter variant from an APPROVED edit

Proven 2026-08-21 on the invest-health video: **53:15 approved → 43:31 conservative +
28:25 sub-30**, ~260 new cut points, one render each, $0.00. Scripts are
`reference/cutdown_*.py`; `cutdown_cutlib.py` is the engine.

13. **Subtract intervals from the approved `edl.json`. Never re-derive the cut.** The
   variant builder loads the shipped EDL, subtracts resolved deletion spans, drops any
   leftover sliver under ~0.6 s, and re-applies zoom parity. Every approved decision —
   ranges, pause-capper, EXTRA_SPLITS, out-overrides, grade, `fps` — rides through
   untouched, and the diff you review is only what the variant removes.
14. **Resolve prev/next against KEPT words only.** A deletion that swallows a whole
   approved range sits next to source words that were ALREADY cut; using the raw word
   list picks a join Dan will never hear, and makes non-overlapping deletions look like
   they collide. Merge deletions that resolve into each other and re-resolve the union.
15. **Snap every edge to a SENTENCE boundary, not just to silence.** Dan speaks
   continuously — on this roll 49 of 180 first-pass edges had no measured pause at ANY
   threshold within the search window. Scoring sentence-end far above pause-present
   (6 vs 2) and searching ±8 kept words fixed both problems at once: a cut-down reads
   as writing rather than as an edit, AND the edge lands in real silence. Cap the shift
   per cut (`snap=(head, tail)`) for the few cuts that must stay word-exact.
16. **The snapper will happily produce a grammatical wreck — read every join.** Printing
   9 kept words either side of each join surfaced ~30 broken joins out of ~260 that all
   automated checks passed: orphaned "I'm not.", a dangling "But even if…", "such as
   rent. I'm ]|[ I'm talking about…". There is no metric for this. Read them.
17. **Protect chip anchors by ASSERTION, not by interval overlap.** "This cut interval
   overlaps the chip's 6.4 s window" false-alarms every time a cut merely ends where a
   chip's sentence begins. Assert instead that each chip's source time still falls
   inside a kept range of the finished EDL — exact, and it correctly reported the ONE
   chip legitimately dropped with its section.
18. **A cut-down's targets collide with the never-cut list — say so, don't quietly
   obey one.** The sub-30 beat map asked for 45 s of the restaurants section whose
   AbsByAI plug alone is 43 s, and 50 s of a 64 s outro marked "conversion, light touch".
   Both targets were computed without the protection. Keep the protected material,
   land over target, and flag the contradiction.
19. **`silencedetect` at −45 dB is not a fallback — the room tone is often above it.**
   At three suspected clipped fricatives on this roll, −45 dB reported no silence at
   all. Build the whole-roll −45 dB map anyway (one pass, seconds) to PLACE edges where
   it does see a trough, but expect to fall back to a 10 ms RMS envelope.

### Revision lessons (spray-tan rev 1, 2026-08-21)

22. **A per-range `vf` that changes PIXEL FORMAT changes the whole frame, not just
   your box.** The deodorant fix as `format=gbrp,geq,format=yuv420p` was measured
   end-to-end against an identical render without it: **~560,000 pixels changed
   OUTSIDE the box, max delta 199.** That is the yuv->rgb->yuv chroma round trip, and
   it would have made six beats visibly different from the other 38. Two fixes,
   both needed: apply the effect as an **alpha-masked patch** (`split`, `crop` to the
   region, compute `a='255*W'`, `overlay`) so every pixel with W=0 passes through
   byte for byte; and **pin `format=yuv420p` at the end of the grade for EVERY
   range**, so the patched ranges and the plain ones take the identical scaler path.
   With both, the measured change outside the box is exactly **0**.
23. **Never A/B a filter through a lossy encode.** Comparing two CRF-20 encodes showed
   1.3M changed pixels outside the box — x264's rate allocation is global, so a
   19k-pixel edit in one corner changes every macroblock in the frame. Encode both
   sides with `-c:v ffv1` and the same difference reads 0. This wasted two cycles.
   Equally: a PNG dumped mid-chain measures the PNG conversion, not the edit.
24. **A colour-keyed fix needs a box, and a box needs the subject to hold still.**
   The residue key (sat<0.45, val<0.62) separates residue from skin and hair
   perfectly *inside an armpit*, and fires happily on doorway wood (sat 0.19), the
   wall (sat 0.42) and a shadowed white fridge (val 0.55-0.62) outside one. On a
   talking head the armpit is on screen for well under a second at a time: a static
   box over 2-3 s lands on the tank top or the palm and does nothing, and a box
   generous enough for the whole gesture paints a grey smudge on the background —
   worse than the blemish. **Ship it only on windows <=0.8 s with a tight box, and
   verify every one.** Say plainly which moments you did not fix.
25. **Use the filter as a filter, not as a locator.** Scoring the key's mass over a
   wide band to FIND the blemish reported 1043 of 1140 frames as hits. What actually
   located the shots was an unrelated, cheap signal — bare forearm skin reaching the
   outer thirds of the frame, 0.199-0.223 arms-spread against 0.010-0.011 arms-down,
   a 20x gap. **Then extract those frames and look at them**: half the "left armpit"
   detections were the white door frame.
26. **Zoom-cut parity should skip joins a cutaway already hides.** Walk the ranges
   keeping a zoom state; flip it at each join UNLESS a full-frame insert spans that
   join, in which case both sides keep the same framing. On this cut 35 joins flipped
   and 8 were left alone. A zoom nobody can see is a wasted flip. Cards do not count
   as cover — they are side panels and the cut is fully visible beside them.
27. **Changing the grade string blows the whole segment cache.** The grade is in the
   cache key, so pinning `format=yuv420p` onto it re-extracted all 44 segments
   (0 cached). That is the correct trade here, but know the cost before you touch the
   grade in a revision: a cut-only change reuses everything, a grade change reuses
   nothing.

28. **Recasting stock is a one-line-per-slot edit if the insert list is a data file.**
   Dan reviewed rev 1 and asked for stock cast to the target demographic. Because
   `inserts_spraytan.py` maps each slot to `(pexels_file, seek)`, recasting 12 clips meant
   repointing 12 entries, re-running `build_inserts.py` for those keys only, and
   re-running the two composite passes. The cut, the EDL, the SRT and the chapters
   never moved. **Build a contact sheet of the RENDERED inserts to audit casting** —
   the source thumbnails on a search page do not tell you what the framed 16:9 crop
   actually shows.
29. Historical (superseded 2026-10-20 by VIDEO-RULES "Video builds: the render queue": no wait loops).
   **`pgrep -f <script>` matches the watcher's own shell.** Two "wait until the
   render finishes" loops deadlocked because each one's own command line contained
   the pattern it was grepping for. Match on `python3 <script>`, or watch the output
   file for a completion marker instead.

### The clipped-word check needs a control set, or it lies

**Word-presence on a joint re-transcription is not evidence.** On this pair of cut-downs
it flagged 9 joints — goals→goal, tracker→track, injections→injection, proteins→protein,
thighs→thigh. Every single one was intact. Whisper re-spells the last word of a phrase
whenever the phrase AFTER it changed, which is exactly what a cut-down does to every
joint. (The skill already recorded `proteins→protein` as a false positive on 8/3; it
recurs at scale here.)

**What actually decides it** (`reference/cutdown_tailtest.py`):
1. **Correct for render drift first.** Per-segment frame rounding at 29.97 accumulates —
   ~1.1 s by mid-file on a 163-range cut, ~2.9 s total on a 167-range one. A window at the
   planned out-time compares the wrong audio entirely. Cross-correlate the render's
   envelope against the source envelope leading into the cut to find the true offset.
2. **Compare the last 150 ms** of the render against the source, gain-aligned.
3. **Score against joints INHERITED from the approved edit, in the SAME file** — same
   encoder, same loudnorm, same 30 ms fade. Control band here: −3.8…−56 dB, median −8.
   All 9 flagged joints measured −2.5…−13.2 dB, i.e. inside it. The dip is render.py's
   deliberate 30 ms fade, present at every joint Dan already signed off.
Fail only below the control floor. **Same lesson as the splice metric, the notch metric
and the circular cut-cleanliness metric — the metric was wrong, not the media, five
times running now. Build the control set before you believe a failure.**

**The chips on/off test is a third instance.** A raw luminance comparison failed on both
variants; an olive-pixel test failed too, because the dark-olive door panel behind Dan
matches the J2 olive within any usable tolerance. What works is a difference of
differences (chip box minus a chip-free box in the SAME frame, on a chip-up frame vs a
chip-down frame) — and even that flips sign legitimately, because a J2 chip raises
luminance over the dark doorway and lowers it over a bright frame. **Write an on/off PNG
pair per chip and look at them.** Six checked visually here, including the two worst
scorers: all correct.

### Two SRT defects inherited from the approved edit

Both were shipped in v3 and only surfaced when a stricter gate was applied:
20. **`wrap()` was greedy, not midpoint-balanced** — it packed line 1 to the 45-char cap
   and left line 2 uncapped. Minimise the LONGER line instead.
21. **The cue cap is measured on RAW Whisper tokens, but the cue is written AFTER
   `fix_text()`, and every substitution LENGTHENS it** (GOP→GLP-1, Aura ring→Oura Ring,
   Set Down→Zepbound). Capping at the full 90 shipped 53-character lines. Cap at 84.
Together: worst line 53 → **46 chars, zero over 48, zero 3-line cues.**

---

**A cut-cleanliness QC metric must compare the render against the INTENDED editorial
span, never against the engine's own output ranges.** The first version derived expected
words from each engine's own EDL, so a word the engine had already chopped was never in
the expected set — it reported "0 clipped words" for a cut that was clipping 17 of them.

---

## Step 4 — the rough cut engine: video-use, adopted

Phase 1 verdict, do not relitigate. **`video-use` is not a take-selection algorithm** —
its own SKILL.md says the LLM reasons from the transcript. Take selection is Claude
reading `takes_packed.md`, which is what "build our own" would also be. The real choice
was adopt its infrastructure vs rewrite it, and its `render.py` already implements the
exact finish chain we need: per-segment extract → grade → **30 ms audio fades** →
lossless concat → **two-pass loudnorm to −14 LUFS** → subtitle compositing, plus HDR
tonemapping and portrait handling.

Installed at `~/Developer/video-use`, symlinked into `~/.claude/skills/video-use`.

⚠ **Never let `video-use` render the audio that ships (2026-09-02).** Its `render.py` pulls the
source's default audio stream (both mics, or the far mic on an 8/28 roll) and finishes with
two-pass `loudnorm` — both of which bypass `_shared/audio`. Use it for transcripts and the
segment cache; the delivered audio is `pick_lav` → `voice_chain.py --frame-lock <picture>` →
`audio_gate.py`, muxed onto its picture with `-c:v copy` (Step 5.6 / 7.6).

**Install facts that contradict its own README:**
- **Python 3.10+ is NOT required.** All six helpers carry `from __future__ import
  annotations` and run on the system **Python 3.9.6**. `uv` is not needed.
- Only `requests`/`numpy`/`PIL` are needed. `librosa`+`matplotlib` are used **only** by
  the optional `timeline_view.py` waveform view — skip them.

**Selects and ButterCut were NOT adopted.** Both need a desktop-app install plus account
creation, and both export **Premiere/FCP/Resolve timelines** — the timeline-handoff model
Dan's plan explicitly rejects. Do not revisit without new evidence.

**Segment cache — FIXED 2026-08-19** in `~/Developer/video-use/helpers/render.py`:
each segment is keyed on `sha1(source|start|end|grade|mode)` and the hash is in the
FILENAME (not the range index), so inserting or deleting one beat re-extracts only
that beat. Extraction writes to a `.tmp.mp4` and renames on success, so an interrupted
run can never leave a truncated file the cache would trust. Verified: a two-range EDL
rendered, one beat edited, re-render printed `[cached]` for the untouched beat and
`segment cache: 1/2 reused`. Production-proven on the 8/19 invest-health revision:
**97/98 segments reused, one merged beat re-extracted — minutes instead of an hour.**
Note `clips_*` dirs accumulate stale hashed segments across revisions — harmless;
delete the dir to reclaim space after delivery.

`render.py` also now honors an optional **`"fps"` field in the EDL** (string, ratios
allowed — `"30000/1001"`). It used to hardcode `-r 24`, which silently retimed 29.97p
Sony footage; set the EDL fps to the source rate for talking-head longform. Default
stays 24 when the field is absent.

---

## Step 5 — the screen recording: split screen, not PiP

A phone screen recording is ~1320×2868. The video is 1920×1080. **Scaled to full frame
height the phone is only ~500 px = 26% of the width** — it can never fill a horizontal
frame, so something must occupy the other 74%.

**Locked layout (Dan chose it from three built mockups): phone left at native size,
Dan cropped to fill the right.** Nothing is upscaled.

```
screen: crop=1320:2500:0:175, scale=570:1080     # removes iOS status bar AND Safari
camera: crop=1350:1080:375:0                     # 570 + 1350 = 1920 exactly
        hstack
```

The `crop=…:175` is load-bearing: it strips the status bar and the `absbyai.com` address
bar so the demo reads as an **app**, not a website. The camera x-offset 375 keeps Dan
centered because he is framed center-right — re-check per shoot.

Rejected and not to be re-proposed: **true PiP** (shrinks Dan to a box, 40% of frame is
blur) and **zooming into the phone** (huge text but dead space and a thumbnail-sized Dan).
Punching into the phone column is fine for a few seconds on a key number, not as a default.

### Syncing the screen recording

**Each beat pulls its OWN window from the screen recording.** Dan narrates at a different
pace than he tapped, so a single global offset drifts badly. Per-beat windows jump-cut
between actions, which reads as normal tutorial editing. See `BEATS` in
`reference/build_graded.py` — a 4-tuple of `(beat, cam_start, cam_end, screen_start)`.

**Build the event index first:** sample the screen recording every ~8 s into contact
sheets and note when each action happens. Scene detection is useless here — scrolling
produced **441 false hits** on a 320 s recording.

**QC the sync by comparing frames against WHAT HE IS SAYING at that instant.** Duration
and loudness assertions cannot catch a sync error. This caught two real misses:
the itemized-results beat showed the top of the list while he said *"683 total calories
per salad"* (screen start moved 205 → 214.5), and the clarifying-questions beat had the
answer taps landing ~22 s after he narrated them (168 → 183).

**Watch for bloopers in the screen recording** — the 8/3 take had an accidental iOS
"Undo Typing" dialog at ~248 s. Route around it.

**Picking between multiple screen-recording takes: match the NUMBERS in the narration.**
Dan's take 1 showed 711 cal, take 2 showed 683, and he says "683" on camera. Also match
the on-screen answers to the answers he speaks aloud.

---

## Step 5.4 — PUNCH-INS: a locked camera has to be cut into shots  **REQUIRED — gate: ≥ 4 visual changes/min**

**⚠ PICTURE CUTS AND PAUSES: `_shared/cut/` (REQUIRED, VQC-C 2026-09-24).** A matched frame alone does NOT hide a jump cut: Dan, 2026-09-24, on the A/B of one join, "They both look like jump cuts." So every same-framing talk cut still gets the framing step (instant punch-in or pull-out) or an insert; the tool only picks the least-bad frame for that cut. Once the EDL is final, run `python3 .claude/skills/_shared/cut/piccuts.py decide --build <work> --mode raw --raw <roll> [--rolls rolls.json] --grade <grade> --edl <edl> [--talk talk_spans.json]` and conform the PICTURE from `edl_picture.json` (the audio stays on the EDL; length is unchanged). It cuts each join on the frame within ±15 where Dan's head matches; a join still over the calibrated head jump comes back `cover: push` + `watch: true`, so give it the zoom step or an insert and put it on the watch list. Shorten pauses with `deadair.py --preset website --pair` so every removal is a decided picture cut, never a bare one. Smooth any crop track with `landing.py` (`landing.track`: 0 px landing at every cut). Check with `piccuts.py strips`, by eye, not by a frame-difference score. See `_shared/cut/README.md`.

Historical for crop levels (superseded 2026-09-08 by the FRAMING STANDARD at the end of this file and 2026-10-20 by VIDEO-RULES "Head and hair clearance blocks review delivery"): the three width levels below are the locked outdoor ab-wheel recipe; presenter crops use the two hair-anchored levels.

The 8/14 ab-wheel shoot is one locked wide shot in which Dan occupies 18–56% of the frame
width. Delivered untouched it scene-detects as **one cut in nine minutes**. The outside
editor's cut of the same footage has 68. He did not have a second camera — he punched in.

**The system** (`reference/subject.py` + the framing half of `reference/plan_punchins.py`):

1. **Find the subject.** The camera is locked, so the per-pixel MEDIAN of the programme is
   a clean plate of the empty set. Anything far from the plate is Dan — except water and
   trees, which is why columns are scored rather than pixels, and why the row scan is
   restricted to the columns already claimed. Scoring the whole frame put every box's top
   edge on the roofline and shifted its centre ~5% right.
2. **Three crop levels: 1.00 / 0.86 / 0.74 of frame width**, centred on the tracked
   subject, never on the frame. **0.74 is the floor.** Measured on a torso crop, sharpness
   falls 124 → 64 → 34 going 1.00 → 0.86 → 0.74, and 0.62 both drops to 21 and cuts his
   feet off during rollouts.
3. **A SHOT spans several kept pieces.** Hold the exact crop across pause cuts. If the crop
   re-centres at every removed pause, every pause becomes a small unmotivated pan.
4. **Change framing at every join big enough to see, and every ~7 s regardless.** A pause
   removal under 0.5 s barely moves the body on a locked shot and needs no coverage;
   anything bigger does. The ~7 s cadence is the reference cut's own (68 changes / 418 s).
5. **Split long kept pieces purely to reframe.** Nothing is removed at those splits — the
   audio runs straight through — so they are pure punch-in cuts. Nudge each to the quietest
   40 ms inside ±0.9 s so it lands between words. Without this, framing can only change
   where a pause was removed, and the rebuild capped out at 3.1 changes/min instead of 7.4.
6. **Never crop through the subject.** Widen a level if the tracked box plus 10% margin
   does not fit. Assert it afterwards; the check found 38 pieces worth inspecting and all
   38 turned out to be the tracker's box including his shadow, not real clipping.

**Render per piece, not as one filter graph.** Referencing `[0:v]` 85 times makes ffmpeg
split the decoded stream 85 ways and buffer every branch until concat reaches it.

**Two rounding traps, both of which cost a re-render here:**
- `-t <duration>` emits `ceil()` frames on some pieces and `floor()` on others. 27 of 85
  came out one frame long and the audio finished 0.9 s behind the picture. Use
  **`-frames:v N`** with N computed from the frame duration.
- Do **not** cut the audio per piece either — that drifted 13 ms a piece the other way.
  Cut the whole voice track in ONE graph (85 `atrim`s off a single `asplit`, concatenated),
  using the same frame-snapped durations the picture got. Zero drift, by construction.

---

### Step 5.4b — RE-PUNCHING a cut that is already delivered  **`reference/repunch.py`**

The five 8/3 longforms have approved cuts, grades validated closed-loop and audio that was
already rebuilt from the good microphone. Only the STYLE pass is missing. Running
`plan_punchins.py` on them would re-derive the cut — the part that is already right — so
`repunch.py` does the framing half only, against the `*_NO-GRAPHICS.mp4` beside every
delivered master, and asserts the output frame count equals the source so the delivered
audio drops straight back underneath with no drift.

⚠ **The median-plate subject tracker DOES NOT WORK on a talking head, and it fails
quietly.** `subject.py` finds the subject as "whatever differs from the per-pixel median of
the programme". That is correct for the ab-wheel roll, where Dan leaves frame between sets
so the median really is a clean plate. On a talking head he is in every frame, so HE is the
median, and the largest residuals land on the reflective pantry door and the cabinets. Run
on the spray-tan cut it reported the subject centre at **x = 0.07** — the doorframe — for
most of the video, and every crop would have been built around it.

**MOTION is the signal that survives.** The background of a locked shot is still and a man
talking and gesturing is not, so the mean absolute frame-to-frame difference accumulated
over a ~14 s window peaks exactly on him. Measured at six timecodes on the same cut it
returns x 0.29–0.82, centre ≈ 0.56, which is where he actually is. Accumulate into 2 s
blocks and window afterwards — holding every diff frame for a 53-minute programme is a
gigabyte.

⚠ **Protect the subject HORIZONTALLY only.** The first version also refused to crop through
him vertically, and on a waist-up shot the tracked box runs from his head to the bottom of
frame, so no crop level ever "fits" and the widen loop fires on every shot: **991 s of
1134 s came out at 1.00**, i.e. a punch-in pass that never punched in. Cutting the bottom of
his torso off IS what a punch-in is. Height is handled by the ANCHOR instead — `top` puts
the crop's top edge just above his head, which keeps the face and the headroom.

## Step 5.5 — cutaways and cards: breaking up a talking head  **REQUIRED — gate: ≥ 40% coverage, longest static stretch ≤ 30 s**

Dan's rule, given on the spray-tan revision: **"generally there shouldn't be more than
30 seconds without a clip or some kind of graphic… I'd rather have a little bit too much
and eliminate them than not enough."** On a 19-minute video that is ~40 inserts minimum.
What shipped was 95, covering 51 % of the running time, with the longest bare stretch at
18.8 s. The gate's `style:coverage` and `style:static_run` rows assert the rule (`verify_cover.py`, deleted
2026-09-16, was their ancestor).

**Source order first:** search the clip library before stock (`python3 .claude/skills/_shared/cliplib/clip_library.py find`),
in the order our B-roll, existing AI clip, stock, new AI clip (VIDEO-RULES "Clip library first", 2026-09-29). Colour-correct
every B-roll clip (2026-10-11). Never B0437, B0430 (unless showing the mistake), standing-around or between-takes shots
(2026-10-11, 10-09, 10-14, 10-16). New AI motion: VIDEO-RULES "AI video clips: Google Flow subscription first" (2026-10-17).
The Pexels notes below apply once stock is the right source.

**Map the EXISTING chips first, then fill the gaps.** Chips count toward the rule and they
are already timed to the narration; starting from zero re-does that work and produces
collisions. `reference/plan_map.py` prints the output timeline, the chip windows, and
every gap with the transcript text inside it, so each insert can be chosen for the line it
illustrates rather than for a slot. `reference/out_transcript.py` gives sentence-level
output-time text for placing an insert on the word.

- **Pexels, no key.** `https://www.pexels.com/download/video/<ID>/` curls straight to the
  CDN at full resolution. The SEARCH pages are Cloudflare-gated and 403 to curl at any
  user-agent, and the internal `api/v3` endpoint wants a key — but a page loaded in the
  in-app browser can `fetch('/search/videos/<term>/')` **same-origin**, which returns the
  HTML with the cookies attached. One `javascript_tool` call sweeps a dozen search terms
  and returns slug+id for each; the slugs are descriptive enough to pick from. 70 clips,
  1.9 GB, $0.
- **Pre-render every insert to an exact-duration 1920x1080 MP4** (`build_inserts.py`)
  before compositing. The composite opens one decoder per insert; a 4-second file costs
  nothing to hold open, a 30-second 4K source does.
- **Vertical stock gets a blurred-fill background, not a centre-crop** — cropping 9:16 to
  16:9 cuts the subject's head off. Landscape gets cover-scale + centre-crop.
- **Alpha lives in the GRAPH, not on disk.** `format=rgba,fade=alpha=1` on the decoded
  clip gives the dissolve; storing 70 four-second inserts as ProRes 4444 would be 11 GB
  for a 0.15 s fade.
- **Two composite passes, not one.** Pass 1 = video cutaways (CRF 17), pass 2 = every PNG
  (cards, panels, chips, watermark, CRF 18). ~9 minutes each at this length. One extra
  encode generation, deliberately accepted, and it keeps the two input types separate.
- **Cards go viewer-LEFT and must clear the chip band.** x 44-610, top at y 168, bottom
  asserted above y 796. Then a card and a lower-third chip can share the screen. A phone
  screenshot inside a 610 px card is unreadable — give app cards the FULL frame instead,
  and place them where no chip is running.
- **A full-frame insert HIDES a chip.** Assert it: `composite_gfx.py` refuses to run if a
  chip window intersects a full-frame photo panel. On this pass the title chip had to move
  from source 138.0 to 147.4 to get out from under the item-1 panels.
- **Panels that hand over to each other must not cross-fade through the video.** Give the
  outgoing panel NO fade-out and start the incoming one 0.3 s early: it is later in the
  overlay chain, so it draws on top and the handover is clean. Fading both dips to the
  live footage for a third of a second.
- **Prune by deleting lines.** Keep the insert list as a data file (`inserts_spraytan.py`)
  with the line of narration each insert illustrates in a comment. Removing one is a
  one-line edit plus the two composite passes — the cut never re-renders.

---

## THE EDIT SHEET: written and validated BEFORE the delivery gate **(REQUIRED on every 16:9, 2026-10-01)**

```
python3 .claude/skills/_shared/edit-sheet/sheet_from_claude_build.py <build dir> --master <delivered 16:9> [--approved "<Dan's words>"]
python3 .claude/skills/_shared/edit-sheet/validate.py "<delivered 16:9 minus .mp4>.edit-sheet.json" --hash
```

Every finished 16:9 writes `<master>.edit-sheet.json` beside it: the cut's exact frames, the crop and measured head
position per shot, the words, every graphic's template and config, every picture with its real-or-AI label and who is
in it, the audio and what Dan approved (`_shared/edit-sheet/README.md`). The vertical kit builds the 9:16 and the 59 s
cutdown from it with no reverse-engineering (`kit9x16/kit_run.py --sheet`). **A sheet that fails `validate.py` blocks
the delivery gate stamp: do not run the gate until it passes, and never hand-edit the sheet to pass it.** So the
plan must record, for every clip and photo item, `people` (`dan` / `other` / `none`) and `physique` (true / false)
beside its `label`; the sheet writer refuses to guess them. Graphics must come from the HyperFrames templates
(`from_plan.py`) to be redrawable at 9:16.

## THE DELIVERY GATE — `_shared/deliver/gate.py` **(REQUIRED on the delivered file, 2026-09-11)**

```bash
python3 .claude/skills/_shared/deliver/gate.py <delivered file> --format longform --plan plan.json
```

**One gate, all six video skills, run on the file that is actually going out.** It carries the
union of the rows that used to live in seventeen per-video QC forks, with every bound in
`_shared/deliver/formats.py` beside the file and the date it was measured on. It writes
`<file>.deliver_gate.json`; `gate.require_stamp(<file>)` refuses anything without a PASS stamp at
the current `GATE_VERSION`.

- **A missing input is `NOT MEASURED`, which FAILS** — never a silent skip. `--plan-keys` lists what
  `plan.json` may carry; a row whose key is absent says so and fails.
- **A row this format has not answered for FAILS as `UNCONFIGURED`.** If a check genuinely does not
  apply here, add it to that format's `not_applicable` in `formats.py` with a written reason.
- **Never raise a bound to make a build pass.** `python3 .claude/skills/_shared/qc_corpus/run.py`
  must stay green, and it is what proves a bound change did not resurrect a rejected cut.
- **Declare `audio_joins` in `plan.json` (2026-10-13).** `joins` is the picture timeline; `audio_joins` is where
  the voice was actually joined: the output time of each segment boundary in `<film>.build.json` where `roll`
  changes or `src0` is not the previous segment's `src0 + (o1 - o0)`. Without it `audio:click_at_joins` grades
  every punch-in and cutaway edge as an audio join (RO-19 round 4 failed on two of those). Detail:
  `_shared/deliver/README.md`, "Known gaps".

**The shared gate is the only gate (2026-09-16, Phase 3 of `Handoffs/handoff-20260911-video-quality-engine.md`).**
The per-video QC forks that used to sit in `reference/` are deleted; every row they carried, framing and the watch
pass included, lives in `_shared/deliver`, and `python3 .claude/skills/_shared/deliver/gate.py --formats` says what
each format is held to. Do not resurrect a fork from git history to "double-check": a second gate with its own copy
of a bound is exactly how the 2026-09-09 dereverb fix reached one pipeline and missed the other (memory
`shared-fix-may-not-reach-the-pipeline`).

## Step 5.6 — AUDIO: the shared chain  **REQUIRED — gate: `_shared/audio/audio_gate.py` PASS stamp on the delivered file**

**`pick_lav.py` on every roll (Step 0.4), then ONE chain:**

    python3 .claude/skills/_shared/audio/voice_chain.py --in voice_raw.wav --video CUT.mp4 --out FINAL.mp4 \
            [--bed music.mp3 --bed-db -30] [--extra sfx/bed.wav]

`voice_chain.py` takes the lav mono (from `audio_source.json`, or a WAV the frame-locked builders
below produced), does NOT dereverb unless you opt in (2026-09-29: `--dereverb-because "<what you heard>"`,
refused unless the room measures > 55 ms early decay), FITS the EQ to Muhammad's file per roll on
the gate's own metric (never a pasted curve; see below for why), runs
a downward expander between words, keeps the compressor OFF (his LRA is 3.5), folds to centred
stereo, ducks the bed at ≤ −30 dB, and finishes with measured gain + `alimiter` to −14 LUFS /
−2.5 dBTP in PCM (never `loudnorm`, which went dynamic on the website video). `finish_audio.py`
and `audio_final.py` are shims to it. Then Step 7.6.

**Default voice for a new film (2026-10-12):** start from the +3 dB lift at 120 Hz on the film's approved tone
(VIDEO-RULES "A subtle bass lift on his voice is the standard"); the automatic fit is one candidate, not the
default. Round 1 shows level-matched voice options (PRE-RENDER-APPROVAL step 3).

Why this exists: two 8/3 rolls carry **two different microphones hard-panned against each
other** — measured on C1512, peak cross-correlation +0.688 at −7.46 ms, zero-lag +0.071, lav SNR
45.5 dB vs 34.1 for the far mic and 36.8 for the sum that shipped. Every phone sums L+R, and a
7.46 ms offset summed is a comb with notches every ~134 Hz that no EQ can undo. It shipped
undetected in three delivered videos because LUFS, splice and SRT checks are all blind to it.

### The bed level is a ceiling, not a setting — measure the floor row  (04 invest-health, 2026-09-03)

`--bed-db -30` is the module's CEILING. On the 8/3 roll C1511 the first shared-chain render at −30
**failed the gate's "clean between words" row** by 3.4 / 4.1 / 1.2 dB (80–250 / 250–1k / 1–4k). Held
everything else and moved only the bed on a 160 s excerpt: no bed → floor 47/53/46 dB (the expander
leaves the voice 19 dB cleaner than his); −30 → 24/31/27 FAIL; **−36 → 29/35/30 PASS**; −42 → 33/39/34.
The SFX track changed nothing. `qc_style.py` still hears the bed at −36 (4.3× vs chance, min 1.8×).
So when the floor row fails and the room and tone rows pass, **the bed is the floor** — drop it 6 dB
and re-measure; do not touch the expander or the dereverb.

### `card_in` HOLDS — the drift is mandatory on full-frame cards  (2026-09-02/03)

Historical (superseded 2026-10-17 by VIDEO-RULES "All new or revised video graphics move in Soft Blue Light HyperFrames"): applies only to legacy `motionlib` cards. The `-shortest` and frame-lock point at the end still applies.

`motionlib.card_in` animates the entrance, then sits dead still. The watch pass on 04 read **40
frozen runs of 3.64 s — 148 s of dead screen — every one a fact card after its last bullet.** The
fix is `card_in_drift` in `reference/build_gfx_investhealth.py`: a sub-pixel affine translation
(±16 px, BILINEAR, so every pixel changes every frame) plus a 1.8 % scale push. A pure `scale_about`
drift is NOT enough — it resizes to integer pixels and the frames between steps still read as frozen.
After the fix: 2 frozen runs, both static openings of stock clips. **Also: never mux with `-shortest`**
— it dropped 7 frames of picture on 04 and failed the gate's length row; frame-lock the audio to the
final picture instead (`voice_chain.py --frame-lock picture_final.mp4`) and mux without it.

### Fit the voice, don't copy a curve

(`voice_chain.py` does this fit automatically; `reference/fitvoice_longform.py` is the earlier
stand-alone fitter.) It scores a candidate chain against a reference voice
over ten bands, averaged across five windows (one window over-fits), using only frames
above the 55th percentile of RMS so it measures SPEECH and not room tone. Copying the
ad roll's chain onto this roll would have made it worse: that curve cuts 320 Hz for a
chest bump, and this roll measured **9.4 dB LIGHT** at 80-150 Hz. Fitted: mean band
error **3.33 dB -> 0.99 dB**, worst band 1.89.

Three things that decided the chain, all measured:
- **Gate BEFORE the EQ, and firmer than an ad chain wants.** A fitted treble shelf
  (+6.2 dB above 5.2 kHz) restores the air a chest lav never had — and lifts lav hiss
  with it. At matched loudness the soft gate left the noise floor 2.2 dB WORSE than
  the un-EQ'd original; a firmer one (0.016 / 2.2 / range 0.30) landed at parity.
- **Prove a gate is taking room tone and not word tails** by re-transcribing windows
  with and without it: 100 % word overlap across four 25 s windows here.
- **`afftdn` is a trap on a voice you just added air to.** `nr=8` dropped the floor a
  further 3 dB but pushed the band error 0.97 -> 1.73 dB, eating exactly the 5-10 kHz
  the shelf exists to restore.

### Re-cutting audio onto a picture you are NOT re-rendering

`reference/build_audio_singlemic.py` (its pull now comes from `audio_source.json`; its output
`voice_raw.wav` then goes through `voice_chain.py --frame-lock <picture>`). render.py rounds every segment to whole frames
and those roundings accumulate — **+0.65 s over 44 ranges here** — so rebuilding audio
from the EDL's float ranges drifts most of a second by the end. Cut each range to the
duration its **already-rendered video segment** actually has, read back out of the
segment cache, and the sum matches by construction. Two traps inside that:
- Use the segment's **video** stream duration, not its audio: each AAC segment's audio
  stream reads ~15 ms short (encoder priming) and the concat demuxer already
  compensates. Summing the audio durations loses 0.56 s.
- **Assert the result against the finished picture before muxing** (>0.10 s = refuse).
  That assertion caught the audio-duration mistake on the first attempt.

---

## Step 6 — color: analyze, don't eyeball

Use `color-grade-ai` (github.com/isaacrowntree/color-grade-ai). **Its analysis path
`auto_grade.py` needs only numpy and runs on Python 3.9. Ruby 2.7+ is NOT required**
(this Mac has 2.6.10) — the `.rb` scripts are LUT bakers and Resolve exporters we don't
use, because we apply the grade as an ffmpeg filter chain in our own render.

**NEVER diagnose white balance from a whole-frame channel average.** Doing that on the
8/3 footage gave "R/B 1.39, strong warm cast" and led to a wrong prescription. A warm
*scene* — wood cabinets, travertine, terracotta — is not a warm *cast*. The robust
Shades-of-Gray estimator put the real WB deviation at **0.015**, and the best in-frame
neutral (a stainless microwave) read 1.14–1.20.

Sample **8+ frames across the whole video** (`reference/parse_grade.py`) and grade the
medians. On 8/3 the real defects were consistent and were about **contrast, not colour**:
black point **0.060** (milky/lifted) and median luminance **0.388** (dark). Lifted blacks
plus dark mids is what reads as "washed out."

The shipped grade:

```
colorchannelmixer=rr=0.984:gg=1.000:bb=1.017,
curves=all='0/0 0.050/0.004 0.25/0.27 0.50/0.565 0.80/0.855 1/1'
```

**Validate closed-loop: re-run the analyser on the graded frames.** Black point
0.060 → 0.009, milky blacks YES → NO, and — the thing grades usually ruin — **skin hue
moved TOWARD the 20° target** (19.5→20.6, 19.6→19.9, 18.8→19.4). Saturation untouched.

**GRADE PER ROLL, NOT PER SHOOT.** Three rolls shot the same night in the same doorway
had black points **0.079 / 0.069 / 0.054** and median luminance 0.244 / 0.225 / 0.308.
One grade for the shoot would have crushed one roll and left another milky. Anchor the
curve's crush point on *that roll's* measured black point:

```
curves=all='0/0 <black_point>/0.006 0.25/0.262 0.50/0.552 0.80/0.862 1/1'
```

Measured closed-loop on all three (8 frames each): black point → 0.004–0.008,
**milky blacks YES → no on every frame**, highlight clip ≤ 0.3 %, skin hue held or moved
toward the 20° target, colorfulness lifted into the plausible 25–95 band.

**A WARM SUBJECT IS NOT A WARM CAST — and on a spray-tan video the warmth IS the product.**
C1512's WB deviation read 0.051, triple the other two rolls. That was Dan's fresh spray
tan, the literal subject of the video. Correcting it would have graded away the thing the
viewer is there to judge. **Never apply a white-balance correction to a video whose
subject is skin tone**; check the skin-tone node first (it read "skin natural, 21.7°"),
and fix contrast only. The black crush alone pulled WB deviation 0.0425 → 0.0344 anyway.

**A BRIGHT OUTDOOR ROLL NEEDS THE OPPOSITE CURVE FROM A DARK INTERIOR — read the numbers, do not
reuse the 8/3 curve.** The 8/14 pool footage measured black point **0.104–0.112** (much milkier
than 8/3), median luminance **0.52–0.55** (already at target, NOT dark) and **highlight clip
already 6.2 %**. The 8/3 curve lifts mids (0.50→0.552) and highlights (0.80→0.862), which here
would blow out an already-clipping sky for no gain. What shipped crushes the blacks and holds
everything else near identity:

```
curves=all='0/0 <black_point>/0.005 0.30/0.294 0.55/0.550 0.85/0.848 1/1'
```

Closed-loop: black point 0.108 → 0.006, **milky blacks YES → no on all 8 frames**, median
luminance 0.548 → 0.549 (unmoved), highlight clip +0.15 pp, skin hue held, colorfulness 36.9 → 37.8.

**GRADE THE CAMERA SIDE ONLY.** The screen recording is a digital capture and is already
neutral (**R/B 0.958**); running a warm-correction over it tints the app UI blue and
misrepresents the product. Verified: screen half 0.953 → 0.951 (untouched) while the
camera half's black point went 14.0 → 0.7. Apply per-segment during extraction, never
post-concat.

---

## Step 7 — graphics: the J2 system, reused not reinvented

> Historical (superseded 2026-09-26 by Soft Blue Light and 2026-10-17 by VIDEO-RULES "All new or revised video graphics move in Soft Blue Light HyperFrames"); kept for approved legacy films. New graphics: the Graphics section at the top of this skill. The overlay-pass mechanics and traps below still apply.

Constants are lifted **verbatim** from `.claude/skills/shorts/reference/band/assets.py`
into `reference/build_gfx.py`: `BG=(13,14,11)`, `OLIVE=(140,152,88)`, Impact headlines,
Copperplate letter-spaced eyebrows, the `spaced()` tracking helper. Do not redesign.

For longform: **lower-third chips**, roughly one per major step (8 on a 3:48 video),
0.35 s alpha fade in/out. No watermark (Step 8; VIDEO-RULES "No AbsByAI.com mark at the end of a video", 2026-10-01).
Time any number callout to the word — the `683 CALORIES` chip runs 176.0–182.4 s because
he says it at 176.6.

**No static intro title cards.** Plan 0:00 to 0:05 first; a camera open needs a stated reason
(VIDEO-RULES "The first 5 seconds get the most effort", 2026-10-08).

**Two traps, both caught only by compositing a chip onto a REAL frame before rendering —
do this every time:**
1. **Copperplate is a SMALL-CAPS face.** `AbsByAI.com` rendered as `ABSBYAI.COM`,
   violating the J2 rule *"camel case … Never all-caps."* **Use Manrope**
   (`~/Library/Fonts/Manrope.ttf`) for the watermark. Copperplate stays correct for
   eyebrows, which are all-caps by design — the bug only affects lowercase.
2. **Olive eyebrow text is illegible over bright footage.** In `/shorts` it sits on the
   dark J2 background; over granite and glass it vanished. Give each eyebrow its own
   `BG@225` dark bar.

Graphics are **one overlay pass over the finished cut at CRF 18**, not baked per-segment —
chips span beat boundaries. One extra encode generation, deliberately accepted.

### Static chips are the FLOOR, not the deliverable

Historical (superseded 2026-10-17 by VIDEO-RULES "All new or revised video graphics move in Soft Blue Light HyperFrames"): `motionlib` is for legacy films only, and `sfxlib.whoosh()` / `riser()` now raise an error.

The static-PNG chip system above is what longform shipped for five videos, and it is the
single biggest reason the ab-wheel cut lost to an outside editor. Use the **animated** pack
instead: `.claude/skills/_shared/motionlib.py` (shared with `/ad-edit` — a fix in one now
reaches both) and `.claude/skills/_shared/sfxlib.py`.

⚠ **`_shared/` was already the tracked home; `/ad-edit/reference/` held an UNTRACKED
duplicate.** So the pack existed, was in git, and this skill still never imported it.
Both per-skill copies are now import shims. Import from `_shared/`, never copy.

The house style is measured off the outside editor's frames and recoloured to Dan's
revision note *"make green used in graphics slightly darker, military green"*. See
`reference/HOUSE_STYLE.md` for the numbers. Components, all in `motionlib`:

| component | what it is | used for |
|---|---|---|
| `title_plate` | bracketed field + gradient plate + oblique caps wiping on line by line | chapter cards |
| `section_label` | numbered green chip + light plate, sliding in from the left | "02 — It Has A Built In Progression" |
| `stack_build` | items appearing ONE AT A TIME, synced to when each is spoken | the three ab muscles as he names them |
| `lower_third_bar` | accent bar + dark plate | form cues |
| `number_pop` | letter-by-letter snap-in | the "$17" callout |
| `inset_frame` | bracketed field with a rounded WINDOW punched through it | B-roll presented on brand, not cut to full-frame |
| `bracket_frame` | J2 corner brackets + tick marks | on every full-screen graphic |

**A vertical source needs a phone-shaped window, not the 16:9 one.** Fitted into the wide
window, a 1320×2868 screen recording is 352 px across and reads as lost on the field.

**End on the product, not on a text box.** Use the approved RO-06 app feature tour (`B0544`,
`reference/ro06/phone_side.py`; VIDEO-RULES "The app feature tour beside Dan is approved for reuse", 2026-10-10),
with no AbsByAI.com end mark (2026-10-01). The old `build_endcard.py` brand-field card with the URL is historical. Use the app
recording **from 3.0 s only** — from 25.25 s it reaches the "Meet the new you" BEFORE/AFTER
screen and then an email-capture screen, and Dan's standing rule is no side-by-side
before/after in ANY video, and email capture never.

**Product/insert cards go viewer-LEFT over the door, and must clear the lower-third
chips.** At this framing Dan sits centre-right; x = 55…495 is free. But a 440×520 card at
y=300 collides with a chip's eyebrow bar at y=796 — the first pass overlapped the SLEEP
TRACKER chip. Card top at **y=225** leaves a 50 px gap. Also: a Copperplate eyebrow at 22 pt
overflows a 440 px card at ~24 characters ("SLEEP TRACKER // OPTION 01" was clipped) — put
the distinction in the Impact title, not the eyebrow. Official press renders work well
inside a J2 frame with a light product well; a near-black product (the navy WHOOP band)
disappears on a dark well, so the well is near-white and the J2 branding comes from the
frame and name plate. `reference/build_product_cards.py`.

**NEVER split a range just to hang a chip.** Chips are placed by SOURCE time and mapped
through the EDL, so a single range carries as many chips as you like. Splitting one anyway
removes ~0.02 s of source and leaves render.py's 30 ms fade-out immediately followed by its
30 ms fade-in **in the middle of continuous speech** — the only genuine audio defect this
batch produced, and the one join that legitimately failed QC. Assert it away: any adjacent
pair whose gap is < 0.20 s should be merged into one range.

---

### ⚠ FLATTEN THE GRAPHICS INTO ONE TRACK. A deep overlay chain is 14x slower.

**`reference/build_gfx_track.py`.** The obvious composite — one `-i` per graphic,
`setpts=PTS+a/TB` to move it to its time, `overlay=...:enable='between(t,a,b)'` — is
correct and unusably slow. Measured on a 20-second slice of the spray-tan rebuild, same
encoder settings throughout:

| filter graph | speed |
|---|---|
| 45 time-shifted alpha overlays + burned subtitles | **0.08x realtime** |
| 45 time-shifted alpha overlays, no subtitles | 0.05x |
| no overlays, burned subtitles | **1.12x** |
| no overlays, no subtitles | 1.07x |

The encoder preset is irrelevant (`medium` 261.8 s vs `fast` 244.0 s for the same 20 s)
and **libass costs nothing**. The chain itself is the whole 14x: every overlay is a
framesync filter, so all 45 are stepped for every frame of the programme. The first
attempt at this pass **ran for five hours on a 19-minute video** and had not finished.

Flatten instead: lay the graphics end to end with transparent filler between them and
CONCATENATE — a stream copy, done once, offline. A transparent 1920x1080 QTRLE frame is a
few hundred bytes, so 30 minutes of mostly-empty alpha track is 632 MB. Then the composite
is `[base][track]overlay=0:0` plus the watermark plus `subtitles=` — three filters.

```bash
python3 reference/build_gfx_track.py --windows windows.json --gfxdir gfx \
        --dur 1827.7 --out gfx_track.mov
```

Three traps inside it, all found by measuring the finished track:

1. **The transparent filler CANNOT come from lavfi's `color` filter.**
   `color=c=black@0.0` encodes through QTRLE **opaque** — mean alpha 255 — with or
   without a following `format=rgba`, and every gap then lands on the programme as a
   black card. A transparent PNG fed with `-loop 1` measures 0. 
2. **`motionlib.encode` wrote a DECIMAL framerate** (`"29.970030"`), which ffmpeg parses
   as `979001/32666` and stores with a `1/979001` timebase. Concatenated with anything
   generated at `1/30000`, `-c copy` does not rescale and a 1827 s track reported itself
   as **59255 s**. motionlib now emits the exact fraction, and the track builder restamps
   every part to one timescale anyway.
3. **Count FRAMES, not seconds.** Summing float gap durations left the track six frames
   short of the programme and the overlay ended early.

The graphics must not overlap in time — which is already a rule, since a full-frame card
must never cover a lower third — and the builder asserts it.

## Step 7.4 — REPLACING A CLAIMED MUSIC BED

A Content ID claim names the **time range** it covers. Read it (Studio → the video → Claims →
View details) before assuming anything: on V4 the claim covered **6:16–7:31 of an 8:14 video**,
so 92 % of the programme needed nothing done to it and its samples stayed bit-identical. Confirm
the range independently — a windowed hash fingerprint plus a 20–120 Hz scan (a rap/EDM bed's 808
reads 40–55 dB where speech reads 0–30) — and check **stereo width per 30 s block**: a mono
L/R correlation of 0.999 with side/mid at −27 dB means there is no music bed there at all.

**Replace the narrowest range that carries the track, and leave every other sample alone.** Sync
outside the replaced region is then preserved by construction, and you can prove it: cross-correlate
the finished audio against the source at checkpoints spanning the file and require **0.000 ms**.

⚠ **Do NOT verify with an absolute fingerprint score.** Two loop-based electronic beats share a lot
of hashes, and a spectrally sparse track yields few hashes, which inflates any score normalised by
query size. **The pass condition is `delivered ≤ the PRISTINE replacement track` at matched
windows** — cut the same material out of the replacement mp3 that went into the video and score
both against the old-bed reference. Also report the **absolute aligned-hash count**, which is not
normalised (on V4: 27,332 → 518 in the claimed region).

⚠ **A short cut from the same video is NOT a safe donor for its audio.** `short5` is a sample-exact
slice of V4 (offset 371.500000 s, corr 0.9986) and its bed had already been cleared — but its voice
had been pinned to its own **burned captions**, which come from Whisper word timings and run early
on this roll. Pasted into V4 that put both lines **195 ms and ~310 ms early**. Rebuild the voice
from the music-free raw at the **host video's** own timing, measured by a 1 ms cross-correlation of
the raw against the original mix (V4's intro peaked at 373.540 s, r = 0.9926, falling to 0.60 by
±30 ms). **Burned captions are ground truth for the picture they are burned into, never for another
cut's audio.**

Fit the rebuilt voice **against the host video's own voice**, in a window that provably has no
music — not against a chain fitted for a different deliverable. On V4 that gave EQ only and **no
compressor** (the raw's crest factor 11.76 already matched V4's own 11.70; adding the documented
compressor pushed it to 14.1). `Handoffs/assets/bedswap-20260828/` has the tools.

---

## Step 7.5 — MUSIC AND SFX  **REQUIRED — gate: 2nd-percentile frame level ≥ −52 dBFS**

Longform shipped five videos with no music bed at all. A bed is most of the difference
between "a talking head" and "a video", and its measurable signature is that the programme
floor never falls to room tone.

**Licence is settled and is not a blocker.** Use **Pixabay**: the Pixabay Content Licence
permits commercial use with **no attribution**, chosen deliberately over CC-BY so nothing
has to be credited in perpetuity. `/ad-edit` rev-5 settled this.

**Pick the track by MEASUREMENT, not by taste** — `reference/pick_bed.py`. It scores every
candidate on two axes against a reference edit's own bed, sampled in that edit's speech
gaps (found from its word timings):

1. **Spectral shape** — a bed with energy at 400–3000 Hz fights the dialogue and is what
   makes a mix sound amateur.
2. **Flatness** — the std-dev of 4-second RMS blocks. If energy swings, the sidechain
   pumps and the bed starts drawing attention to itself.

**Shape is fixable; flatness is not. Pick on flatness, then EQ the shape.** The ab-wheel
winner had the best flatness of seven (0.4 dB) and 4.5 dB of shape error; a four-band
scoop took it to **0.53 dB** against the reference bed. Picking on the raw combined score
would have taken a track that swings 5.5 dB.

Duck it under the voice with `sidechaincompress`, **long release (~420 ms)** — a short one
lets the bed spring back between words, which is where it masked a quiet "n't".

**Sound effects:** Historical cue list removed (superseded 2026-10-08 by VIDEO-RULES "Sound effects on
transitions"): no sound on graphics; a low, soft swoosh only on a visible picture transition.
`sfxlib.whoosh()` and `riser()` raise an error.

### Step 7.6 — the finish and THE GATE  **gate: `audio_gate.py` PASS stamp on the exact delivered file**

The loudness finish is the last stage of `voice_chain.py`: measured gain + `alimiter` (delay
measured by cross-correlation and removed), −14 LUFS, **true peak −2.5 in PCM so the delivered
AAC lands ≤ −1.5** — measured on the ab-wheel mix at 256k, a −1.5 PCM target came out at +0.28
dBTP after the encoder. Then, on the EXACT file that ships:

    python3 .claude/skills/_shared/audio/audio_gate.py FINAL.mp4 --ab AB_his-vs-ours.mp4

Ten rows against Muhammad's pinned reference: L/R image ≥ +0.97, comb ripple, early decay ≤ 80 ms (the chain no longer dereverbs by itself; a fail is half of an opt-in),
10-band tone (mean ≤ 1.2 / max ≤ 2.5 dB), floor between words within 3 dB of his, dryness, −14 ±1
LUFS, speech spread, TP ≤ −1.0 dBTP, zero silent seconds, audio length = picture. It writes
`FINAL.mp4.audio_gate.json` with the file's sha256; **`qc_style.py`, the batch QCs and
`deliver.sh` refuse a file without a matching PASS stamp**, so a re-render without a re-gate cannot
ship. Send the A/B with every review copy.

---

## Step 8 — subtitles

> ## ⚠ RULE FLIPPED BY DAN, 2026-08-27: ORGANIC LONGFORMS GET **NO BURNED CAPTIONS
> AND NO WATERMARK.** Ship the `.srt` sidecar only.
>
> Muhammad's organic ab-wheel cut carries no captions and no watermark, and the clean
> frame is a measurable part of why Dan rates it above our cuts — burned captions force
> every graphic up, fight the pill system for the same band, and read utilitarian.
> Dan chose "No burned captions" explicitly (organic longforms; ads and Shorts keep
> their own rules). The gate's captions check is INVERTED for organic longform:
> **fail if burned captions are present**; require the `.srt` beside the master.
> Everything below about caption *timing and text* still applies — to the `.srt`.

The history, kept because the timing/text rules still matter for the sidecar:

| content | burned captions | `.srt` |
|---|---|---|
| organic longform (talking head, demo, workout) — Dan 2026-08-27 | **no** | yes |
| split-screen tutorial where a screen recording holds the frame | no | yes |

Historical (burned captions retired for organic long-form 2026-08-27): the placement notes
below applied when captions were burned; use them only for a format that burns captions.

* **Full-screen cards → SUPPRESS the caption.** The card carries its own headline; a
  caption on top is two texts saying different things. 21 of 212 cues were dropped this way.
* **Drop the fragment that arrives out of a card, too.** Suppressing mid-sentence leaves
  the tail behind: the viewer saw "…and I'll", then a card, then "to be using it." Drop
  any cue that follows a suppressed one and starts lowercase.
* **Set MarginV so the band clears everything else.** Section labels and lower thirds live
  at y 796–884; a framed inset window ends at y 933; the watermark sits bottom-right.
  MarginV 62 with a 58 px face puts captions at roughly y 950–1020, clear of all three.
* **Chunk on PHRASE boundaries, not on a word count.** A fixed 5-word cap produced
  "I'll show you why you" / "need to be buying an". Break on sentence punctuation, on a
  pause ≥ 0.26 s, or when the line would exceed ~40 characters — whichever comes first —
  and fold one-word orphans into a neighbour.
* **Word-time them from the FINAL VOICE**, then diff that re-transcription against the
  source words. The ab-wheel rebuild scored **99.26%** overlap, which is what proves the
  re-cut did not eat a word; the eight differences were transcription variants
  ("alright"/"all right") plus two real Whisper errors worth correcting in the caption text.

**Subtitles must be timed to the FINAL EDIT.** Source timestamps are meaningless after
cutting — on 8/3, 114 of 882 words no longer existed and every survivor had shifted.
`reference/make_srt.py` maps each word through the EDL:

```
render_t = beat_offset + (word_t − beat_start)
```

accumulating offsets from the **same 3-dp-rounded durations the build used**, so it
cannot drift, and dropping any word outside a kept beat.

**Validate by transcribing the FINISHED video and comparing the SRT against its own
audio** — 82/82 cues aligned on 8/3. **Never validate against the source transcript;
that only proves the mapping matches itself.**

**A CLUSTER of zero-length word timestamps is text Whisper INVENTED — drop it, or the
captions narrate a sentence that was never spoken.** Three shipped in the spray-tan rev-0
SRT and all three were proved absent by re-transcribing the source audio: "you're going
to be getting a shower before you get into bed at night.", "the amount of money you get to
spend on a spray tan is", and "you want to get the best effect. So, really,". Each is an
echo of a nearby real sentence. The rule that removes them without touching real speech
(`reference/make_srt_declump.py`): a **clump** is >=3 consecutive words that each last
<=0.05 s and together span <0.10 s. Drop the clump; drop the word AFTER it when that word
carries the clump's **dominant** timestamp (comparing against the clump's first or last
member fails both ways — a 0.04 s fragment can open the clump early, and a clump can END
on the timestamp where a perfectly real word begins); drop the word BEFORE it when that
word is itself a <=0.05 s fragment ending there. **Isolated** zero-length words are kept —
those are ordinary glitches on real speech.

**Break a timestamp tie on READING ORDER, never on the text.** `mapped.sort()` on
`(t0, t1, text)` tuples sorts a zero-length cluster ALPHABETICALLY, and the rev-0 file
shipped "is a amount get money of on spend spray the to you is tan that". Sort on
`(t0, original_index)`.

**Never `" ".join()` Whisper tokens.** Whisper splits `y'all` into `["y", "'all"]` and
`0.8` into `["0", ".8"]`, so a naive join renders **"What do y 'all guys think?"** and
**"0 .8 grams per pound"** in the finished captions. Suppress the space before any token
opening with `'`, `.`, `,`, `%`, `)` or `-`.

**Close a cue BEFORE appending a word that would overrun the character cap**, and wrap on
the word boundary nearest the MIDPOINT. Checking the cap after appending lets a cue run a
whole word past it, and a greedy first-line fill leaves the second line uncapped — that
combination produced 65-character lines. Closing early + balanced wrap took the worst line
from 65 → 48 chars with zero 3-line cues.

Format: max 2 lines, ≤45 chars/line, break on measured pauses ≥0.45 s, sentence ends, or
5.5 s; min 0.5 s per cue; no overlaps. **Extend the final cue to the true container
duration** — summed rounded beat durations come up fractionally short and clip the last
line (228.32 vs 228.648 on 8/3).

Upload in YouTube Studio: Subtitles → Add → **Upload file → With timing**. Never
"Without timing" — that discards our timings and lets YouTube re-sync.

---

## Step 8.5 — THE WATCH PASS  **`_shared/deliver/watch.py`** — REQUIRED; `watch:pass` is a hard gate row

Every metric above measures format. Nobody has looked at the moving picture until this runs, and the delivery
gate's `watch:pass` row refuses the file until somebody has (Phase 3, 2026-09-16: one module for all six video
skills; the per-skill watch scripts are gone).

```bash
python3 .claude/skills/_shared/deliver/watch.py <delivered file> --plan plan.json
#  -> logs/watch_pass.json  +  watch/sheets/*.jpg  watch/strips/*.jpg  watch/CHECKLIST.md
```

On the EXACT delivered file, in one pass: **(1) the scan, every frame at native rate** — frozen runs, black frames,
and discontinuities not at a boundary the plan declares, consecutive hits merged into one event, the threshold the
file's own noise; **(2) naked splices** — the instrument behind the gate row `cut:naked_splices` (a same-scene,
single-frame jump where the subject moves and the background does not; a push or a pan aligns and is not one);
**(3) graphic presence** — is each declared `graphics[].mov` actually in the delivered pixels (or does the picture
differ from `source_picture` there); **(4) a strip of the five CONSECUTIVE frames at −2/−1/0/+1/+2 for every
boundary**, plus the −1|0 pair at half size — the only thing that exposes a jump cut, a frozen beat or a mistimed
animation by eye (a 1 s contact sheet cannot, and `fps=1/N` sheets lag content by ~N/2 s); **(5) contact sheets of
exact frame indices** for the checklist items a strip cannot show (hair at the edge, a junk card, a label on his
face, a wide level, visual junk with no audio signature — look-aways, glasses, drinking, recomposing while talking).

**Then the judge.** Launch a **fresh subagent** (Step 8.6) with `watch/CHECKLIST.md`, every image in
`watch/sheets` and `watch/strips`, the delivered file and the `personmask` CLI. It gives EVERY image a verdict —
`clean`, `defect` (naming the checklist item and the time) or `expected` (a change the plan declares; it says which)
— as `findings.json` (`{"entries": [{"image", "verdict", "item", "t", "note"}]}`), then:

```bash
python3 .claude/skills/_shared/deliver/watch.py --judge logs/watch_pass.json --findings findings.json --by "<who>"
```

Put `"watch_log": "logs/watch_pass.json"` in `plan.json` and run the gate (`--format longform`). The row passes only
when the log names this file's sha256, every sheet and strip carries a verdict, and no defect is open. **A defect is
closed by a re-render** (new sha256, new watch pass) or by `"disposition": "accepted_by_dan"` with his words in the
note — never by editing the log. There is no skip flag. A log from one of the old per-skill watch scripts is refused.

The metric gate cannot see a black frame at a splice, a segment that froze, or a graphic that rendered to an `.mov`
and never reached the picture. The ad pipeline paid for this twice: attempt 2 passed 15/15 and Dan found 13
problems, eight of which a human sees in one viewing, and an earlier build shipped **all 7 lower thirds, all 3 CTA
pills and all 11 flashes invisible** with every metric green. For the graphic-presence check give the plan the
pre-graphics render as `"source_picture": "CUT_graded_NO-GRAPHICS.mp4"` (or each graphic's own `mov`).

⚠ **Check the app screenshots on any product card against the standing rules.** The
delivered spray-tan master carried the App Store screenshot `01-the-reveal.png` on its
"UPLOAD ONE PHOTO" card — the app's "Meet the new you." screen, which is a **side-by-side
BEFORE/AFTER**, on screen for 5.6 s at 18:04. `00-home-hero.png`,
`02-transformations-gallery.png` and `03-daily-brief.png` all carry a pair as well; only
04/05/06/07 are clean. A fresh headless-Chrome capture of the live upload screen is the
reliable replacement — and the live page's own example carousel shows a pair too, so cut
that band out.

### ⚠ Step 8.6 — AN INDEPENDENT SUBAGENT AUDIT IS PART OF THIS SKILL (Dan, 2026-09-01)

Use xreview for the delivered file.

**"I think calling Fable to review should be a part of this skill going forward."** In `/shortad-from-longform` it
has overturned the session's own "this is fixed" twice — once measuring a build just called centred at sd ~110 px,
39 % of talking frames beyond 70 px and two multi-second stretches where his face was cut by the frame edge, and once
catching that eyeball reads of "he is off to the left" were MIRRORED at three of four timestamps. So after the watch
pass, complete the native-size framing check with the compiled personmask CLI and torso anchor. For talk beats, record population statistics, every run beyond 60 px for at least one second and native-resolution verification. Check for visible panning introduced by re-centering. Keep that self-check separate from the blind xreview round. Run a fresh review on changed deliveries.

## Step 9 — QC, automated  **the shared gate, every time**

```bash
python3 .claude/skills/_shared/deliver/gate.py FINAL.mp4 --format longform --plan plan.json
```

`qc_style.py` and `qc_generic.py` were folded into that gate on 2026-09-11 (the `style:*`, `cut:*`, `container:*`
and `srt:*` rows, every bound in `_shared/deliver/formats.py` with its provenance) and deleted on 2026-09-16. The
lessons below still name them because they are where the rows came from.

**`qc_style.py` is the one that matters and it is the reason this skill was rebuilt.** It
measures the FINISHED FILE — not `chip_timings.json`, not the EDL, not your plan — because
the ab-wheel video's plan was fine and its picture was not. Every failure message names the
fix and the step number. Run it on the reference cut you are trying to beat as well; that
is how its thresholds were calibrated, and it is how you find out that a competitor's cut
breaches Dan's 30-second rule too.

### The technical checks (the original six)


Port the `/shorts` assertion suite and add:

- **Splice discontinuity** — max sample-to-sample jump at each join vs controls elsewhere
  in the same file. 8/3 scored 1.09–1.20× the control median. **Never compare loudness
  either side of a join** — the cut is deliberately in silence and speech follows, so it
  always false-alarms.
  **Normalise against the control DISTRIBUTION, not its median.** On the 30-minute Zepbound
  cut the controls spanned p50 = 613 … p90 = 2455 … max = 4069, so a join landing beside a
  loud syllable scored 6.4× the *median* while being completely ordinary for the file.
  A "> 3× median" rule reported **4 failures; re-transcribing all four from the finished
  render showed clean, continuous speech at every one.** Allow ~1.25× headroom over the
  ceiling too — one sample beating the max of 120 controls by 14 % is chance, not a pop. Fail a join only when its jump
  exceeds the file's own natural ceiling (the control max), and keep reporting the
  ×median figure so it stays comparable with the 8/3 baseline. This is the same lesson as
  the circular cut-cleanliness metric — the metric was wrong, not the media.
- **Loudness** — measured integrated LUFS within ±1 of −14. **When the SOURCE audio clips,
  render.py's own loudnorm will undershoot** — the 8/14 rolls peak at **+2.94 dBTP in camera**, so
  the −1 dBTP ceiling dragged the programme to −15.09 LUFS. Fix with a corrective measured-value
  pass on the finished cut (`-c:v copy`, audio only), feeding back the measured I/TP/LRA/thresh and
  `linear=true`; that landed −14.59 LUFS / +0.54 dBTP, better than the render on both axes.
  **Do not chase −1 dBTP with `alimiter`** — measured on this cut, every dB of true-peak control
  cost a dB of loudness (limit 0.79 → −15.08 LUFS, 0.63 → −16.25), because the clipping is baked
  into the recording. Hit the loudness target, report the true peak, and tell the shooter to drop
  the mic gain.
- **Duration vs plan.**
- **Sync spot-checks** — frames vs what he is saying. The only check that catches sync.
- **Graphics on/off** — sample mid-chip AND between chips to prove `enable=between()`
  windows actually close. **Assert a clear separation in EITHER direction, never that
  "chip == brighter".** A J2 chip is a dark box: on the doorway videos it raised the
  region's mean luminance (white Impact on near-black, 61→83 vs 35 between chips), but on
  the supplements video — a bright granite counter — it *lowered* it (107→115 vs 123). A
  `max(off) < min(on)` test reported a false failure on a video whose chips were rendering
  perfectly.
- **No artificial mid-speech splits** — assert no two adjacent ranges are closer than
  0.20 s. **Guard this on `source` when the video is cut from several rolls**: across a roll change
  the arithmetic is meaningless and reports gaps like −72 s as "artificial splits" (it did, three
  times, on the ab-wheel cut). This is the one defect the splice metric structurally cannot see: render.py's
  30 ms fades produce a brief amplitude *dip*, and max-sample-to-sample-jump only detects a
  *step*. The builder now flags it too.

**When a QC metric fails, verify the METRIC before "fixing" the media.** This has now
paid for itself repeatedly: the word-presence check produced two false clip reports on
8/3 (Whisper re-transcribed "proteins"→"protein" and "set"→"saved" — the audio was fine),
and the circular cut-cleanliness metric in Step 3 reported the exact opposite of the truth.

---

## ffmpeg traps paid for in this pipeline

- **`drawtext` is broken in the static build** (`Fontconfig error: Cannot load default
  config file`) — it silently produces empty text even with `textfile=`. Burn text with
  **PIL into a PNG** and `overlay` it. That is what `reference/build_gfx.py` does.
- **Overlay fades need a timeline shift.** A `-loop 1` PNG starts at t=0 while the main
  video is at T0: `format=rgba,fade=…:alpha=1,setpts=PTS+T0/TB` then
  `overlay=…:enable='between(t,T0,T1)'`.
- **`silencedetect` parsing:** `sed 's/.*silence_/silence_/'` is greedy and turns
  `silence_end: … | silence_duration: …` into `silence_duration`. Regex the raw output.
- **`volumedetect` logs at info level** — `-v error` suppresses `mean_volume` entirely.
- **zsh eats `$VAR:l`** as a case modifier. Use `${VAR}:linear=true` in loudnorm args.
- **Python 3.9 f-strings cannot contain backslashes** — write regex parsers as files.
- All the `/shorts` traps still apply: `-loop 1` stills are infinite (need `-t` +
  `shortest=1`) and default 25 fps (pin `-framerate`/`-r`); `overlay` adopts its first
  input's rate; `execFileSync` loses ffmpeg's stderr.
- ⚠ **`alimiter` DELAYS THE WHOLE PROGRAMME BY ITS `attack` TIME, and our standing loudness
  finish uses it.** Measured on V4 (2026-08-28): `alimiter=…:attack=5` shifts the output by
  **exactly 219 samples = 4.966 ms** at 44.1 kHz — correlation 1.0000 against a gain-only
  render, at three checkpoints. Every master finished with `loudnorm + alimiter level=disabled`
  has been ~5 ms late against its own picture. Inaudible on a talking head, but it is free to
  fix and it corrupts any lip-sync measurement made against the source:
  `…,alimiter=…:attack=5:…,atrim=start_sample=219,asetpts=N/SR/TB,apad` with `-t <duration>`.
  **Verify by cross-correlating the finished audio against the source at several checkpoints —
  it must read 0.000 ms.**
- **A dynamic `loudnorm` is not what you asked for.** `linear=true` is only a *request*: if the
  measured true peak means the target I and TP cannot both be met by one gain, ffmpeg silently
  falls back to `dynamic` and compresses the programme (on V4 it took LRA 4.40 → 4.20). Prefer
  an explicit `volume=<gain>dB` + `alimiter`, and read `normalization_type` in the pass-2 JSON.
  ⚠ **Reading the JSON is not enough — prove it on the finished MP4** with
  `_shared/audio/audio_gate.py OUT --reference-mix SOURCE --verbatim` (its `verbatim level` row is
  `gain_flatness.py`'s test, deleted 2026-09-16), which takes the per-second level against the source and
  fails on any second sitting ABOVE the constant gain. That is what a fallback-to-dynamic looks like, and it is why Dan rejected the Ad-1
  vertical on 2026-09-02: 133 of its 232 seconds were being pushed up, by as much as 5.3 dB,
  while every correlation and loudness check read green.
- **AAC overshoots the WAV's true peak, and by how much depends on the content.** Same chain,
  two builds of the same video: 0.14 dB overshoot with one bed, **0.99 dB** with another. Do not
  set the limiter from a remembered number — sweep it, encode, and measure the true peak **on the
  finished MP4**.

---

## Delivery

Keep **every stage** as its own file so any single stage can be A/B'd or rolled back:

```
roughcuts/
  A_<engine>.mp4              rough cut, camera only
  SPLITSCREEN_v1.mp4          + screen recording
  SPLITSCREEN_v2_graded.mp4   + color
  SPLITSCREEN_v3_graphics.mp4 + graphics         <- the deliverable
  SPLITSCREEN_v3_graphics.srt subtitles
  edl_*.json, ground_truth.json, *.py            the recipes
```

Media stays out of git — **run `git check-ignore -v` on the output folder before staging
anything.** Copy any new script into this skill's `reference/`.

**Intermediates on the external drive; FINISHED VIDEOS in the project folder.**
Dan's standing instruction (2026-08-21): *"Going forward, save your final videos in the
project folder rather than on the hard drive."* So:
- **Working dirs → an external drive's `/Volumes/*/_edit_work/`, chosen by `python3 .claude/skills/_shared/renderq/renderq.py workdir <JOB> --need <GB>`** (the job's existing
  folder, else the least busy drive with room; VIDEO-RULES "Video builds: the render queue", 2026-10-20). Frame dumps
  and test renders go in `renderq.py scratch <JOB>` (internal SSD). Raw rolls, extracted audio, `clips_graded/` and the pre-loudnorm
  intermediates are tens of GB. The 8/3 shoot alone is 118 GB and the boot disk sits near
  99 % full — never point a working directory at it.
- **`FINAL_*.mp4` + `.srt` + chapters + the recipe files → the project folder**, in
  `claude edited long form content/<NN - Title>/`.
- **NEVER delete `clips_graded/`.** It IS the segment cache — deleting it turns a
  one-beat revision back into a full re-render. That is the whole point of the cache.

**The repo is PUBLIC, and finished videos now live inside it.** `.gitignore` carries a
global `*.mp4` / `*.mov` / … rule for exactly this reason: two folder-name rules have
already failed after a rename (`YouTube Content/` leaked 8.3 GB in 2026-08;
`EDITED 8-20-26/` arrived unignored when Dan renamed it). Extensions don't get renamed.
**Still run `git check-ignore -v` on the delivery folder after any rename** — the rule is a
backstop, not a licence to skip the check.

**Ship the recipe next to the video.** Each delivered folder carries `FINAL_*.mp4`,
`FINAL_*.srt`, the pre-graphics `CUT_v1_graded.mp4` as a rollback point, plus `edl.json`,
`ranges.py` and `chips.py`. With the segment cache working, those three text files are all
a revision needs.

Review copies of 45 s or longer also go in `Videos to Review/`, and review pages are served with
`review_server.py` (VIDEO-RULES "Review videos also go in `Videos to Review/`", 2026-10-08). When Dan
finalizes: set the Edit Queue job `finalized`, delete that video's `Videos to Review/` copies, run
`review_server.py PORT --remove`, then write the one `/video-setup` handoff (five Codex thumbnails;
VIDEO-RULES "Thumbnails: the five, each its own design", 2026-10-13).

### Long renders: NEVER poll for a filename, and always signal DONE

A spray-tan rev-1 background task sat "Running" for **20 hours after the render had
finished** (2026-08-22). Nothing was wrong with the video — it was complete and QC'd on
disk at 18:12 the previous day. The watcher was a `while [ ! -f "$OUT" ]; sleep` loop, and
it was watching a filename the render never wrote under that name. Dan saw a blinking dot
and did not review a finished video for a day. **That is the real cost: not machine time,
review latency.**

Rules, in order of preference:

1. **Builds go through the render queue, in the background** (VIDEO-RULES "Video builds: the render queue",
   2026-10-20): `python3 .claude/skills/_shared/renderq/renderq.py run --group <VIDEO> -- bash render.sh`
   with `run_in_background`; see the line with `renderq.py status`.
2. **Let the background task's exit report completion; never poll for a filename** (`[ -f "$OUT" ]`).
   A filename can be renamed, moved by an atomic write, or written to a temp path first.
3. **No hand-written wait loops.** The queue decides when a step starts; a killed waiter loses its place.
4. **The build script must print WHY it exited**: `RENDER COMPLETE` or `RENDER FAILED (code N)`.
5. **Verify the artifact after the wait, don't infer it from the wait.** `ffprobe` the
   output for duration and stream count. The wait tells you the process ended; only the
   probe tells you the video is good.

**Ending a session: the delivery message must be unmistakable.** Dan reads the task list,
not the transcript. End with the finished file's **path, size and duration as measured by
`ffprobe`** and the words *ready to review*. If any background task is still listed as
running when the work is actually done, say so explicitly and tell him to clear it.

**Dan's own check, when a dot is blinking and he isn't sure:** `python3 .claude/skills/_shared/renderq/renderq.py status`
lists every running and waiting build, including builds outside the queue. Then check the file itself: a recent
timestamp and a sane size means it's done.


---

## Judgement calls Dan has endorsed

- **Split screen over PiP** for a vertical screen recording in a horizontal video.
- **SRT over burned-in captions** for longform.
- **No static intro title cards**; the opener follows VIDEO-RULES "The first 5 seconds get the most effort" (2026-10-08).
- **Rough cut A (word-boundary cuts)** over the silence-snapped alternative.
- The **`®` is not used** on YouTube titles or channel metadata.

## Production notes for the shoot

- **Shoot 4K.** The 8/3 shoot was 1920×1080, so there is **no headroom to punch in or
  reframe** — any crop softens. Recommended to Jeff: **XAVC S-I 4K, 3840×2160, 29.97p,
  10-bit 4:2:2, S-Cinetone, LPCM** — same All-Intra format he already shoots, just bigger.
  All-Intra matters for us specifically because we extract ~20 short segments at arbitrary
  timecodes and Long-GOP has to decode back to a keyframe every time. Cost: ~2 GB/min vs
  ~400 MB now. Fallback if storage binds: XAVC HS 4K 10-bit 4:2:2 200 Mbps (H.265).
- **Keep S-Cinetone, not S-Log3** — it graded cleanly and needs no conversion LUT.
- **Shoot 2 seconds of a grey card at the head of each lighting setup.** Its absence is
  why white balance had to be inferred from a microwave door, and why it was misdiagnosed
  the first time.

## FRAMING STANDARD (LOCKED 2026-09-08, from /ad-edit) — the top of Dan's hair is never cut

Every crop of Dan on camera is anchored to the measured top of his hair, two levels (hair to belly button, hair to shorts line),
and checked on every review preview, not only the delivered file. Rule, thresholds and checks: VIDEO-RULES "Head and hair
clearance blocks review delivery" (2026-10-20). Tools: `longform-edit/reference/ro10/hair_first.py` and `haircheck.py` (dense
rendered-picture sampling), `website-video/reference/recipe/hairdet.py` and `hairgate.py` (hair-top proof and every-frame
top-edge check). Background: /ad-edit Step 3 "FRAMING STANDARD", lessons 108-109.

## Shared kit: the analysis card (Dan-approved on RA-01, 2026-09-18; Soft Blue Light since 2026-10-14)

When a line says the app ANALYSES the picture and builds the plan, use the shared HyperFrames card
`_shared/hyperframes/analysis-card/` (kind `analysis` in `from_plan.py`, `build.py` for 16:9) instead of inventing a graphic
(VIDEO-RULES "The analysis card is Soft Blue Light, built with HyperFrames", 2026-10-14). The J2 `_shared/adkit/analysis_card.py`
is only for re-exports of films approved with it (RA-01). Geometry and chip rules: `_shared/adkit/README.md`.

## Landscape presenter films: traps from RO-38 R2 (2026-10-30)

An independent review failed the first full render on these; recipe in `/Volumes/Expansion/_edit_work/RO-38/round2/recipe/`.

- **Side card over a take join is a naked jump cut.** The card forces one framing on both sides of the join, so no size change hides it. Start or end the card on the join.
- **Side card shift:** use the `softblue.shift_presenter` geometry (stretched wall, 50 px feather, fixed), never a blurred copy and never an on-screen slide. Set `c0` left of his widest reach under that card, measured from the person mask (arms reached 292 px on a card where the default 440 would have smeared them).
- **Same-size alternation can undo a framing lock.** A pass that flips the later of two equal shots put two lower thirds back on the wide shot. Lock shots under a lower third and walk the change backward.
- **`-ss` between source frames repeats the first frame** at about one cut in six. Seek to `(ceil(t * fps) - 0.25) / fps`.
- **Words near a shot edge land in both shots** of a word map, doubling them in the SRT. Dedupe on roll, source time and word.
- **Check clip length against the slot.** A library clip that runs out freezes its last frames; the scan's 8-frame minimum missed a 7-frame freeze.
- **A picture cut inside one take must keep the audio continuous.** Rounded shot times slipped the lav 3.9 ms at two zoom cuts, a one-sample step of 0.7 full scale in the middle of a word that no gate row saw. Carry the sample offset across reframes; crossfade only at real take joins. Same film: a clip that covers a take join starts on that join, or the card before it runs over the clip.
- **Dan's pick for tight-framed landscape footage (RO-38, approved):** wide, 1.2x close-up, and a 1.5x head-and-shoulders only under the section cards, about 25 seconds in a 5-minute film. Rep clips show a complete rep from top to top, never the setup.
- **Lateral raise clips:** judge the arm height at the peak of the rep before using one under "no higher". The B0673 side view and poolside B0450 both read too high; B0676 and B0677 read level.

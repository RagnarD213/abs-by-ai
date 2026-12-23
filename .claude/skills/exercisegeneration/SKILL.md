---
name: exercisegeneration
description: "Create an AI exercise demo for the Abs By AI Trainer when no real footage exists. Use for “generate this exercise,” a looping gym rep with Dan's form cues or a batch from the exercise library. Excludes general concept clips, ad production and personal photo work."
---
For Abs By AI, first read `Docs/rules/video-editing.md`, `Docs/rules/ai-generation.md` from the project root.

Choose the next review milestone using [daytime and overnight review pacing](../_shared/PRE-RENDER-APPROVAL.md#daytime-and-overnight-review-pacing). Apply it when starting or resuming an edit. Finish the full review cut once critical decisions such as new backgrounds and counters are settled. This timing takes precedence over older routine approval stops below. Respect explicit holds and required permissions.

## When to use

Generate a photorealistic AI exercise demo video for the Abs By AI Trainer — AI-Dan (Dan's likeness in the logo tank top) performing the movement in the canonical gym as a seamless looping rep, narrated by Dan's cloned voice reading the form cues. Use whenever Dan asks to generate exercise demos, demo videos, replace stick figures, or run a batch of exercises from the library — even if he doesn't say "/exercisegeneration". For ad videos use /make-ad; for retouching Dan's real photos use /photo-edit.


For transformation photos, use the framing, live-camera break and first-person labels in the shared VIDEO-RULES.md section “Transformation photos in every video edit.” Check each subject’s centering, arm room and visible clothing in the rendered card.

For moving AI scenes that require disclosure, use **Dramatization - AI Generated Animation** in phone-readable gray type centered at the bottom of the generated picture for its full duration. Follow the [shared scene disclosure standard](../_shared/VIDEO-RULES.md#ai-generated-scene-disclosures), including for clips inside other footage. It supersedes older moving-scene label examples.

Choose the next review milestone using [daytime and overnight review pacing](../_shared/PRE-RENDER-APPROVAL.md#daytime-and-overnight-review-pacing). Apply it when starting or resuming an edit. Finish the full review cut once critical decisions such as new backgrounds and counters are settled. This timing takes precedence over older routine approval stops below. Respect explicit holds and required permissions.

> **Timing correction (Dan, 2026-11-16).** Target 10–15 seconds for every new or revised narrated exercise demo, never under 10 seconds. Avoid dead air at the beginning, between instructions and at the end. Keep only natural brief phrasing pauses, with cues aligned to the visible movement. End the picture when the final complete spoken word and its natural decay finish. Never pad the length with silent reps, a hold or room tone; add useful setup, movement, tempo, breathing or mistake explanation when needed. Existing approved demos stay approved. This overrides older duration, lead-in and tail instructions. Follow VIDEO-RULES and check actual delivered word/picture endings and every internal pause.


Follow the [review handoff](../_shared/VIDEO-RULES.md#send-every-review-round-to-the-requesting-chat) for every reviewable round, including a separate worker on either Mac.

## Video editing task names (Dan, 2026-12-12)

Use the [shared video editing sidebar naming rule](../_shared/VIDEO-RULES.md#video-editing-task-names-dan-2026-12-12) at the start of an editing or review task. Support work within an existing edit keeps that task's name and round.

> **Generation routing (Dan, 2026-11-08; Claude and Codex).** Try video on Dan's Google AI subscription through Flow first, and attempt START/END stills there too. Preserve required Codex subscription comparisons. Paid image/video APIs are fallback only after a recorded subscription failure or failed output quality check, within existing spending authorization. Historical paid/native-1080p recipes below do not bypass this attempt. Read `_shared/IMAGE-GENERATION.md` and `_shared/veo/README.md`; verify current export options and actual logo quality rather than assuming Flow's old limits.

> **Real B-roll first (Dan, 2026-11-13).** "Redo everything that we have B-roll with, with real stuff, and only things we don't have B-roll with will be done with AI." Search `clip_library.py find "<exercise>"` before generating anything. Real footage exists: build a real demo (`Handoffs/handoff-20261109-real-broll-exercise-demos.md`, batch handoffs in `Handoffs/real-demos/`), not an AI one. This skill is for movements with no real footage only.

Read `_shared/VIDEO-RULES.md` first.

# Exercise demo generation ("keyframe-locked" AI-Dan demos)

Produces one finished asset per exercise: a 10–15s MP4 of AI-Dan performing clean looping reps with
Dan's cloned voice coaching the form. Proven end to end on `bw-squat` (2026-08-19, Dan-approved) and on
batch 1 — `pushup`, `reverse-lunge`, `plank` (2026-08-19/20, all three Dan-approved after one revision
round; finals at `Media/exercise-demos/<id>/<id>-AIDAN-narrated-FINAL.mp4`).

When Dan approves a demo, register the `-FINAL` file in the clip library:
`clip_library.py add FILE --kind ai --category exercise-demos --people ai-dan --status used-final --used-in "app trainer" ...`
(`_shared/cliplib/README.md`).

## Mandatory empty-background motion check (Dan, 2026-11-08)

Unused equipment in an empty gym stays completely still. The selected exercise's own driven apparatus is the only equipment allowed to move, and only causally with the rep. Check the complete native-resolution unit and final narrated master with `reference/background.py VIDEO --plate CLEAN_PLATE --masks FRAME_MASK_DIR --report REPORT.json`, through the render queue for heavy checks. Masks repeat per unit for the narrated loop; they exclude ONLY the person, held props and mechanically driven apparatus at each frame, never a whole cabinet because a bar crosses it briefly. Review mask overlays independently. The gate compares each exposed pixel to its first unoccluded observation, so newly revealed background is not compared with the foreground bar that once covered it. It checks every frame and saves exact video/mask hashes and worst-frame evidence. Every raw take still receives clipcheck and the independent reviewer; apply this dense background check on raw takes when suitable masks exist, and always on the final unit and delivered review master. A failed background gate or a reviewer finding unexplained background movement blocks review delivery; handle other findings under Dan’s actual job instructions and shipping bar. Rebuild/freeze the actual unused background, or regenerate on the Google subscription if needed. Dan may authorize slowing a specific movement phase; that does not waive the background or anatomy checks.

## Fixed assets — never regenerate these

| asset | path |
|---|---|
| **Canonical character still** (AI-Dan, black tank, white Abs By AI logo, THE gym — Dan-approved) | `Media/exercise-demos/_character/ai-dan-canonical.jpg` |
| **Narrator voice** (clone of Dan's real workout-video voice, Dan-approved) | MiniMax voice_id **`R8_NE3EBC2N`** (`Media/exercise-demos/bw-squat/dan-real-voice-id-v2.txt`) |
| Exercise copy (setup / execution / mistake per exercise) | `public/exercises.js` |
| Image route | Google subscription in Flow first; `_shared/blind-image/FLOW-IMAGE-RUNBOOK.md`. Codex subscription comparison/fallback: `_shared/codex-image.sh`. Paid API only after recorded subscription failure. |
| Working scripts from the proven run (Veo invocation, VO gen, demucs reclone) | `Media/exercise-demos/bw-squat/*.js` |
| Batch runners from batch 1 (multi-exercise Veo/Kling + multi-script VO) | `Media/exercise-demos/run-batch1-videos*.js`, `gen-vo-batch1.js` |
| Static ffmpeg/ffprobe (no Homebrew on this Mac) | `Media/video_edit/bin/` |

All of `Media/` is gitignored (public repo) — verify with `git check-ignore` before staging anything.

## Per-exercise recipe (subscription first; historical API costs are reference only)

1. **START still** — attempt on the Google AI subscription in Flow using
   `Media/exercise-demos/_character/ai-dan-canonical.jpg` as the reference. Keep required Codex subscription comparisons. Generate **2 candidates**.
   Prompt pattern (see `bw-squat/start-prompt-dan.txt`): "The EXACT same man as in the reference photo —
   reproduce his face with high fidelity (same facial structure, eyes, nose, smile lines, short
   black-and-gray faded haircut, skin tone), same black tank top with the white Abs by AI logo, same
   gym" + an explicit anatomical description of the start position (name every joint angle and contact
   point) + "full body visible head to feet, static tripod framing, 16:9, photorealistic, one person
   only". Side profile for hinge/squat moves; pick the camera angle that makes form legible.
2. **END still** — EDIT the chosen start still with the same model ("Edit this photograph. Keep the
   exact same scene… change ONLY his position…"). **State depth/range EXPLICITLY and aggressively** —
   "until his thighs are FULLY PARALLEL — hips at knee height, NOT a shallow half squat" was required;
   a polite "about 90 degrees" produced a half squat. Name what stays planted ("both feet remain
   completely FLAT in the exact same spot — heels never rise"). **Floor-proximity bottoms (push-up,
   lunge rear knee) take TWO iterative edits**: even the aggressive language stops ~half way on the
   first try — edit the partially-lowered frame itself with "lower him the REST of the way / the FINAL
   inch, chest barely ONE INCH above the floor". Budget 1–2 bottom retries for any pressing or
   kneeling-depth movement. **When editing an already-edited still, anchor the camera explicitly**
   ("the camera does NOT move — the background machines, windows and floor remain in exactly the same
   place in the frame") — chained edits drift the camera lower otherwise, and a drifted end frame makes
   Veo morph the camera mid-rep.
3. **QC stills yourself frame-level** (likeness vs canonical, joint angles, contact points, scene
   consistency) — Dan reviews finished videos in batch mode, but a wrong still is a 13¢ fix and a wrong
   video is $2.40, so gate hard here.
4. **Veo legs — one for in-place moves, TWO for step-based moves** — use Google Flow on the subscription first (`_shared/veo/README.md` and `FLOW-RUNBOOK.md`), with reviewed START and END frames. Check current export resolution and logo quality. The paid Replicate `image` + `last_frame`, native-1080p recipe is fallback only after documented subscription failure. Motion prompt couples planted feet, locked camera and fixed unused background, with one continuous controlled movement.
   - **In-place moves (squat, push-up)**: ONE 6s leg; the clip usually contains a full down-up cycle
     to extract.
   - **Step-based moves (reverse lunge, split squat, step-up): TWO legs, 4s each** — descent
     (start→bottom) AND ascent (bottom→start, `last_frame` = the start still). **Reversed-footage
     palindromes are BANNED for step moves** — Dan rejected the v1: reverse playback of a step-back
     reads visibly wrong as a "return". 4s legs (~$1.60) leave less room for extra reps than 6s.
   - **Submit Veo jobs SEQUENTIALLY** — two simultaneous creates 429-throttle on Replicate.
> **⚠ WHERE THE MANDATORY SCRIPTS LIVE (2026-09-09).** `mono.py`, `ghost.py` and `qc.py` are in
> **`.claude/skills/exercisegeneration/reference/`**, in the repo, and are the copies to run. Until
> 2026-09-09 they existed ONLY in `Media/exercise-demos/_r2/`, which is **gitignored** — so this
> SKILL.md named them as MANDATORY on every rep while they lived on one machine, in a scratch folder,
> with batch 2's ten exercise ids compiled into `qc.py`. A rule enforced by a script that is not in
> the repo is not enforced. All three take `--dir <demos root>` (default `Media/exercise-demos`);
> nothing about what they measure changed. The `_r2/` copies are left in place for batch-4 work.

5. **Extract the clean rep — THE GATED CUT PIPELINE (mandatory; supersedes all earlier frame-sheet
   advice).** Veo obeys the ENDPOINTS but NOT the rep count, it settles/wobbles at segment boundaries,
   it bobs at the bottom of hinges, and it animates background machinery. Every one of Dan's
   double-pump rejections traced to skipping a gate below. Per leg:
   a. **Region-scoped distance signal** (`reference/mono.py analyze <id> <leg> [x w y h]`, crop scoped to
      the moving part — hands for pushdowns, torso arc for hinges, feet strip for anything planted).
      Whole-frame signals SATURATE once the body leaves the start pose and hide limb-level reversals.
   b. Choose a **strictly monotonic window** (mono.py `cut` refuses >8% dips).
   c. **VELOCITY-BOUNDARY check**: compute frame-to-frame velocity (24fps consecutive diffs, region
      crop). The segment must be ONE clean velocity bell. TRIM boundary frames where velocity decays/
      oscillates before the real movement (settle wobble). If the distance peak arrives at high
      velocity (overshoot-then-backslide), cut AT the peak and append a ~0.17s `tpad` clone HOLD of
      the extremum frame before the reversed half — reads as a squeeze, kills bounce and backslide.
   d. Palindrome (in-place moves) or two-leg xfade (step moves, unchanged from batch 1). Loop must
      start at the exercise's REST pose (reorder rev+seg when the leg was generated bottom-first).
   e. `mono.py qcunit` — the unit must be one unimodal pulse (≤10% secondary bumps), and verify the
      loop junction is a SINGLE velocity dip (bench final: 0.46→0.03→0.30 = one touch-and-go).
   f. **`reference/ghost.py` background scan.** If ANY stray machine motion flags: don't spot-patch —
      **FREEZE THE WHOLE BACKGROUND**: overlay the live video cropped to the subject's corridor onto
      a full-res frame-0 still (`crop=W:1080:X:0` + `overlay=X:0`). Locked camera makes the seam
      invisible. Size the corridor from a motion heatmap and remember hips travel BACKWARD in squats/
      hinges. Re-scan (STRAY=NONE) and eyeball 3 frames for clipping. Equipment the subject actually
      uses (his own cable stack) keeps moving — everything else must be dead still.
   g. Tempo-normalize the unit into the 2.5–4s band (`setpts`, add `minterpolate` when stretching
      >1.05x).
   The old ≤0.5s frame-sheet sampling is DEPRECATED as a cut-selection method — it missed three
   double pumps in one batch; sheets are for form QC only, the gates above decide the cut.
6. **Voiceover** — `minimax/speech-02-hd`, `voice_id: 'R8_NE3EBC2N'`, `speed: 1.0`, `emotion: 'auto'`.
   Script: **open with "Here's how to do the [exercise name]."** then 3–5 cues built from the
   exercise's `setup`/`execution`/`mistake` copy in `public/exercises.js`, `<#0.3#>` pauses between
   cues. Target 10–15s total, with useful explanation and no dead air. Pattern: `bw-squat/clone-dan-voice-v2.js`.
7. **Assemble** — loop the rep only as needed to cover the useful 10–15-second narration (`-stream_loop N-1`), with no padded lead-in or tail; end with the final complete word and natural decay,
   then mux with cue placement tied to the visible movement (`-c:v copy -c:a aac`); do not add a fixed silent one-second delay. **Do NOT use `apad` or `-shortest` with
   filter_complex** — this Mac's static ffmpeg 6.0 hangs on the first and segfaults on
   `apad=whole_dur`. Build video first, mux plain.
8. **Deliver** — send the finished MP4 in chat (batch = a review set). Dan is the form authority;
   nothing ships unapproved.

### Static holds (plank, wall-sit, side plank…)
No rep to interpolate: generate ONE still of the hold, then a single short i2v clip ("HOLDS the
position completely still… the only movement is subtle natural breathing, camera static") —
**`kwaivgi/kling-v3-video`, `duration: 5`, `mode: 'standard'`, `generate_audio: false` (~$0.35)**;
keyframe locking is unnecessary and it works first try (proven on plank, approved unrevised).
**Palindrome the 5s clip (fwd + reverse) for a guaranteed-seamless 10s loop unit**, then loop under
the VO the same way — breathing is symmetric, so reversal is invisible here.

## Costs
2 stills $0.27 + 1 edit $0.13 + 1 Veo leg $2.40 + VO ~$0.01 ≈ **$2.85/exercise one-take, ~$3.50 with a
still retry**. Step-based moves: add a second bottom edit + a second 4s leg ≈ **$4.50–5.50**. Static
holds are the cheapest: 1 still + 1 Kling clip ≈ **$0.50**. Batch 1 measured: 3 exercises incl. one
full revision round ≈ $13. State the estimated batch cost before running; the standing cap is
$25/session unless Dan authorizes more in the starter prompt.

## Traps (each cost real money or a redo — do not re-derive)
- Replicate's `google/nano-banana-pro` hard rate-limits (E003); the Google-direct runner is the door.
- Veo invents a DIFFERENT voice per clip — never use Veo native dialogue for library narration.
- The READY-FOR-UPLOAD YouTube videos have a continuous music bed; any future voice recloning must run
  demucs vocal isolation first (`ryan5453/demucs`, `stem:'vocals'` — see `bw-squat/reclone-v2.js`).
- Veo `image`+`last_frame` with plain i2v (no end frame) breaks physics mid-rep; with both frames it
  still ignores rep count — hence step 5.
- Dan's cue set for the squat: toes ABOUT PARALLEL (note: `public/exercises.js` says "toes slightly
  out" — unresolved discrepancy, flag when generating squat-family VO), ~90°, chest up/back flat, don't
  bend forward.
- Sparse QC frames (5–6 across 6s) missed a bounce twice; always sample ≤0.5s.
- **A deeper `last_frame` propagates depth into the whole leg** — the v2 push-up's mid-rep bottom
  matched the deepened still with no prompt change. If a rep looks shallow, fix the END STILL, not the
  motion prompt.
- **Dan's revision bar is the reference-video standard**: reverse lunge = PureGym `xrPteyQLGAo` (rear
  knee ~1 inch off the floor, one smooth ~3s down-up, torso upright). When he supplies a reference,
  study it frame-by-frame BEFORE regenerating. `yt-dlp` is blocked by YouTube SABR on this Mac — use
  the Browser pane instead: pause the player, arm a `setInterval` re-pause loop, kill autoplay (or it
  navigates away mid-study), then seek `video.currentTime` and screenshot each pose.

## Later phases (separate tasks, not this skill)
App integration (lazy `<video muted loop playsinline>` behind the stick-figure fallback, 3 call sites
of `getExerciseAnim` in `public/index.html` ~8010/8059/8137, iOS+Android retest — media in workout
cards is a native-retest trigger row), the "AI-generated demonstration" label, and hosting (repo is
public and `.git` is ~20 GB — likely a bucket/CDN, decision pending).

---

## Batch 2 findings (20 exercises, 2026-08-19) — read before the next batch

Batch 2 ran 20 in-place/static exercises in one session and is the first batch large enough to show
where the recipe actually breaks. Working scripts are preserved at `Media/exercise-demos/_batch2/`
(`spec.js` holds all 20 definitions + motion prompts + VO scripts; `gen-stills.js`, `gen-ends.js`,
`run-veo.js`, `run-kling.js`, `gen-vo.js`, `buildrep.py`, `assemble.js`, `qc.py`, `sheet.py`).

### Scale the batch by CLASS, not by count
All 20 were chosen as **in-place reps** (one Veo leg) or **static holds** (one Kling clip). No
step-based move was included, so no exercise needed two legs. That single choice is what made 20
affordable and fast. **Front-load the in-place and hold classes; save step-based moves for their own
batch**, where the two-leg + xfade recipe is the norm rather than the exception.

### 8 of 20 start stills failed the first pass, on eight predictable axes
Generate **2 candidates**, QC hard, and expect ~40% to need a second, more forceful prompt. The
failure modes and the language that fixed each:

| failure | what came back | the fix |
|---|---|---|
| **depth** (wall-sit) | knees ~130°, standing high | "hips exactly as LOW as his knees — thighs form a perfectly HORIZONTAL line… as if sitting in an invisible chair" |
| **pose-class confusion** (hollow-hold) | a V-sit / boat pose | name the wrong answer: "this is NOT a V-sit, NOT a boat pose"; then give absolute distances — "shoulder blades only three inches off the mat", "legs only twelve inches off" |
| **regression ignored** (knee-pushup) | a standard push-up | "his KNEES are ON THE FLOOR bearing his weight… his feet and toes do NOT touch the floor at all" |
| **shape geometry** (pike-pushup) | a long shallow plank | "feet walked in CLOSE to his hands… body folded almost in half… hips almost directly ABOVE his shoulders… a sharp, narrow, TALL inverted V" |
| **torso angle** (chair-dip) | a reclined reverse plank | "torso UPRIGHT and close to VERTICAL — shoulders stacked directly above his hips… chest faces forward, not up at the ceiling" |
| **foot detail** (split-squat) | back heel flat | "the BACK HEEL IS LIFTED HIGH — only the ball and toes touch, the raised heel clearly several inches up in the air" |
| **wrong phase** (crunch) | already crunched up | "head, shoulders, shoulder blades and entire upper back resting FLAT DOWN, completely relaxed and NOT lifted at all" |
| **framing headroom** (db-shoulder-press) | overhead lockout would crop | "WIDE full-body shot… a very generous amount of EMPTY SPACE ABOVE HIS HEAD, at least the height of his whole head and shoulders again" |

**Estimate the travel before accepting a frame.** For an overhead press the hands finish at roughly
1.3× shoulder height off the floor — measure that against the frame edge rather than eyeballing it.

### If a still comes back at the WRONG PHASE, keep it and reverse the pipeline
`glute-bridge` and `superman` returned the finished (top) position when the start was asked for.
Don't regenerate — **use it as the END still, write an edit prompt that moves BACKWARD to the start,
and flip the Veo leg** so `image` = the edited start and `last_frame` = the original. Same cost, and
the camera anchoring is just as good. `run-veo.js` has a `FLIP` set for exactly this.

### Automate rep extraction with a motion signal, but know where it lies
`buildrep.py` samples the leg every 0.1s, computes mean-abs pixel distance of each frame from frame 0,
takes **t=0 → the first prominent peak** as the one-way movement, then palindromes it. That handled
14 of 17 unattended. **It under-triggers when only the limbs move against a busy gym background**
(db-shoulder-press, leg-curl): the signal amplitude collapses to noise and the detector fires early.
**Rule: if `peak_val` is under ~70% of `global_max`, pull a contact sheet and pass the segment in by
hand** — `buildrep.py <id> <t0> <t1>` takes a manual override.

### Palindrome is the correct default for every in-place move
Push, press, curl, raise, extension, crunch, bridge, pike, dip, calf raise — the reversed descent
reads as a real ascent because the motion is symmetric, and the loop join is seamless by
construction. Trim one frame off the head of the reversed segment or the join hitches.
**Only step-based moves need two genuine legs** (batch-1 finding, unchanged).

### Small-range moves need tight framing AND a shorter Veo leg
`calf-raise` failed twice at the wide framing used for everything else: at that distance a heel lift
is a few pixels, and Veo filled the time with a body sway instead. **Two changes fixed it:** reframe
so he FILLS the frame head-to-feet ("the camera is CLOSE… only a small margin above and below"), and
**drop the leg to `duration: 4`** — the shorter leg reached the `last_frame` pose far more completely
than the 6s one, which wandered. `run-veo.js` honours a `VEODUR` env var for this.

### Normalize rep tempo after cutting — Veo's is wildly inconsistent
Raw rep units came out between **1.8s and 9.2s**. Anything under ~2.5s reads frantic and anything over
~5s reads sluggish. Stretch or compress the unit with `setpts` to land every rep in the **2.5–4s**
band before looping (batch-1's approved squat was 3.1s). Do it on the silent unit, before the mux.

### Kling holds are 720p — upscale before assembly
`kling-v3-video` standard returns 1280×720 while Veo returns 1920×1080. Upscale hold units with
`scale=1920:1080:flags=lanczos` so the library is uniform. (Batch 1's approved plank is 1284×716 and
is the odd one out — worth re-exporting whenever that file is next touched.)

### Operational notes
- **Veo `E005` on a create is transient.** knee-pushup was flagged once and went through unchanged on
  a plain retry. Don't rewrite the prompt on the first refusal.
- **Stagger Veo creates ~40s apart and poll concurrently.** 17 legs finished in ~25 min this way with
  zero 429s, versus ~60 min fully sequential.
- **Google's image API rate-limits at ~8 concurrent edits.** Two of a wave of 8 came back with a spend-rate
  error; a 30s wait and a re-run fixed both. `gen-stills.js`/`gen-ends.js` run in waves of 8.
- **Loudness needs no normalization** — every finished file landed at −23.4 to −24.9 dB mean, matching
  batch 1's approved −23.9/−24.2 exactly.
- **Gate the final mux (2026-09-02, bound corrected 2026-09-09):**
  `python3 .claude/skills/_shared/audio/audio_gate.py DEMO.mp4 --synthetic --profile in-app-demo`
  per exercise — AI voice, so only the loudness / true peak / centred image / no-silent-second / audio-length
  rows apply, and `--profile in-app-demo` moves the loudness row to **−24 ±1.5 LUFS**: the level Dan
  approved for in-app demos (batch 1 measured −23.9 / −24.2, batch 2 −23.4 to −24.9), not the −14 a
  platform feed wants. **Every demo must carry a PASS stamp.**
  ⚠ This line used to read *"report loudness rather than fail on it (pass `--no-stamp` if the row fails)"*.
  That was the only instructed gate bypass in the repo, and it was worse than it looked: an unstamped file
  fails `require_stamp.py` downstream too, so nothing anywhere could tell a good demo from a bad one.
  A row that does not fit becomes a **measured** row, never a skipped one (`_shared/audio/README.md`
  non-negotiable 6). **Never pass `--no-stamp` on a delivery** — it exists for the selftest.
- **Run `reference/qc.py <id> …` (or `--all`) before delivering.** It asserts, per exercise:
  1920×1080/24fps, AAC present, loop-join frame diff (<3.0 = seamless; all 20 came in at 0.32–1.2),
  range-of-motion diff (>2.0), that the VO ends inside the video, and **that the delivered narrated
  file carries a PASS audio stamp** (added 2026-09-09 — the three batch-1 demos checked that day
  carried none, because the old instruction was to pass `--no-stamp`).

### Batch 2 measured cost — ~$59 for 20 exercises (~$2.95 each)
60 start stills ($8.04) · 22 end stills ($2.95) · 20 Veo legs ($47.20) · 3 Kling holds ($1.05) ·
20 VO clips ($0.20). Veo is **80% of the bill**, so every avoided leg retry is worth several still
retries — QC the stills hard, they are 5% of the cost.

---

## Batch 3 findings (10 exercises, 2026-08-20) — read before the next batch

Batch 3 ran 10 in-place exercises (leg-press, db-bench-press, db-row, db-rdl, db-goblet-squat,
cable-tricep-pushdown, face-pull, incline-pushup, dead-bug, bird-dog). Scripts at
`Media/exercise-demos/_batch3/` (`spec.js`, `retry-loop.sh`, `run-deadbug-flip.js`, adapted
`gen-stills/gen-ends/run-veo/gen-vo/buildrep/assemble/qc`). All 10 passed qc.py first try after the
per-leg fixes below. ~$30 total (~$3/exercise despite heavy congestion — failed Veo runs are free).

### Veo congestion: code 8 / E004 is free, and 4s legs squeeze through
Google shed load for the entire session (gRPC code 8 "high load" + E004), 20+ failures. Failed
predictions are NOT billed. A dumb retry loop (`retry-loop.sh`, one round every ~2.5 min, re-checking
which legs exist on disk) eventually landed everything. **When congested, 4s submissions consistently
succeeded while 6s ones failed in the same window** — drop to `VEODUR=4` for any move whose one-way
motion is under ~2s (most arm moves: row, pushdown, curls, incline push-up).

### Veo SYMMETRIZES asymmetric limb choreography — plan for it
Dead bug (opposite arm + opposite leg) failed twice: Veo extended BOTH legs, then BOTH arms, wandering
through wrong poses before landing the end pose. Bird-dog added a spurious leg-only lift then a
chest-dip floor-sweep. What worked:
- **bird-dog**: 4s leg + explicit anti-choreography language — "the hand never sweeps along the floor,
  his chest never dips, his leg never lifts on its own first — the arm and the leg move together from
  the first instant". Clean direct extension 0→2.0.
- **dead bug**: **FLIP the leg** — start from the asymmetric END still (extended pose) and animate the
  RETURN to tabletop; the initial state pins which limbs are in motion. Even then only a ~1s window was
  clean (the return, cut 2.6→3.6 of a 4s leg); palindrome makes it extend-and-return. Expect to burn
  2-3 legs on any opposite-arm/opposite-leg move, or shoot these as real footage someday.

### Keep-and-reverse works prospectively
Both leg-press START candidates came back at the BOTTOM of the rep (the models bias toward the loaded,
"interesting" pose on machines). Instead of re-prompting, use the good bottom frame as the END still
and edit BACKWARD to the extended start ("EXTEND his legs... platform pushed far away") — same recipe
as batch 2's wrong-phase trick, applied by choice.

### Three new still-failure axes (add to the batch-2 table)
| failure | fix language |
|---|---|
| **profile request comes back FRONTAL** (standing dumbbell moves: rdl, goblet) | "TRUE SIDE PROFILE — the camera is directly at his LEFT side, his chest and the logo face the RIGHT edge of the frame, away from the camera. This is NOT a front view." |
| **hanging dumbbell RESTED on the bench** (db-row, both candidates) | "suspended in MID-AIR clearly BELOW the level of the bench top... absolutely NOT resting on the bench, NOT touching anything. Do NOT draw the dumbbell lying on the bench — that is wrong." |
| **end-still edit RE-RIGS the cable** (pushdown lockout moved the rope to a low pulley) | "the rope stays connected to the SAME HIGH PULLEY... the cable runs UPWARD from his hands... do NOT re-attach the cable to a low pulley — that is wrong." |

### Write prompts against Dan's r2 revision bar from the start
The r2 revision session's fix list (in `_r2/spec.js`) IS the quality spec: full ROM to a NAMED endpoint
(row touches the stomach, heels to glutes, chin over the bar with daylight), joint-safe positions (no
dead hangs, press bottoms stop just below 90°), zero cheating (elbows pinned, no hip swing, no shrug,
no torso rock), name-the-wrong-answer, and physical analogies ("closing a door behind you with your
butt", "tipping out two jugs of water"). Batch 3 wrote every prompt this way and needed no form
revisions at the still stage beyond the axes above.

### Misc
- The clone still reads ~30% slow — a 5-cue script lands 23-26s spoken; trim to 4 cues for tight moves.
- buildrep's `sig()` hardcodes a 6.0s scan window — it crashes on 4s legs; pass the manual `t0 t1` args.
- SendUserFile has a 30 MiB phone limit — a ~26s narrated MP4 can exceed it; re-encode a crf-22 review
  copy for delivery and keep the master on disk.

---

## Batch 2 revision round (10 exercises, 2026-08-20) — Dan's form notes and what fixed them

Dan revised 10 of the 20. Scripts preserved at `Media/exercise-demos/_r2/` (spec.js, run-veo.js with
transient auto-retry, buildrep.py with manual-segment override, calf-kling.js). All his form standards
below are SETTLED — bake them into future prompts so they never recur:

- **Lying leg raise: legs to 45°, never vertical.**
- **Pull-up: chin clearly OVER the bar at the top, and a slight elbow bend at the bottom — never a
  dead hang at full extension** (shoulder safety, and he wants the VO to say so).
- **Seated cable row: pull until the handle TOUCHES the stomach** — full back contraction, not near it.
- **Leg curl: full range, heels close to the glutes, well past 90°.** A 2-inch partial is a reject.
- **Shoulder press: SEATED, and the bottom stops just below 90°** — deep elbows are a reject.
- **Curls: elbows tucked against the ribs and torso dead vertical** — any hip swing is a reject, and
  the demo must not contradict its own VO.
- **"Side Lateral" (renamed from Lateral Raise): elbows bent near 90°, elbows LEAD and finish slightly
  ABOVE shoulder height, hands below elbows — the jugs-of-water pour. VO carries that cue.**
- **Calf raise: on the edge of a step/box holding something for balance, heels below the step at the
  bottom, knees locked straight throughout.**
- **When Dan says "look it up on YouTube": actually do it** (Browser pane, pause loop, seek) and match
  the reference — it settles the target pose before any spend.

### Technique findings this round
1. **A wrong REP CUT can masquerade as a wrong generation.** The lat-pulldown "double-take" was the cut
   running past the bottom into a partial second rise; the fix was a recut, $0. Before regenerating a
   flagged rep, re-inspect the leg — the clean movement may already be in it.
2. **Veo CANNOT do the superman lift** — three attempts all became press-ups/cobras (hands planted). The
   fix that worked: generate the LOWERING direction (image = the correct hold still, last_frame = flat),
   which Veo can't reinterpret, then reverse the segment for the lift. **When Veo repeatedly misreads a
   lift, generate the descent and play it backwards** — valid for any slow symmetric motion.
3. **Veo CANNOT do a calf raise on a box** — two attempts wandered/stepped off/marched, even with
   stay-planted language and last_frame set. **Kling v3 (10s standard, ~$0.70) nailed it first try**:
   slow full-range reps, feet glued. For small-footprint in-place motion where Veo restages, Kling with
   a precise "never steps, never lifts a knee, only the ankles move" prompt is the better engine.
   Kling appearance drifts over 10s, so direct-loop cuts pop (~6.1 frame diff) — palindrome a single
   rise instead.
4. **Overshoot in the leg is recoverable in the cut**: the 45° leg-raise leg went to vertical, but
   crossing 45° happened at t=1.0 — cutting there gave exactly Dan's spec. Generate generous, cut precise.
5. **Editing a still to add a partner object (machine post to grip) works cleanly** as a second pass on
   an approved still — don't cram every prop requirement into one generation.
6. **Toes-on/heels-off a box defeated 3 straight still generations** (model kept reversing it). What
   fixed it: an explicit COMMON-MISTAKE negative example in the prompt ("do NOT draw toes hanging off
   and heels on the box — that is backwards"). Name the wrong answer when a spatial relation keeps flipping.
7. **Google Veo "high load" (code 8) days happen** — this round hit ~10 transient failures. The runner
   retries with 90s+ backoff automatically; a watchdog monitor relaunches an exhausted runner. Budget
   real wall-clock time on such days; the money cost is nil (failed creates don't bill).

Cost of the revision round: ~$13 (11 stills ~$1.50 · 10 Veo legs incl. 2 discards ~$10.40 · 1 Kling 10s
~$0.70 · 6 VO clips ~$0.06). Running total for batch 2 + revisions: ~$72.

---

## THE DOUBLE-PUMP RULE (Dan's #1 complaint, 2026-08-20) — MANDATORY on every rep build

Dan rejected 6 of 10 revised demos for one defect: the rep goes "up, then down, then up again" —
reading as a glitching AI loop, not a real person. **Root cause: rep cuts that include ANY
non-monotonic wobble get that wobble MIRRORED by the palindrome, so it plays twice back-to-back at
every loop boundary.** Veo legs almost always contain settling jitter before the real movement (the
pull-up leg had a full partial rise before the true pull; the press leg had two bounces at the bottom).

**The fix, now tooled in `reference/mono.py` — use it on EVERY rep:**
1. `analyze <id> <leg> [x w y h]` — dense 12fps frame-diff signal vs frame 0, with an optional region
   crop (**whole-frame diff saturates once the body leaves the start pose; scope to where the moving
   part travels** — the overhead zone for presses, the heel arc for curls).
2. Cut ONLY a **strictly monotonic** run: from the true zero-velocity turnaround (a local minimum,
   often NOT t=0) to the first frame of the peak. `cut` refuses >8% dips; `qcunit` then verifies the
   built unit is one smooth unimodal pulse (≤10% secondary bumps) — run it on every unit before
   assembling.
3. Boundary check on the FINAL video: frame diff across the loop seam should be ≤~20% of the mid-rep
   motion range (this round measured 5–18% on all six).
4. **Short monotonic runs are fine** — slow them with
   `setpts=N*PTS,minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:vsbmc=1` (motion-interpolated slow-mo,
   artifact-free on static-camera gym footage up to ~3.5x). Cut precise, then stretch into the
   2.5–4s tempo band. Never keep a wobble just to make the rep longer.
5. The bottom cut point also SETS the rep's visible depth — the seated press's "slightly below 90°"
   bottom was chosen this way from a deeper leg, free.

Also from this round: a real cycle inside one leg (Kling calf raise) still cannot be direct-loop cut
— appearance drift makes even matching poses differ (~6.1 frame-diff); palindrome the rise instead.

---

## THE DELIVERY GATE — `_shared/deliver/gate.py` **(REQUIRED on the delivered file, 2026-09-11)**

```bash
python3 .claude/skills/_shared/deliver/gate.py <delivered file> --format exercise-demo --plan plan.json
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

**The shared gate is the only gate (2026-09-16, Phase 3 of `Handoffs/handoff-20260911-video-quality-engine.md`).**
The per-video QC forks in the other skills are deleted; every row lives in `_shared/deliver`. This format declares
`watch:pass` not applicable in `formats.py` with its reason (a generated loop has no boundaries to strip; the ghost
scan and Dan's batch review are its picture checks).

## THE BACKGROUND-GHOST SCAN (Dan's instruction, 2026-08-20) — MANDATORY before delivery

Dan caught weight stacks on background cable machines pumping up and down in time with the seated
press — nobody on the machines. **Video models animate sympathetic background motion; QC must look at
the whole frame, not just the exercise.** Tooling: `reference/ghost.py <id>` builds a per-pixel motion
heatmap across the unit, finds the subject's motion box, and flags any stray motion outside it.
Run it on EVERY unit; eyeball each flag (his own head/feet micro-shifts flag too — that's fine;
machinery moving is not).

**Fixing a ghost costs $0 when the camera is locked off:** overlay a static patch cropped from frame 0
over the offending region for the whole unit (`overlay` of `crop`s from a frame-0 PNG) — seams are
invisible because it is the same pixels. Verify with a second heatmap (press: stack regions dropped
from sd~30 to sd~1). Exception: equipment the subject is actually USING should keep moving (the
row/pulldown stacks he pulls).

Other fine-detail rules settled this round:
- **Pull-up bottom: a FEW degrees of elbow bend** — visibly more straight than "soft", never locked.
  Found for free by cutting the rep from the leg's DESCENT (reversed), whose bottom frames pass
  through exactly that pose.
- **Leg curl finishes slightly PAST 90°** — shin beyond vertical, and Veo often creeps deeper after
  the first "top": extend the cut to the true depth peak rather than the first plateau.
- **Side-lateral top: elbows clearly above the shoulder line AND dumbbells tipped nose-down 45-60°**
  (the pour). Wrist-tilt asks work as a still edit ("front head of each dumbbell points steeply
  DOWNWARD… pinky rotates up").
- The VO must match the video's numbers — the leg-raise video was capped at 45° while the VO still
  said "vertical". When a movement spec changes, re-read the VO script for stale numbers.

---

## Batch 3 revision round (2026-08-20) — new settled rules

Dan's revisions on batch 3 (8 of 10; face-pull and incline-pushup approved as generated). New standards:
- **Machines must look like REAL equipment** — the leg press v1 had a nonsense frame (inert bar above
  the shoulders, no plates, no stack). Name the commercial archetype in the prompt ("plate-loaded
  45-degree leg press exactly like a Hammer Strength", "45-pound plates on each side sleeve") and name
  the wrong answers ("NO cable, NO pulley, NO weight stack, NO bar above his shoulders").
- **Dumbbell bench grip: handles run ACROSS the body like a barbell**, palms toward the feet — never
  fore-aft. A 90° rotate is a clean still edit ("the hexagonal end face of the near dumbbell points at
  the camera").
- **Row: dumbbell to the lower ribs, elbow ABOVE the back line, hard shoulder-blade squeeze — and the
  VO carries the "pulling the starter cord on a lawnmower" cue with a back-contraction focus.**
- **Alternating-limb moves (dead bug, bird dog) must SHOW BOTH SIDES**: generate a mirrored side-B end
  still (edit of the same start still — swap which limbs extend), a second Veo leg, and build the loop
  unit as [side-A rep]+[side-B rep]. Two reps per unit, ~3s each.
- **Cross-leg seams need xfade**: when a unit joins segments from two different Veo legs, the shared
  pose renders slightly differently per leg (dead-bug tabletop measured 8.6 frame-diff). Build the
  looped video with 0.3s xfades at every boundary (xfade chain, not -stream_loop) — reads as settling.
  (bird-dog joined at 1.27 without help because BOTH legs used the same b3-start still as their
  all-fours anchor — anchor multi-leg builds on one shared still when possible.)
- **The ANTIPUMP motion-prompt block works** — append to every motion prompt: "from the very first
  frame to the very last frame the movement progresses in ONE direction only, at a steady controlled
  speed. He NEVER pauses partway, NEVER reverses slightly and continues, NEVER does a partial
  repetition first, NEVER bounces, and NEVER makes any small preparatory or adjustment movements."
  With it, 8/8 revision legs passed mono.py's strictly-monotonic gate on the first attempt.
- **The mono.py + qcunit + ghost.py pipeline is now MANDATORY on every rep** (see THE DOUBLE-PUMP RULE
  and BACKGROUND-GHOST SCAN sections above). Never accept a cut from a 0.4-0.5s frame sheet again —
  round 1's three double-pumps all hid between sparse samples.

---

## Batch 3 second revision (2026-08-20) — the region-scoping rule is absolute

- **A whole-frame monotonic gate is NOT sufficient** — the RDL passed it (2.3% dip) yet had a "severe
  double pump": once the torso is down, whole-frame diff saturates and 3 seconds of bottom-bobbing
  reads as a flat plateau. **Always re-run mono.py analyze with a region crop scoped to the moving
  part** (torso arc for hinges, hands for pushdowns, feet strip for anything foot-planted) before
  trusting a cut. The region signal exposed: RDL's true hinge = first 0.96s only; the pushdown leg's
  SECOND rep locked out deeper than the first but had no valid top (cut the still instead); the goblet
  foot shuffle lives at 0.33-0.92s INSIDE the descent (uncuttable — engine swap to Kling).
- **Veo bobs at the bottom of hinges** — after reaching depth it fills remaining duration with
  micro rises/dips. Cut to the FIRST arrival at depth, never through the hold.
- **Two Veo fails on the same foot-planted move = switch to Kling** (goblet joined calf-raise).
- Dan's settled standards this round: bench bottom = elbows slightly PAST 90°, dumbbells slightly
  below chest line (stretch); pushdown bottom = arms PERFECTLY straight, elbows locked, triceps
  flexed; alternating-limb exercises must never ship single-side or with visible seams (dead-bug/
  bird-dog were finalized only because he's dropping them).
- **Replicate HTTP 402 = account credit drained** (see provider-credit-outages memory) — kill retry
  loops immediately (they can't succeed) and hand back to Dan; topping up is outside standing auth.

### Gemini-API Veo fallback (2026-08-21, Replicate credit drained)
`_batch3/run-gveo.js` — `models/veo-3.1-fast-generate-preview:predictLongRunning` with GEMINI_API_KEY
(bakeoff/.env). Constraints found: **no `lastFrame`** (400 "use case not supported" — plain i2v only),
**1080p requires 8s** (4s+1080p rejected), **audio-directive words ("exhales", "room tone", "no music")
trip an audio safety filter** — strip them from prompts on this path. Because keyframe-locking is
unavailable, generate the leg as an ASCENT from the bottom/lockout still (flip trick) so depth is
guaranteed, then reverse for the descent; expect multiple reps + appearance drift in 8s — region-gate
and cut ONE clean ascent. ~$0.15/s (8s ≈ $1.20) — cheaper than Replicate Veo. Also: on 8s multi-rep
legs the LAST frames drift from the anchor still — prefer runs that include t=0 (the exact still).

### THE VELOCITY-BOUNDARY RULE (2026-08-21) — the actual root cause of double pumps
The monotonic-distance gate misses the killer case: **a settle wobble or hover at the segment
boundary**. Distance-vs-frame0 can pass while frame-to-frame VELOCITY shows motion decaying to zero,
wobbling, then the real rep starting — and the palindrome MIRRORS that boundary wobble into a visible
double-touch at every loop turnaround. Mandatory final check on every rep segment:
1. Compute frame-to-frame velocity (24fps consecutive diffs, region-cropped).
2. The segment must be one clean velocity BELL: accelerate from ~0 at one boundary, decelerate to the
   true minimum at the other. TRIM any leading/trailing frames where velocity decays/oscillates
   before the bell (bench: frames 0-0.17 were a settle; cutting [0.17,1.33] fixed the pump).
3. If the distance peak arrives while velocity is still high (Veo overshoots then backslides — the
   pushdown's lockout at t=1.0 with v=4.5 then a 6% backslide): cut AT the peak and append a
   ~0.17s tpad clone HOLD of the extremum frame before the reversed half. Reads as a deliberate
   squeeze/pause at the contraction and kills both the bounce and the backslide.
4. Verify the finished unit: min velocity across the loop junction should be a SINGLE dip (bench:
   0.46→0.03→0.30 = one touch-and-go).

### Background freeze > spot patches (goblet/bench, 2026-08-21)
When ghost.py flags stray machine motion, don't patch cells — **freeze the entire background**:
overlay the live video cropped to the subject's corridor onto a full-res frame-0 still
(`crop=W:1080:X:0` + `overlay=X:0`). Camera is locked so the seam is invisible; one command kills
every ghost at once. Size the corridor from the motion heatmap and REMEMBER the hips swing BACKWARD
in squats/hinges — cells just outside the torso may be his glutes, not a machine. Verify with a
second heatmap (STRAY=NONE) and eyeball 3 frames for seam clipping.

---

## Background lock, round 2 (2026-08-20 late) — what the ghost scan MISSES and the tools that close it

Dan caught pumping stacks in the press and side-lateral AFTER `ghost.py` said clean. **Why the scan
missed them: ghost.py excludes the subject's whole bounding box, and machinery INSIDE that box (behind
his arm sweep) is never checked — and a stack pumping only while his arm passes near it registers as
"arm motion."** Fixes, all in `_r2/`:

1. **`bglock.py validate <id> x y w h`** — before freezing any rectangle, measure per-frame how much
   of the box ever differs >50 gray levels from frame 0. <8% = he never enters, plain-freeze safe
   (`bglock.py apply`). His arm sweep zones fail this test — rectangles are NOT usable there.
2. **`keyfreeze.py <id> "x,y,w,h;…"`** — the fix for stacks BEHIND the arm's path: per-pixel keyed
   composite inside the box — plate (frame-0) pixels unless the current frame differs strongly
   (threshold 45, dilate 9, blur 3), so his arm stays live while the machinery behind it is pinned to
   the plate. Verify with arm-free frames: max diff vs plate ≤3 gray levels = locked.
3. **Verification standard**: check background stillness on ARM-FREE frames (diff vs plate ≈0), not
   via stdev, which cannot distinguish "arm passes in front of tower" from "tower stack moves."

Rep-cut findings this round:
- **A 4s "one rep" ask still returned 2 partial pulls, and a 6s "EXACTLY ONE repetition" ask returned
  3 pulls.** Veo simply does not obey rep count (batch-1 finding, reconfirmed twice) — but MORE
  attempts per leg means more candidate pulls, and the winning cut ([2.27→2.98] of the 6s leg) had
  BOTH the almost-straight bottom and the chin-over top in one monotonic run. Generate 6s, expect to
  shop among the reps for the one that hits every form beat.
- **When neither rep in a leg satisfies all form requirements, re-roll the leg before compositing
  anything** — a fresh roll that contains the right rep beats surgery across takes.
- Pull-up bottom spec (FINAL, Dan-settled): arms within a FEW degrees of locked — visibly nearly
  straight, never fully locked, never obviously bent.

---

## FULL-FRAME BACKGROUND LOCK — the standard (supersedes box-hunting), 2026-08-20

Hunting individual moving stacks failed TWICE (Dan caught leftovers both times). **Never enumerate
which background objects move — lock the entire frame and let only the subject animate.**

`_r2/lockbg.py <id> [thresh=32]` — per frame: diff vs the frame-0 plate → threshold → **dilate (MaxFilter 9)
BEFORE connected-component labeling** → keep the largest component plus any ≥12% of it → feather →
composite live subject over the plate. Every other pixel in the frame is literally plate pixels, so no
background element can move, whether or not anyone noticed it. Measured: 1,400–2,400 px per frame of
genuine background motion was being discarded that the earlier box approach missed entirely.

**The pre-label dilation is load-bearing.** Without it, held equipment (dumbbells, a bar) forms its own
component when the limb between it and the torso thins out, gets classified as background, and is
half-erased — this happened on the first press pass. Dilating first merges anything he is holding into
his blob while detached machinery stays separate.

Only valid because the camera is locked off (always true for these demos). Exception: if the subject
is genuinely operating a machine whose parts SHOULD move (cable row, pulldown), that machinery is
adjacent to him and merges into his component — verify it still animates after locking.

**Verification that actually works:** sample the finished video at several points across the rep and
compare full frames — every fixture must be pixel-identical between them. A stdev heatmap CANNOT tell
"his arm passed in front of a tower" from "the tower moved", and a fixed subject bounding box gives
false alarms whenever his limbs travel wide (the side lateral). Look at frames.

### Measuring rep phase: use a REAL body landmark, not frame-diff, when diff lies

Frame-diff-vs-frame-0 is fine for most reps but becomes useless when frame 0 sits mid-range (as it
does on a reverse-generated descent) or when the subject drifts horizontally — it then reports
oscillation that isn't vertical movement, and cost several wasted cut attempts on the pull-up.
**Fall back to tracking an actual landmark.** What worked: skin-tone detection in the central column
band, taking the topmost skin row per frame as head height —
`skin = (R>110) & (R-B>22) & (R-G>8)`, sampled at 24fps on 320-wide frames. That produced an
unambiguous height curve, from which the strictly monotonic descent (2.54→3.46s) was obvious. Other
proxies that FAILED here: topmost dark pixel (catches the dark rack/ceiling), bright-logo centroid
(catches bright windows).

### Reverse-generated legs drift — constrain position explicitly

The first pull-up descent leg had him sliding sideways along the bar and setting his feet on the
floor. Adding to the prompt fixed it: *"his hands stay CLAMPED on the exact same spot on the bar and
never slide sideways along it; his whole body travels straight DOWN on a vertical line and never
drifts left or right across the frame; his FEET NEVER TOUCH THE FLOOR."* For any hanging or standing
movement, state the anti-drift and floor-contact constraints — Veo will otherwise re-stage the subject.

---

## Batch 4 findings (10 exercises, 2026-09-01) — step-based + kettlebell; read before the next batch

Batch 4 ran kb-swing, kb-deadlift, kb-goblet-squat, kb-row, kb-press, step-up, db-step-up, db-lunge,
ab-wheel-rollout, deficit-pushup. **9 delivered as `-FINAL-CANDIDATE` for Dan's review; db-lunge BLOCKED**
(see below). Scripts at `Media/exercise-demos/_batch4/` (`spec.js` with `kind: inplace|step|kling` and
`flip`/`from` flags, `gen-stills/gen-ends/run-veo/gen-vo/assemble/qc`, plus new tools `cutunit.py`,
`vel.py`, `joinstep.py`/`joinN.py`, `lockfile.py`, `stabilize.py`, `silx.py`, `mkplate2.py`, `sheet.py`).
Session AI spend ≈ **$19** (est.; see pricing note).

### Historical API engine (fallback only after subscription failure, 2026-11-08)
The Replicate schema for `veo-3.1-fast` accepts `image` + `last_frame` + `resolution:'1080p'` at 4/6/8 s
(the Gemini-API fast path does NOT take a last frame). Keyframe locking survived on every leg; Dan already
approved Fast-generated legs in batch 3. Priced at Google's list rate ($0.15/s ⇒ 4 s = $0.60, 6 s = $0.90)
versus $0.40/s for full `google/veo-3.1` — **unverified from Replicate's page (it only prints hardware
rates); confirm on the billing page once.** Kling v3 (`kwaivgi/kling-v3-video`) also takes `end_image`,
so the goblet squat was keyframe-locked on Kling (5 s standard, 720p → lanczos upscale in the cut).

### Historical prepaid-image outage (not a reason to skip the subscription attempt now)
`gemini-image.js` started returning `HTTP 429 "Your prepayment credits are depleted"` after ~30 edits
(4th provider-credit outage on record; the production image leg shares the key — tell Dan). Fallback that
worked for every remaining edit: `.claude/skills/photo-edit/scripts/replicate-edit.js --model
google/nano-banana-pro --resolution 2K` (~$0.15, `gen-ends.js` takes `ENGINE=replicate WAVE=2`). Same
model, same prompts, no quality difference seen.

### Still-stage traps this batch
- **Headroom for top positions (overhead press, standing on a box): generate the TOP pose fresh and edit
  BACKWARD to the start** (`flip: true`). Two rounds of "leave generous space above his head" got ~10 %
  headroom; the fresh-top generation frames itself correctly every time.
- **The edit model RE-CENTRES the subject.** Three lunge-bottom edits in a row moved the rear foot back
  ~150 px so the lunge stayed centred on the standing body; "his right foot stays in EXACTLY the same
  spot", landmark anchoring, and standing-him-up-from-the-bottom all failed. What worked: a plain
  image-to-video descent (no last_frame) and extracting its bottom frame as the END keyframe.
- **The edit model turns him toward the camera when a foot leaves the floor** (step-up ready pose came
  back 3/4-front twice). Fix that landed: describe what is visible edge-on — "we see ONLY his left ear,
  left shoulder… the logo is seen edge-on and is NOT readable; drawing him facing the camera is WRONG."
- **A "zoom out" edit works** as a reframe fallback ("camera pulled much further back, he and the box
  occupy the lower half") — kept on file, not needed in the end.
- Floor-proximity depth still takes two chained edits (ab-wheel extension, push-up-on-handles bottom).
  The ab-wheel EXTENDED pose would not extend by editing at all — fresh generation of the extended pose
  (Replicate nano-banana-pro, 2 candidates) then two roll-BACK edits to the kneeling start.

### Motion findings
- **Veo does a hard CUT when it cannot reach the last_frame in time** (step-up ascent at 4 s and 6 s: a
  frame jump of 27 units velocity, then him already on top). Detect with `vel.py` — a single-frame spike
  >5× its neighbours — and cut before it. A third 4 s attempt that spelled out the trailing-foot placement
  reached the top without cutting (with a theatrical knee-drive Dan may or may not want).
- **Veo cannot do the ab-wheel rollout forward** (arms lifted into the air instead of the wheel rolling;
  cut at 0.3 s). The pull-BACK direction (extended → kneeling, "the wheel ROLLS BACKWARD ALONG THE MAT")
  was one clean velocity bell first try — reversed for the rollout, `--revfirst --holdb 0.17`.
- **Veo refuses the lunge step-back under keyframe lock** (4 attempts: straightens into a split stance
  and holds, or lunges down again). Plain i2v DID step back — but see drift.
- **Large-translation moves drift the camera.** Measured by phase-correlating corner patches against
  frame 0: kettlebell/press legs 0 px; step-ups −10…−21 px by 3–3.6 s; **forward-lunge legs 8–25 px zoom
  + pan by 3 s on BOTH i2v and keyframe legs**, with background detail re-rendered (mean |Δ| 14–37 levels
  even after a fitted zoom/pan correction — `stabilize.py` halves it, cannot remove it). Consequence: the
  frame-0 lock cannot isolate him, the two legs' backgrounds double-expose through the cross-fade, and he
  lands ~100 px from the start still at the loop seam. **db-lunge is blocked on this**; next options are
  full `google/veo-3.1` (less drift?), Kling with `end_image` for the return, or real footage.
- **`mono.py analyze` caches frames per EXERCISE, not per leg** — a second leg of the same exercise
  silently returns the first leg's numbers. `rm -rf _r2/dense/<id>-c` between legs (`vel.py` uses a temp
  dir and is safe).
- Region-scoped velocity found: a drift-not-pull before the row (cut 1.08→2.0 + squeeze hold), a settle
  wobble before the deadlift (cut from 0.17), the press's true start at the velocity minimum (0.46), and
  Kling's 1.2 s settle before the goblet descent.

### Step-move units (two legs + xfade) — what held and what did not
- Own-plate lock per leg (`lockfile.py in plate out`) + `joinstep.py`/`joinN.py` xfades = the batch-1
  recipe, fine when the legs render the same scene (db-step-up, step-up: seam 1.3, ghost NONE).
- **Compositing leg 2's subject ONTO leg 1's plate (`--onto`) needs a CLEAN plate for leg 2** — its frame 0
  contains him, so "unchanged" pixels fall through to the shared plate and his other pose bleeds in as a
  ghost. `mkplate2.py` fills the silhouette from the shared plate; it works only when the leg is
  drift-free (same-render diff isolates the body). It did not work on the lunge.
- Whole-frame-diff "largest blob" masks fail when a different render (or drift) makes an edge network
  bigger than him — check `discarded max` and look at a mid-frame vs the plate before trusting a lock.
- `qcunit`'s unimodal test is for palindromes; a two-leg unit with a foot-in-the-air phase legitimately
  fails it (step-up 49 % bump). Gate step units on the ghost scan, the seam diff (<3) and the sheet.

### Misc
- VO from `minimax/speech-02-hd` comes back at 32 kHz AAC after mux (requested 44.1 k) — harmless, noted.
- Skill-wide: the walking lunge cannot loop on a locked camera (the subject travels) — left out of the
  library sweep deliberately; 54 library exercises still have no demo after this batch.

---

## Batch 5 findings (4 home ab moves for the VSL, 2026-09-28)

V-sit twist, toe touches, V-up, reverse crunch. Scripts at `Media/exercise-demos/_batch5/` (`spec.js`, `mux.py`,
`finish.sh`, `run-kling-i2v.js`, plus the batch-4 tools re-prefixed `b5-`). ~$7.60 total (22 stills, 24 s of
`veo-3.1-fast`, 2 Kling 5 s legs, 4 VO clips).

- **Twists: shoot them from the FRONT, keyframe-locked.** From a 3/4 or side view the image model will not draw the
  twist to the far hip (4 attempts: hands stay at the chest or the near hip), Veo i2v with no end frame invents an
  "airplane" (hands unclasp, arms spread) or a boat pose, and Kling i2v turns his BACK to the camera on the far side.
  What worked: a TRUE FRONT still (knees and feet toward the camera, hands beside one hip), an EDIT to the mirror side
  (the model manages it when both hips are visible), then `veo-3.1-fast` with `image` + `last_frame`. Palindrome is
  legitimate for a twist.
- **Kling garbles the tank-top logo** when the chest faces the camera mid-move ("RYV" letters). Veo 1080p kept it
  readable. Check the logo on every frame where the chest is square to the camera.
- **Distance-vs-frame-0 saturates on floor crunches**: toe touches read "done" at 1.0 s while the curl ran to 1.5 s;
  the velocity minimum found the true top. qcunit's integer signal then flagged a 1-unit wobble; a skin-tone head
  landmark proved the rise strictly monotonic. Trust velocity + a landmark over the saturated distance signal.
- **Veo overshoots the V-up top to a tighter V** (legs near vertical, hands at the toes). It reads better than the
  60-degree end still and matches the VO; cut at the velocity minimum, not at the end still.
- **Room-tone level trap (measured 2026-11-09, Real Exercise Demos pilot):** `_batch5/mux.py`'s default `amplitude=0.004` measures about -62 dB mean on this ffmpeg, not the -46 dBFS described below, and the audio gate's silent-second row failed on every real demo built with it. `amplitude=0.026` measured -45.9 dB. Real B-roll demos: `Media/exercise-demos/real/` and the `exercise-demo-real` gate format.
- **Audio: the narrated file now passes `audio_gate.py`.** The old mux left 1 s of digital silence and an audio stream
  ~3 s shorter than the picture, which is why no earlier demo carries a stamp. `_batch5/mux.py` lays a low-passed
  brown-noise room tone (~-46 dBFS, 24 dB under the voice) for the full picture length: passes the audio gate's
  silence/length rows AND the delivery gate's -50 dBFS silent-second line.
- **`qc.py --suffix=-AIDAN-narrated-FINAL-CANDIDATE.mp4`** gates the batch-4+ file names (use `=`; a value starting
  with `-` breaks argparse otherwise).
- **Approved and reusable (Dan, 2026-09-28):** all four approved. russian-twist (the V-sit twist, also the WV-01 VSL clip)
  and reverse-crunch are installed in the app. Toe touches and V-up have no library entry and are SAVED FOR REUSE:
  when Dan asks for either again, start from `Media/exercise-demos/<id>/` (`<id>-AIDAN-narrated-FINAL.mp4`, the silent
  cut, the approved `b5-start/end.jpg` stills and `b5-leg.mp4`), and generate only what the new request changes.
  Index: `Media/exercise-demos/_batch5/LIBRARY.md`.
- **Delivery gate `audio:stamp` now accepts the demo's synthetic stamp** (fixed 2026-09-28, gate 2.3.2). It used to
  fail every demo because `checks/audio.py` called `require_stamp` without `synthetic_ok`. The `exercise-demo` format
  now sets `"audio:stamp": dict(synthetic_ok=True)` (no other format does), so a demo stamped with `audio_gate.py
  --synthetic --profile in-app-demo` passes. All four batch-5 app encodes in `_batch5/app-staging/` now print
  DELIVERY GATE PASS. A demo that still fails this row has no stamp, or a stamp for a different render.

## Three more (2026-11-07): frame-stage traps
- **`lockstill.py` copies START's contact shadow into the spot a body part leaves.** Crunch: the head's dark shadow on the mat came back as a stain in END. Pass a `--box` over the vacated patch (and declare it in `may_change` with a reason), so the cleaned END pixels stay.
- **A `--box` that cuts through a moved prop leaves it see-through** (fly dumbbell end showed floor). Size boxes around the prop's END position with margin.
- **Plan the END prop position against the path Veo will take.** Fly END put the near dumbbell head-side of the shoulder; every take swept it across the face. Put it directly below the shoulder in the picture: that cut the face pass from 7 to 3 frames and fixed the late far arm (fly R2).
- **Overhead triceps extension: shoot three-quarter side (camera ~60 deg off), not front.** Front view flared the elbows in 3 of 3 takes; three-quarter kept the upper arms vertical. Veo still does an extra rep first: cut the SECOND lowering.
- **Same frames + near-identical prompt gives a near-identical take**; change the prompt or frame between takes.

## Fly and seated triceps R4 (2026-11-09)
- **Fly: camera high at the FOOT end, looking down the bench**, neutral grip (dumbbells end-on at the top). The elbow bend lies in the picture plane and reads clearly; passed frame and motion review. From the side, the near arm's bend points at the camera and always reads straight. Nano Banana Pro put this camera at the head end twice (face upside down); Codex followed it.
- **Veo Frames 8 s overshoots END** (arms straighten and drop toward the floor, then come back). **4 s Frames takes** did one clean opening that slowed naturally to END depth at about 1.5 s: palindrome that window with no added hold. Check the bottom with MediaPipe elbow/wrist y per frame, not the saturating frame-diff signal.
- **Seated overhead triceps: image models cannot draw the bottom with palms cupped under the top head** (14 END versions failed review: stretched handle, fist on the handle = impossible wrist and a regrip, or the forearm drawn pointing down). START-only Veo flipped the dumbbell sideways in 3 of 3. Moving the reviewed standing upper body onto a seated frame (`EXDEMO-3MORE/tools/tricomp.py`) fixed the seating but carried the standing END's mismatched dumbbell. Needs real footage or a different plan.
- `mono.py analyze` breaks on the Expansion drive's `._` files: pass `--dir` an internal folder that links the exercise folders.

## Fly R5: realistic elbow angles (Dan, 2026-11-14)
- Dan: the R4 top "looks like an eye" (arms bent into a hoop) and the bottom was not acute enough. Real fly videos (Mind Pump's foot-end camera, Scott Herman) show a **top near 160-165 deg** (soft bend, dumbbells together over the chest), **middle ~125**, and a **bottom near 90** that briefly looks like the bottom of a press (upper arms out level with the chest, forearms near vertical). Study frames: `EXDEMO-3MORE/db-fly/r5/reference-study.md`. Measure 2D elbow angles with `tools/armlen.py` before the gate.
- **Make END by editing the reviewed START, not the old END**, and name the dumbbell shape in the prompt ("12 flat sides, NOT round"): an END edited from another picture swapped hex heads for round ones (reviewer FAIL).
- **Codex END edits can drop background objects next to the body** (the bench pad behind the head vanished in 1 of 3 candidates) and draw a black contact shadow under arms that are meant to be in the air. Generate 3 ENDs, pick one that keeps the pad, then `lockstill.py --grow 3` with tight dumbbell boxes only: START's floor replaces the contact shadow and no box edges show. Wide `--box` areas for shadows let END's darker floor through as a hard-edged rectangle (reviewer FAIL).
- Nano Banana Pro kept the foot-end camera this time but turned the dumbbells across the body (pronated) in 3 of 4 and cut them off the top edge in the 4th.
- **Take choice:** of four 4 s Frames takes, the one whose FIRST lowering ran START to a ~90 deg bottom (F5c, frames 0-41, native speed, no slow-down) won. A take's second lowering started from a different, pronated top (grip twist, reviewer FAIL); 6 s takes and one 4 s take straightened the arms and swung them toward the floor. Saying "palms face each other the whole time; the dumbbells never turn; each handle points along the bench" fixed the top grip. Track elbow angle and elbow/wrist y per frame with `EXDEMO-3MORE/tools/armtrack.py`.
- **Background lock on fast Veo motion:** Veo softens the whole picture for a few frames at peak arm speed, and `_r2/lockbg.py` then keeps far-away window/machine edges as "subject" (reviewer saw the window soften and the stack twitch 1-1.6 px). `EXDEMO-3MORE/tools/relock.py <demo> <maskout> 32 70 150 <bottom_frame>` keeps moving pixels only within a zone around the MediaPipe body and wrists, and builds a CLEAN plate (frame 0 where the START arms were is replaced by the bottom frame's floor). Without the clean plate the frame-0 arms stay frozen above his head (reviewer FAIL). Then ghost.py, qcunit, finish.sh, background.py with relock's own masks.
- **Narration must follow the motion:** the old fly VO said "keep the elbow bend fixed, it's a hug, not a press"; with Dan's press-like bottom it contradicted the picture (reviewer FAIL). New text: `_flowpilot/vo-fly-r5.json`, voiced with `gen-vo.js` (MiniMax, Dan's clone). At ship, update the fly's `mistake`/`setup` cue in `public/exercises.js` to match.

## EZ-bar curl R2/R3 lesson (Dan, 2026-11-10)

Dan rejected R2 for a frozen head, flickering biceps and unnatural movement. Freezing the face/head, pasting hands or slowing a short eccentric with optical flow did not produce a usable demo. For this curl, use native continuous human motion with the desired lowering duration already present. Measure the actual descent in native frames; extra holds before/after a fast drop do not count as a three-second negative. Check aligned biceps texture and face continuity on consecutive frames, plus the full empty background. Do not bring a patch-based retry of the rejected body animation back as a viable option. In R3, fresh Fast and Quality subscription attempts again rushed the negative; stop after the repeated failure rather than generating indefinitely. Existing real straight-bar curls and preacher curls are different exercises and must not be relabelled as a standing EZ-bar curl.

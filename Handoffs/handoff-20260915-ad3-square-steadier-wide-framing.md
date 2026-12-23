# Handoff — Ad 3 square R2: steadier wider camera shots

**2026-09-16 · EXECUTED AND APPROVED. Dan approved corrected R2.1; next: [YouTube/Google Ads setup](handoff-20260916-ad3-square-youtube-google-ads.md).**

Execution result: [R2.1 notes and unresolved findings](../Muhammad%20Ad%20Videos/stop%20paying%20human%20trainers%20-%20ad%203/notes-square-r2.md). Wider framing revised; tight tracking, approved audio and finished short preserved. Independent review complete. Shared gate findings and subjective-playback limits remain explicit. Do not execute this brief again; the specification below is historical.

## Goal and Dan's decision

Revise the **full-length square only** so the wider camera shots move less from side to side. Let Dan move naturally within the frame instead of continually putting him exactly in the middle. Keep the necessary tracking in tight shots. Preserve the finished short square; it needs no further editing.

Dan's exact feedback:

> Okay the short version is looking good but I'm not sure we need a short version that's square. I think the only purpose of making that shortcut down is to get to the short sides, which is vertical only. Check on that. If we do actually need a short version for square, then it's all set.

> For the longer version I found some of the camera movement to keep me centered distracting. In the tight shot it was necessary but in the wide shot I want you to try centering a little bit less aggressively so there's less camera movement. The shot is a little bit more static and there's less distraction from the camera moving back and forth in the wide shot. Go ahead and make a handoff document to make that next revision

The full R1 needs revision, even though its centring and camera-cut checks passed. The short R1 is creatively accepted with the qualification about whether it is needed. Neither statement authorizes publication or Ads changes.

### Is a short square required?

**No separate short square is required by the current Demand Gen specifications.** Retain this finished one as an optional shorter creative; prioritize the existing short vertical for Shorts ads. This is a recommendation based on the specifications, not a claim that the account requires another asset.

Google accepts square video assets and recommends 9:16 for Shorts. YouTube's organic Shorts classification also includes square videos up to three minutes, so “Shorts are vertical only” is not literally correct. Organic classification and paid-ad placement rules are separate; do not infer paid duration eligibility from the organic rule. Sources checked 2026-09-15:

- [Google Ads: Demand Gen video specifications](https://support.google.com/google-ads/answer/17141078?hl=en-in)
- [YouTube: three-minute Shorts, square or vertical](https://support.google.com/youtube/answer/15424877?hl=en)

The old handoff's blanket reference to square video filling Gmail is also outdated: Google's current table marks video-only ineligible for Gmail. Do not use that as a reason to create or upload another square. No campaign settings were changed during this research.

## Read before changing anything

All project-relative paths below resolve under `/Users/danielrose/Documents/Claude/Projects/Abs By AI/`.

1. This document completely, then current `AGENTS.md` and `AI_COORDINATION.md` (check ownership; edit only this job's entry).
2. `Muhammad Ad Videos/stop paying human trainers - ad 3/notes-square.md` and `recipe-square/verification/independent-review.md` in that folder. These describe the actual R1, including unresolved gate findings.
3. `Handoffs/handoff-20260914-ad3-square-codex.md` completely; read its §3.1 referenced documents in their stated order. It is the original build specification, now superseded **only** on this revision's scope and softer horizontal centring in wider shots. Its original full-plus-short build request is already fulfilled; do not repeat it.
4. `.claude/skills/_shared/audio/README.md`, `.claude/skills/_shared/deliver/README.md`, and `.claude/skills/_shared/qc_corpus/README.md` for current verification requirements.
5. R1 build files: `render3.py` (especially `r_talk`, `window_src`, `r_window`), `crop.json`, `beats.py`, `square-build.py`, `zmux.py`, `plan_build.py`, and the existing square gate/report scripts listed below. Inspect the actual code before choosing a fix.

Watch the R1 full review to identify the distracting movement. A contact sheet cannot establish that a camera move is pleasant. Dan supplied no timecodes; the measured candidates below are starting points, not timecodes attributed to him.

## Baseline files and preservation

| Item | Absolute location |
|---|---|
| R1 build — read-only for this revision | `/Volumes/Extreme/_edit_work/ad3-sq/` |
| Approved vertical source — always read-only | `/Volumes/Extreme/_edit_work/ad3-vert/` |
| New R2 scratch build | `/Volumes/Extreme/_edit_work/ad3-sq-r2/` — check for another owner/existing work before creating |
| R1 full master | `/Volumes/Extreme/_edit_work/ad3-sq/ad3_square_r1.mp4` |
| Finished short master — preserve | `/Volumes/Extreme/_edit_work/ad3-sq/cut/ad3_square_59s_r1.mp4` |
| Delivered folder | `/Users/danielrose/Documents/Claude/Projects/Abs By AI/Muhammad Ad Videos/stop paying human trainers - ad 3/` |
| R1 private recipe Git worktree | `/private/tmp/ad3-square-recipe-worktree`, branch `codex/ad3-square-20260914`, recipe commit `71445e3` |

Delivered filenames in the folder above:

- Full master: `stop paying human trainers | claude | 1x1 | ad 3.mp4`
- Short master: `stop paying human trainers | claude | 1x1 59s | ad 3.mp4`
- Full review: `stop paying human trainers | REVIEW 540p 1x1 | 1x1 | ad 3.mp4`
- Short review: `stop paying human trainers | REVIEW 540p 1x1 | 1x1 59s | ad 3.mp4`
- Audio comparisons use `AB audio editor-vs-square` in the filename.
- R1 notes, source scripts, and reports: `notes-square.md`, `recipe-square/`.

| Identity | Full R1 | Short R1 |
|---|---|---|
| Frames at 30000/1001 fps | 7,948 | 1,736 |
| Duration | 265.198267 s | 57.924533 s |
| SHA-256 | `d027852bdb11a94b47d3d808e08b5e00d27f8a5e96e4fa9566e04b9dee0a9998` | `f317d2541916e5a8bc7d84a2204d6bfc771999929907df7bf0505818213e22a2` |
| AAC stream MD5 | `db408fd0bc0ba2a44245df947cb7e1f3` | `65bd0f4c27a03298f59237b1d8921f67` |

Keep R1 masters and their evidence intact as comparison/regression examples. Write R2 to a new filename. Copy only required scripts/assets into the new scratch directory; reference immutable assets or selectively copy them. Do not copy the huge watch/encoding caches or run a pipeline inside R1/vertical directories. Avoid writable hardlinks to source scripts.

## What changes, and how to establish it

### Scope

Change horizontal framing behaviour in **visibly wider camera shots**. The existing `FAR`/`NEAR` hold labels are useful, but inspect what is actually visible: full-screen talk, stacked text windows, and the narrow camera beside the phone are different compositions. A FAR-tagged source can still be tight inside the narrow phone window. Do not blindly change every FAR frame, and do not overlook wider stacked windows.

Dan's “wide shot” means the wider of the existing approved framings. It does **not** request zooming out or adding empty headroom. Preserve y positions, hair anchors, zoom levels and zoom timing. Preserve NEAR/tight-shot tracking. Preserve all edit times, grade/decode behaviour, text, captions, cards, labels, photos, app scroll maps, flashes, story assets and audio.

### Why R1 can move too much

In `r_talk`, R1 reads each vertical crop `[x0,y0,w,h]`, calculates `cx=x0+w/2`, widens it to a square (`w=h`), and centres that square on the same per-frame `cx`. The larger square therefore inherits the vertical's constant recentering. `window_src` also derives its horizontal position from that centre, although its source width is generally 1400 pixels. The phone-side camera has its own narrower crop. This is a code-based explanation to test with motion previews, not proof that one universal smoothing setting will fix every shot.

Read-only measurements on R1 found these candidates:

| Frames, end exclusive | Time | Visible beat | Existing horizontal movement |
|---|---|---|---|
| 224–439 | 0:07.47–0:14.65 | Stacked text window, FAR hold | Source centre spans 143 px and travels 344 px in total |
| 3323–3407 | 1:50.88–1:53.68 | Full-screen talk, FAR hold | Square crop x spans 74 px and travels 147 px |
| 6529–6779 | 3:37.85–3:46.19 | Stacked text window, FAR hold | Source centre spans 161 px and travels 310 px |

These are source-pixel measurements, not output-pixel bounds or perceptual scores. Measure actual output motion, distinguish horizontal tracking from zoom ramps, and inspect nearby cuts before drawing conclusions.

### Suggested experiment

1. Inventory continuous camera shots by beat, hold, and actual framing. Plot or tabulate R1 crop-centre movement/reversals. Do not smooth across cuts, zoom/hold boundaries or changes in layout.
2. Try a fixed, robust horizontal centre within each wider continuous shot. Let Dan move inside it. If a fixed crop loses important body/gesture content or becomes visibly unbalanced, allow a tolerance band and slow corrections only when needed. Choose values from the actual footage and viewing, not a desire to force every face onto x=540.
3. Keep the adjustment local to the selected camera shots. A global rewrite of `crop.json` can alter tight shots and phone windows accidentally; an explicit per-shot horizontal plan is easier to audit.
4. Settle geometry on representative stills first: start, end, largest lean/gesture, near/far transition. Then render **moving R1/R2 comparisons** for at least two distracting wider sections, plus a tight-shot control and an affected cut. Include the wider stacked-window case if it needs adjustment. Watch real-time motion at useful size; stills alone do not settle this revision.
5. Choose the calmest comfortable framing, document the chosen shots and why any tracking remains, then render the full R2. No short rebuild is needed.

`square-build.py` and `zcut_build3.py` are R1/both-version drivers; do not run them blindly. Make a full-only R2 driver with new output names. `zmux.py` preserves the audio and asserts identity; adapt only its paths/output name. Confirm any imported module or subprocess runs in the R2 directory.

## Verification and independent review

**Never more than two video builds/QC/watch chains across all sessions.** Check active processes before each heavy chain. Run the shared audio self-test before the batch. Never alter any gate bound to obtain a pass.

For the revised full master, run **every applicable full-master gate in original handoff §7**, against the exact final delivered bytes and current paths. R1's square copies already exist: `qc.py`, `watch.py`, `zwatch_sheets.py`, `zwatch_mark.py`, `zhairgate2.py`, `centering.py`, `caption_sync_check.py`, `landing_check.py`, `sqlabelplace.py`, `sqtextcheck.py`, `znostranger.py`; also `colour_square.py`, shared audio gate and shared delivery gate with `--format ad1x1` and a complete plan. Keep `app_label_templates.py`/`app_label_inventory.json` occurrences in the plan.

- Exactly 7,948 frames, 1080×1080, 30000/1001, H.264 High, yuv420p, BT.709 tags, faststart, 8–12 Mbps.
- Copy the approved full vertical's AAC with `-c:a copy`; assert MD5 `db408fd0bc0ba2a44245df947cb7e1f3`. No new audio processing or encoding in the master.
- Show that tight shots and all non-target pictures remain unchanged apart from any necessary encoding difference; use frame correspondence and the unchanged framing plan as evidence. Preserve all cut times.
- Recheck hair, face/torso room, caption clearance and camera-cut landings, particularly at the entry/exit of adjusted shots. Compare grade on corresponding crops, avoiding an invalid pixel comparison of differently framed images.
- Keep written motion comparisons and the revised crop trajectories. A centred still or a passing landing check cannot prove smooth camera motion.
- Run a **fresh independent agent review**, per original §8, on the revised full file, including moving R1/R2 comparisons. The reviewer must assess whether wider-shot tracking is calmer, whether natural body movement remains comfortably framed, and whether tight shots/cuts stayed intact. Fix confirmed defects and recheck affected work. Report any inability to perceive motion honestly; do not substitute contact-sheet review and call it watched.
- The finished short stays byte-for-byte unchanged. Verify its SHA-256 instead of needlessly rebuilding it.

### R1 findings that must not be misreported as green

R1 full: structural QC 20/20, separate hair/centring/landing/caption/label/text/wrong-person/colour checks passed; shared delivery gate v1.2.0 reported **28 PASS, 1 FAIL, 6 NOT MEASURED, 3 N/A**. The failed label-template row concerns baked app labels; the six missing measurements are four framing rows plus caption-clearance and caption-sync limitations. The separate tools and visual evidence do not turn those shared rows into passes.

Short R1: structural 18/20 and shared gate 27 PASS, 2 FAIL, 6 NOT MEASURED, 3 N/A. Its unchanged vertical audio has −0.90 dBTP against −1.0; inherited exception recorded beside the file. Preserve this evidence and the accepted source audio.

The previous independent review cleared both for Dan to see, but Dan then found distracting camera motion. This new feedback overrides that review on subjective movement quality. The corpus now records full R1 as rejected on `framing:camera_motion`; that automatic check is **not implemented** and must remain PENDING, not silently pass. Dan's short acceptance is recorded separately with its qualification. Do not claim that a threshold exists for the new motion preference. If any shared gate/check/setting is changed later, the full regression corpus is mandatory before committing it.

## Deliver, then stop

Deliver the new full master and 540p review under clear **R2** filenames in the same Ad 3 folder; preserve the R1 master and review for comparison. Include a short moving R1/R2 comparison, audio comparison, exact-file stamps/reports, `notes-square-r2.md`, and `recipe-square-r2/`. Use the original §9 delivery checks for the full version only. Record every unresolved failure plainly; no fabricated PASS stamps.

Report to Dan in plain language: the wider shots now follow him less, tight shots retain their necessary movement, and the short square remains a finished optional asset. Show the revised full review and movement comparison. **Stop for Dan's approval.** No uploads, Google Ads edits, dashboard rows/check-offs or production deployment. Preserve the private trial branch rule; never put footage, photos, secrets or private trial material into the public repository.

Update only this task's coordination entry after rereading it. Retire this handoff from the open index when executed. Keep durable feedback with the recipe/corpus.

## Exact next action and starter prompt

**Next action:** complete the reading list, inspect R1 motion in the candidate sections and their surrounding cuts, then make the isolated R2 framing experiment and moving comparisons. Do not start a full render first.

**Recommended model:** GPT-6 Astra, **High** effort. This is a bounded compositor revision with visual judgment and verification. [Official model documentation](https://developers.openai.com/api/docs/models/gpt-6-astra) confirms support for coding, visual input and high reasoning effort; the setting recommendation is our judgment for this task.

Paste into a fresh task:

> Read `/Users/danielrose/Documents/Claude/Projects/Abs By AI/Handoffs/handoff-20260915-ad3-square-steadier-wide-framing.md` completely and follow its reading list. Revise only the full Ad 3 square: make the wider camera shots steadier with less aggressive horizontal centring, preserving tight-shot tracking, timing, layout, colour and exact approved audio. Preserve R1 and the vertical as read-only; work in the separate R2 directory. Settle stills and moving before-and-after excerpts before rendering the full revision. Keep the finished short square unchanged. Run the required gates and a fresh independent motion review, never change a gate bound to pass, and never run more than two video builds at once. Deliver the revised full review and stop for Dan's approval. Explain the result in plain language.

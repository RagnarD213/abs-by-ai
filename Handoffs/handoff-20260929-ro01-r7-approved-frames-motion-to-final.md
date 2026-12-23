# RO-01 round 7: approved-frame motion and final film

Written 2026-09-29 after Dan approved all six round-6 start and end frames. Recommended model: **GPT-6 Sol, high effort**. Use [`$long-form-content-edit`](/Users/danielrose/Documents/Claude/Projects/Abs%20By%20AI/Media/codex-video-trial/skills/long-form-content-edit/SKILL.md) and read `.claude/skills/_shared/VIDEO-RULES.md` in full before editing. This document starts a new task only when Dan fires it. The overnight dispatcher remains paused.

## Goal and current decision state

Generate H06, H04 and B01 motion from the **exact approved round-6 frames**, show the material motion choices in narration context, let Dan choose the final opener, then finish and deliver the complete RO-01 film in this next task after its required review checkpoints. Dan's approval, "All of those start and end frame images look good," approves the six stills as endpoints. It does **not** select H06 or H04 as the final opener, approve generated motion, or approve a full film. Do not use the rejected round-5 endpoints or motion. Do not repeat the calibration sample.

Dan explicitly removed B02, the strength-loss generated clip. The former B02 slot uses clean graded presenter footage with the preserved R3 audio. Do not generate B02 again or place its old graphic in the finished film.

## Exact locks and source files

- Round-6 work root: `/Volumes/Extreme/_edit_work/ro01/revision6/`. The six approved 1920x1080 stills are in `frames/`; the paired overview is `review-sheet.jpg`.
- Machine-readable approval: `revision6/decisions.json`, SHA256 `99f9de2cdbdb8b7854d6c99b9a7558105169bfce5e48db03efff91297fa38304`.
- Exact frame paths and individual hashes: `revision6/frame-manifest.json`, SHA256 `4a5eb177fde5903d4e7aa341b2e7fedf83bcbb20e1988d9fec2e9ec6bdb2e95a`. Re-hash the six frames before each generation batch. Never replace an approved endpoint silently.
- The 23 exact approved R4 items remain locked in `/Volumes/Extreme/_edit_work/ro01/revision5-plan/decisions.json`, SHA256 `8c34b785ab2ae40eb6c489aa0d7baa6548bb4c15ebdf994d495d0494d6ed4f15`. They are G01, S01, G03, J01, G04, G06, D01, G10, G11, G14, D02, G17, B03, G20, G22, B04, B05, G26, B06, S02, G36, G44 and B07. Re-hash referenced assets before reuse and preserve the exact approved copy, crops, look and timing unless a later approved change requires a timing shift.
- R3 master: `/Volumes/Extreme/_edit_work/ro01/RO01_MASTER_R3.mp4`, 707.9072 seconds, SHA256 `17f666fc1a54f078768f6bef902ee22219f46b92681da627bbf0c68ab27a6f4f`. Dan approved its camera color and audio. Preserve both. R4 source and recipe are in `revision4/`, including `recipe/`, `scene-jobs.json`, `grade.json` and `assets/source-grade.cube`. `PICTURE_CLEAN.mp4` contains baked older graphics, so rebuild affected sections from the raw source and approved R3 treatment.
- The round-5 handoff records original approval context, prior motion costs and individual R4 decisions: `Handoffs/handoff-20260929-ro01-r5-opening-frames-and-motion.md`. Its H06, H04, B01 and B02 generation instructions have been superseded by Dan's round-6 feedback and this document.

## Motion to generate

**H06:** Use `H06-start.png` and `H06-end.png`. Both men stay shirtless and are versions of the same identifiable American-average man. Show a legible change from an average body with a slight belly to a good-looking, lean, defined result on the left, while the right version ends thinner and weaker. Keep identities, placement, gym background and the split composition coherent. Make the transformation noticeable during the short opening action.

**H04:** Use `H04-start.png` and `H04-end.png`. The same shirtless man confidently curls the black hex dumbbell with a red band, then becomes visibly thinner and struggles with that same weight lower by his thigh. Preserve his face, equipment, head, hands and gym continuity. The change must read clearly at normal playback speed.

**B01:** Use `B01-start.png` and `B01-end.png`. In the former appetite-loss slot, the man takes **one small bite of chicken breast**, then holds his stomach and visibly winces in pain. Keep the grey shirt, kitchen, plate with most of the food untouched, actor identity and bite-to-pain sequence. The meaning must read as an unpleasant side effect, not a satisfying reduction in appetite. Target the former R3 B01 slot at 177.4897 to 184.7897 seconds, showing the action within narration context at about 172.4897 to 189.7897 seconds. The old R5 B01 motion was rejected.

Keep all generated motion within the standing per-video AI-generation cap of **$5**. Previously published motion attempt estimates total about **$0.682**, including failed attempts; actual charges are unavailable. Seven round-6 built-in ImageGen still calls have no reported dollar charges. State the estimated cost before each new batch, track attempts and unknown costs honestly, and obtain Dan's go-ahead before exceeding the per-video cap or the standing per-session limit. Do not split a batch to avoid a limit. Use no test path that spends user credits or triggers a production redeploy.

## Review and assembly order

1. Verify all approval hashes and the current video rules. Generate and internally inspect H06, H04 and B01 motion. If a result fails the approved identity, endpoint or action, repair it within budget before showing Dan. Do not treat a materially altered generated endpoint as approved.
2. Present one concise contextual review of the two finished opening motions and B01 motion, including the surrounding narration. Ask Dan to choose H06 or H04 and identify any remaining motion correction. The 23 exact R4 items stay as a short read-only carried-forward note, with no new approval controls.
3. After Dan locks the opener and motion, assemble and show the finished first minute for its required checkpoint. Incorporate any requested corrections before proceeding.
4. Build the complete RO-01 candidate using the approved opener, B01, all 23 approved R4 items and clean presenter footage in the removed B02 slot (former R3 190.7897 to 198.4897 seconds). Keep R3 camera color and audio. Apply J01's approved five-frame pause cut **once** while retaining complete "forever" and "Now". The approved preview uses approximately R3 57.671333 to 57.838167 seconds and shifts subsequent timing by 0.166833 seconds; verify against the canonical recipe before final splice.
5. Regenerate the SRT and chapters against the actual final timeline. Run all exact-file picture, audio and subtitle gates, watch the complete candidate in chronological order with sound, and obtain one independent review of that complete candidate. Fix any failures and rerun only the gates affected by the fix. Deliver the final candidate and review evidence to Dan. Do not publish, upload, deploy the app or resume the dispatcher without a separate request.

The full film is the intended output of the next task. The opener decision, generated-motion verdict and first-minute checkpoint remain real gates, so stop at each one for Dan's review rather than assuming approval from the still-frame decision.

## Starter prompt for the next task

Execute `Handoffs/handoff-20260929-ro01-r7-approved-frames-motion-to-final.md` with `$long-form-content-edit`. Dan approved the exact six R6 start and end frames for H06, H04 and B01. Generate motion for both opening concepts and B01 from those locked frames within the standing budget, then show one concise narration-context review so I can choose the opener. Remove B02 and use clean graded presenter footage in its slot. Preserve R3 color and audio and the 23 exact approved R4 items. After the motion and opener are locked, show the finished first minute, then assemble, check and deliver the full RO-01 film in this task. Do not repeat calibration or publish, upload, deploy or resume the dispatcher.

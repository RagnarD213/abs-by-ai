AD (Great Again T long ad). Task name: `GAT L22 AD R1`.

# RA-25: Great Again T L22: The Scene, The Rewind, The Explanation

**R12 excerpts and scene frames ready for private review.** Production on the M2.

## December 6 R12 revisions

[Review the R12 excerpts and 2:23 scene frames](http://127.0.0.1:10546/).

- **0:16.52–0:23.96** — The full-screen breakfast with both food circles carries directly into the first after photo.
- **1:13–1:17** — Match Dan’s size and position as the age graphic clears, then ease him toward center. A brief cut to the real whole eggs covers the second jump. Interpret “116” as **1:16**.
- **2:23.01–2:28.08** — Proposed generated scene with the same couple and kitchen. He is noticeably leaner and happier, with a large steak and two whole eggs. She finishes wiping the counter, looks toward him and smiles. Wait for Dan’s start/end frame approval before generating motion. The motion then goes to Dan in context before the full R12 render.

The 4.34-second walk-in and narration are preserved. The approved R11 edit is the base. Exact excerpts, frames, gate receipts and the proposed scene range are on the M2 in the RA-25 R12 checkpoint.

## December 6 R11 review

[Watch the 3:04 R11 edit](http://127.0.0.1:10545/). The 1080p review copy is also in `Videos to Review/GAT L22 AD R11 - Full ad.mp4`.

- **0:04.34–0:16.52** — Keep the kitchen full screen through the walk-in, rewind and breakfast explanation. The full-screen food close-up highlights both the egg whites and the shake with larger red outlines.
- **0:23.96–0:27.69** — Use the approved studio trio from RA-21, with the clearer view of Dan’s abs and the existing “Real Photos of Me” label.
- **0:54** — The photo-based warm wood kitchen replaces the flat slate background. The head and glasses were re-keyed from the original C1912 camera frames using the approved house method and checked against RA-20 and the old shot.
- At **2:21.54**, extend the later after card for 13 frames so it cuts straight to the moving egg pan. The before and after groups retain 4.44 seconds of live presenter picture between them.

The M2 rendered the 5,506-frame edit. Audio packets, decoded audio and the first 130 picture frames match R10. The review scan found all 14 graphics, no unexplained picture jumps and no black frames. All 80 independent picture checks and 15 deliberate holds were accounted for. The inherited first “Whoa” caption remains about a quarter-second ahead of speech. The palette-based cutaway check reads 25% against the 35% target with the new kitchen. This is a private creative review. Reports and source records are in `r11/qa` on the M2. Final review SHA-256 `fd2da6d90c16a806d2bb0487385662bc866ce7a3b64d0005f1c379e3ca761cee`.

## December 5 full-cut review

[Watch the full 3:04 ad](http://127.0.0.1:10544/). The 1080p 16:9 cut was rendered on the M2. The same checked file is in `Videos to Review/GAT L22 AD R10 - Full ad.mp4`. The private page was verified on the M6 and left paused at the opening with sound ready for Play.

All 321 approved opening frames match R9. Dan walks in at **0:04.34** and the rewind starts at **0:06.87**. The key pass finished at 8:58:39 p.m. Central and full assembly started 16 seconds later. The body now uses the fitted narration, retimed captions, clean channel proof at **1:50–1:57**, and a closing graphic that holds through the final word.

The independent check covered all 34 picture joins and found no open visual defects. The exact-file audio and new-body caption timing checks passed. The full timing check still flags the approved opening captions at **0:04.00** and **0:08.84**. Three captions beneath the YouTube inserts clear the screenshot by 19 pixels against the 20-pixel automated target. The words and original counts are readable. The full cut is ready for creative review with those two automated findings on record.

Export SHA-256 `ee65a064e0f78050dcfc3265245421499cae966acfc4fe77eeef16b6fa72811f`. Technical reports are in `r10/qa` in the M2 checkpoint. All four generated originals were archived and the approved breakfast composite is filed as **A0418**.

## December 5 opening approval

Dan approved the [R9 opening](http://127.0.0.1:10542/) with **Gold and black** and **Scary heartbeat**. “Let's go with a scary heartbeat for the music black for the graphic. This looks and sounds real good. You nailed it here”

Use the approved 321-frame opening and rewind in the 16:9 full edit on the M2. The picture switches to Dan on frame 130 (0:04.34). Carry forward the slate-blue presenter backdrop and the existing narration. The chosen review export is `r9/review/gold-heartbeat.mp4`, SHA-256 `9ca35c4dae218a47d9b36beaab1705b8ba956da9d791671d05d89cef5e53ae91`. Opening approved. Full ad still needs its own review.

R10’s working checkpoint is `/Users/danielrose/Projects/_edit_work/RA-25` on the M2. Its internal copy matched the approved preview hash, 41 checkpoint file hashes and the C1912 backup hash. The M2 decoded a source witness frame from that copy. The calibration record is `r10/qa/calibration.log`.

The first R10 start stopped at a copied recipe’s import path. The M2 slot was reclaimed, the paths were corrected, the full narration mix was written, and house-key calibration restarted. The M2 preflight checks the source decode, file paths, imports, mic, and approved opening. `r10/recipe/run-stage.sh` records each result, frees the slot on failure, and tells the edit queue which stage stopped.

## Read first

`00-RULES.md`, `.claude/skills/_shared/VIDEO-RULES.md`, and the shoot report `Docs/SHOOT_1113_FOOTAGE_REPORT.md` (format, orientation, camera clock, full roll map).
Script: script L22 in Great Again T Ad Outlines (23 ads), Google Doc `1i_8S6ZkMDMdh17jSYe7K4JJmPNaXwnR-tGXhXhkZYU0`. The filmed wording wins where Dan departed from the script.

## Sources

Working copies: `/Volumes/Extreme/11:13 dan rose fitness shoot - green screen/`. Verified second copy: `/Volumes/Expansion/Abs By AI Raw Footage/11:13 dan rose fitness shoot - green screen/`. Never modify the originals.
Times are minutes:seconds into each roll from an audio pass: close, not frame-accurate. Read each roll's `.roll.json` sidecar (word timings, mic pick) before cutting; run `pick_lav.py` if a sidecar is missing.

| roll | range | notes |
|---|---|---|
| `C1911` | 28:48-29:29 | setup talk only |
| `C1912` | 0:02-6:31 | many hook restarts, alternate CTAs |

Orientation: **landscape 3840x2160**. Sony FX30, 29.97p, S-Cinetone / Rec.709 (grade as Rec.709, no log LUT). One stereo LPCM audio stream.

## Build

- Green screen: key with the approved house key (`.claude/skills/_shared/chroma-key/README.md`), calibrated to these rolls.
- Pick the best take of every line across all takes listed above. Watch the whole range; hook restarts and retakes are common on these rolls.
- Graphics follow the Soft Blue Light HyperFrames standard. AI clip frames, if any, go to Dan as START and END pairs first.
- First review before any full render, per `.claude/skills/_shared/PRE-RENDER-APPROVAL.md`.

## Deliver

One 16:9 long ad (3 to 5 minutes, YouTube ads). Vertical, square and 1-minute versions come later as List 3 jobs after you approve this cut. Covers and upload/setup are separate tasks after Dan approves the film (Codex owns setup).

## Starter prompts

**Claude: Opus 5.5, high effort.**
> AD (Great Again T long ad). Name this chat "GAT L22 AD R1". Read `Handoffs/video-editing/00-RULES.md` and `Docs/SHOOT_1113_FOOTAGE_REPORT.md`, then execute `Handoffs/video-editing/RA-25-great-again-t-l22-the-scene-the-rewind-the-explanation.md`: cut "Great Again T L22: The Scene, The Rewind, The Explanation" from the 11/13 green-screen shoot, rolls C1911 + C1912. Use /ad-edit. Key with the approved house chroma key. Best take of every line, first-review approvals before the full render, every gate, independent audit, deliver, send me the review copy, update the queue.

**Codex: GPT-6.1 Sol, high effort.**
> AD (Great Again T long ad). Name this chat "GAT L22 AD R1". Read `Handoffs/video-editing/00-RULES.md` and `Docs/SHOOT_1113_FOOTAGE_REPORT.md`, then execute `Handoffs/video-editing/RA-25-great-again-t-l22-the-scene-the-rewind-the-explanation.md`: cut "Great Again T L22: The Scene, The Rewind, The Explanation" from the 11/13 green-screen shoot, rolls C1911 + C1912. Use `.claude/skills/ad-edit/SKILL.md`. Key with the approved house chroma key (`.claude/skills/_shared/chroma-key/README.md`). Follow the first-review approvals before the full render. Deliver, send Dan the review copy, update `00-MASTER.md`.

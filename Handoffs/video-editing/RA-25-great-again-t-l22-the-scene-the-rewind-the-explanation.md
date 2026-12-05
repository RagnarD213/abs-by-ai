AD (Great Again T long ad). Task name: `GAT L22 AD R1`.

# RA-25: Great Again T L22: The Scene, The Rewind, The Explanation

**Filmed source ready for editing.** Registered 2026-11-14 from the 11/13 shoot. Not edited, rendered, approved, uploaded or scheduled.

## December 5 opening approval

Dan approved the [R9 opening](http://127.0.0.1:10542/) with **Gold and black** and **Scary heartbeat**. “Let's go with a scary heartbeat for the music black for the graphic. This looks and sounds real good. You nailed it here”

Use the approved 321-frame opening and rewind in the 16:9 full edit on the M2. The picture switches to Dan on frame 130 (0:04.34). Carry forward the slate-blue presenter backdrop and the existing narration. The chosen review export is `r9/review/gold-heartbeat.mp4`, SHA-256 `9ca35c4dae218a47d9b36beaab1705b8ba956da9d791671d05d89cef5e53ae91`. Opening approved. Full ad still needs its own review.

R10 is queued on the M2. Its active working checkpoint is `/Users/danielrose/Projects/_edit_work/RA-25`. The internal copy matched the approved preview hash, 41 checkpoint file hashes and the C1912 backup hash. The M2 decoded a source witness frame from that copy. The previous review link remains live. The same chat resumes from `r10/qa/calibration.log` and `r10/recipe/start-calibration.sh` after slot admission.

The first R10 start stopped at a copied recipe’s import path. The M2 slot was reclaimed, the paths were corrected, the full narration mix was written, and house-key calibration restarted. The M2 preflight now checks the source decode, file paths, imports, mic, and approved opening. Use `r10/recipe/run-stage.sh` for subsequent production steps. It records each result, frees the slot on failure, and tells the edit queue which stage stopped. Keep the full cut in progress until its own review is ready.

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

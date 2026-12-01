AD (Great Again T short ad). Task name: `GAT S01 AD R1`.

# RA-28: Great Again T S01: Stop Eating Egg Whites

**Delivered for Dan’s review.** [Watch the full 45.7-second ad](http://127.0.0.1:10081/). Dan approved Matched colour on the RA-20 white kitchen, Full voice and graphics in the [first review](http://127.0.0.1:10072/?colours=white). The completed film awaits his decision.

## Read first

`00-RULES.md`, `.claude/skills/_shared/VIDEO-RULES.md`, and the shoot report `Docs/SHOOT_1113_FOOTAGE_REPORT.md` (format, orientation, camera clock, full roll map).
Script: script S01 in Great Again T Ad Outlines (23 ads), Google Doc `1i_8S6ZkMDMdh17jSYe7K4JJmPNaXwnR-tGXhXhkZYU0`. The filmed wording wins where Dan departed from the script.

## Sources

Working copies: `/Volumes/Extreme/11:13 dan rose fitness shoot - green screen/`. Verified second copy: `/Volumes/Expansion/Abs By AI Raw Footage/11:13 dan rose fitness shoot - green screen/`. Never modify the originals.
Times are minutes:seconds into each roll from an audio pass: close, not frame-accurate. Read each roll's `.roll.json` sidecar (word timings, mic pick) before cutting; run `pick_lav.py` if a sidecar is missing.

| roll | range | notes |
|---|---|---|
| `C1906` | 0:00-3:07 |  |

Orientation: **portrait (stored 3840x2160 with rotation -90; decode to 2160x3840, add no transpose)**. Sony FX30, 29.97p, S-Cinetone / Rec.709 (grade as Rec.709, no log LUT). One stereo LPCM audio stream.

## Build

- Green screen: key with the approved house key (`.claude/skills/_shared/chroma-key/README.md`), calibrated to these rolls.
- Pick the best take of every line across all takes listed above. Watch the whole range; hook restarts and retakes are common on these rolls.
- Graphics follow the Soft Blue Light HyperFrames standard. AI clip frames, if any, go to Dan as START and END pairs first.
- First review before any full render, per `.claude/skills/_shared/PRE-RENDER-APPROVAL.md`.

## Deliver

One native 9:16 short ad, 0:59 or less. The 16:9 and square versions come later as List 3 jobs. Covers and upload/setup are separate tasks after Dan approves the film (Codex owns setup).

## Round 1 edit decisions

The original C1906 sidecar identifies the left lav channel. Four selections produce 45.742 seconds of narration.

| Section | Original C1906 seconds | Editing decision |
|---|---|---|
| Opening | 37.104–42.476 | Third read. He looks and points toward screen left for egg whites, then up to screen right for whole eggs. |
| Study and yolk | 56.560–81.910 | Keep the continuous study read. Use the Bagheri study card and real egg-separation clip B0771. |
| Food swap and free video | 137.130–149.580 | The uninterrupted pickup includes both the promise and the diet-food tease. |
| Closing invitation | 183.300–185.870 | Last complete CTA and downward point. |

The opening comparison uses the RA-20 white kitchen on the left and the approved R16 wood kitchen on the right. The take, timing, framing, presenter grade, captions, food artwork and voice match. Dan selected the white kitchen for S01. The house key is calibrated on C1906. The recommended voice fits the EQ to the lav and adds the house bass lift. First-round choices include three colour treatments, four level-matched voice tracks and the closing arrows. The M2 work directory is `/Volumes/Extreme/_edit_work/RA-28/r1`. Source decisions and the reproducible build are in `analysis/edl.json` and `recipe/`.

The independent reviewer cleared this round. Silent playback checks on the M6 verified the review players, then left them paused with sound ready for Dan.

## Full R1 review

The 1080×1920 H.264 review runs for 1,371 frames. The food hook is at 0:00–0:05, the study at 0:08–0:23, the real yolk cutaway at 0:24.5–0:26.7 and the closing invitation at 0:43–0:45.7. All 37 phrase captions were checked against the final narration. The audio and full ad passed their delivery checks, and an independent reviewer inspected the final picture and all eight edit boundaries. The M6 review page was checked silently and left paused with sound ready.

Delivery folder: `Codex Ad Videos/Stop Eating Egg Whites - RA-28/`. The VLC copy is `Videos to Review/GAT S01 AD R1 - Stop Eating Egg Whites.mp4`.

## Starter prompts

**Claude: Opus 5.5, high effort.**
> AD (Great Again T short ad). Name this chat "GAT S01 AD R1". Read `Handoffs/video-editing/00-RULES.md` and `Docs/SHOOT_1113_FOOTAGE_REPORT.md`, then execute `Handoffs/video-editing/RA-28-great-again-t-s01-stop-eating-egg-whites.md`: cut "Great Again T S01: Stop Eating Egg Whites" from the 11/13 green-screen shoot, rolls C1906. Use /ad-edit. Key with the approved house chroma key. Best take of every line, first-review approvals before the full render, every gate, independent audit, deliver, send me the review copy, update the queue.

**Codex: GPT-6.1 Sol, high effort.**
> AD (Great Again T short ad). Name this chat "GAT S01 AD R1". Read `Handoffs/video-editing/00-RULES.md` and `Docs/SHOOT_1113_FOOTAGE_REPORT.md`, then execute `Handoffs/video-editing/RA-28-great-again-t-s01-stop-eating-egg-whites.md`: cut "Great Again T S01: Stop Eating Egg Whites" from the 11/13 green-screen shoot, rolls C1906. Use `.claude/skills/ad-edit/SKILL.md`. Key with the approved house chroma key (`.claude/skills/_shared/chroma-key/README.md`). Follow the first-review approvals before the full render. Deliver, send Dan the review copy, update `00-MASTER.md`.

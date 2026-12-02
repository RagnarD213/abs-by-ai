AD (Great Again T long ad). Task name: `GAT L01 AD R1`.

# RA-17: Great Again T L01: Eat More Of This, Less Of This

## Paid ad setup

Dan approved R13 and revised X2. The [4:39 unlisted YouTube upload](https://youtu.be/Au-OZ0cgJrw) is processed in HD and serves the approved thumbnail. Paid placement awaits the Great Again T campaign account and budget. [Setup receipt](../../Docs/RA17_GAT_L01_AD_SETUP_RECEIPT_20261202.md).


**Full 4:39 cut delivered for review, December 1.** [Watch the complete landscape ad](http://127.0.0.1:10057/full-review.html). Dan approved the H3 opening, its corrected audio, and the body graphics. R7 uses those decisions throughout the full film. Two camera crops cover three source-take changes in the study and quiz. The actual review panel showed moving pictures in the hook and original archival footage, and the closing call to action after seeking. It was returned to 0:00 paused with sound ready.

The voice matches the approved full narration exactly. All 8,360 frames were decoded. The independent reviewer checked all 38 boundaries and 88 review images with zero open visual defects. The automated checks still flag the approved wide framing, the scripted cooking comparison and five caption changes that independent word timing puts within 0.02 seconds of the voice. The original scores and written review are saved with the cut. The M2 working folder is `~/Projects/_edit_work/RA-17/full7`. The Mac review copy is `Videos to Review/GAT L01 AD R7 - Full Cut.mp4`. The full assembly awaits Dan’s own review.

**Moving body review, November 30.** Dan reported a frozen presenter at 0:05. The [corrected 1:41 review](http://127.0.0.1:10057/body-review.html) replaces every held presenter image with original moving C1913 frames. The full-screen before-and-after photos are stills. The chapter timings, captions, original channel inserts and encoded narration match the preceding review. The reviewed movie is `GAT L01 AD R6 - Moving Body Graphics.mp4` in Videos to Review. Awaiting Dan’s body graphics decision.

On the M2, `~/Projects/_edit_work/RA-17/motion6` contains the reusable moving picture chunks, transparent graphics, frame checks, and corrected review. For future assemblies use these full-motion presenter tracks. The files under `body5/proofs` are separate layout stills.

**Body graphics review, November 30.** Dan approved the complete R4 opening. The [body review](http://127.0.0.1:10057/body-review.html) contains the proposed layouts, the moving original channel footage and the complete 4:39 spoken edit. The review MP4 is in Videos to Review. Dan can approve the body layouts together or identify a change by preview time. The complete film still needs the remaining graphic treatment and final picture review.

The working edit is on the M2 in `~/Projects/_edit_work/RA-17/body5`. Use `picture-plan.json` for exact picture ranges and original-media proof hashes, `timeline.json` for the real source cuts, and `radio.wav` for the complete voice. The first 1,939 frames are the approved R4 master. The two archival recordings show 4.47M subscribers / 2.6M views and 4.46M subscribers / 1.1M views. All six original transformation photos are used. Review evidence is in `video-check.json`, `benchmark.json`, the audio reports, and `independent-review.md`.

**Intro audio revision, November 30.** Dan approved the H3 picture and larger food graphics. The [revised audio cut](http://127.0.0.1:10057/h3-audio.html) balances the voice during the six side turns. The opening sentence, all 1,939 picture frames and the approved audio from the hook cut onward are preserved. Dan approved this opening and authorized the rest of the edit. Locked opening SHA-256: 437494539b036515d5668b01015b4e8c51397db2930a8b6fc0298e33ed959c5e.

**Revised opening, November 30.** Dan chose H3 and the larger food graphics shown in the [approved size examples](http://127.0.0.1:10057/food-size.html). The [previous 1:05 opening](http://127.0.0.1:10057/h3-opening.html) uses H3 from C1913 at filmed speed with Warm color and the house bass lift. At 0:16.62 it returns to the previously approved opening. All 1,441 pictures after that cut match frame for frame, and the original encoded soundtrack and timing carry through. Dan approved the opening picture and requested the voice revision above.

## Read first

`00-RULES.md`, `.claude/skills/_shared/VIDEO-RULES.md`, and the shoot report `Docs/SHOOT_1113_FOOTAGE_REPORT.md` (format, orientation, camera clock, full roll map).
Script: script L01 in Great Again T Ad Outlines (23 ads), Google Doc `1i_8S6ZkMDMdh17jSYe7K4JJmPNaXwnR-tGXhXhkZYU0`. The filmed wording wins where Dan departed from the script.

## Sources

Working copies: `/Volumes/Extreme/11:13 dan rose fitness shoot - green screen/`. Verified second copy: `/Volumes/Expansion/Abs By AI Raw Footage/11:13 dan rose fitness shoot - green screen/`. Never modify the originals.
Times are minutes:seconds into each roll from an audio pass: close, not frame-accurate. Read each roll's `.roll.json` sidecar (word timings, mic pick) before cutting; run `pick_lav.py` if a sidecar is missing.

| roll | range | notes |
|---|---|---|
| `C1913` | 5:03-12:40 | horizontal reshoot Dan called the keeper |
| `C1911` | 0:06-4:39 | Checked against the filming script on Nov 30. This is the L03 high-protein read, including the potato swap and its own close. Only lines shared verbatim with L01 are potential pickups. |
| `C1905` | 0:00-8:38 | portrait take, alternates only |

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
> AD (Great Again T long ad). Name this chat "GAT L01 AD R1". Read `Handoffs/video-editing/00-RULES.md` and `Docs/SHOOT_1113_FOOTAGE_REPORT.md`, then execute `Handoffs/video-editing/RA-17-great-again-t-l01-eat-more-of-this-less-of-this.md`: cut "Great Again T L01: Eat More Of This, Less Of This" from the 11/13 green-screen shoot, rolls C1913 + C1911 + C1905. Use /ad-edit. Key with the approved house chroma key. Best take of every line, first-review approvals before the full render, every gate, independent audit, deliver, send me the review copy, update the queue.

**Codex: GPT-6.1 Sol, high effort.**
> AD (Great Again T long ad). Name this chat "GAT L01 AD R1". Read `Handoffs/video-editing/00-RULES.md` and `Docs/SHOOT_1113_FOOTAGE_REPORT.md`, then execute `Handoffs/video-editing/RA-17-great-again-t-l01-eat-more-of-this-less-of-this.md`: cut "Great Again T L01: Eat More Of This, Less Of This" from the 11/13 green-screen shoot, rolls C1913 + C1911 + C1905. Use `.claude/skills/ad-edit/SKILL.md`. Key with the approved house chroma key (`.claude/skills/_shared/chroma-key/README.md`). Follow the first-review approvals before the full render. Deliver, send Dan the review copy, update `00-MASTER.md`.

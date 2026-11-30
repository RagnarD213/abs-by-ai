AD (Great Again T long ad). Task name: `GAT L01 AD R1`.

# RA-17: Great Again T L01: Eat More Of This, Less Of This

**Intro audio revision, November 30.** Dan approved the H3 picture and larger food graphics. The [revised audio cut](http://127.0.0.1:10057/h3-audio.html) balances the voice during the six side turns. The opening sentence, all 1,939 picture frames and the approved audio from the hook cut onward are preserved. Awaiting Dan’s audio review.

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

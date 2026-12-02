AD (Great Again T short ad). Task name: `GAT S02 AD R1`.

# RA-29: Great Again T S02: Put The Potato Back On Your Plate

**First review, 2026-11-30.** [Open the kitchen comparison](http://127.0.0.1:10129/) on the M6. The full vertical ad follows Dan's approval.

## Read first

`00-RULES.md`, `.claude/skills/_shared/VIDEO-RULES.md`, and the shoot report `Docs/SHOOT_1113_FOOTAGE_REPORT.md` (format, orientation, camera clock, full roll map).
Script: script S02 in Great Again T Ad Outlines (23 ads), Google Doc `1i_8S6ZkMDMdh17jSYe7K4JJmPNaXwnR-tGXhXhkZYU0`. The filmed wording wins where Dan departed from the script.

## Sources

Working copies: `/Volumes/Extreme/11:13 dan rose fitness shoot - green screen/`. Verified second copy: `/Volumes/Expansion/Abs By AI Raw Footage/11:13 dan rose fitness shoot - green screen/`. Never modify the originals.
Times are minutes:seconds into each roll from an audio pass: close, not frame-accurate. Read each roll's `.roll.json` sidecar (word timings, mic pick) before cutting; run `pick_lav.py` if a sidecar is missing.

| roll | range | notes |
|---|---|---|
| `C1906` | 3:07-5:25 |  |

Orientation: **portrait (stored 3840x2160 with rotation -90; decode to 2160x3840, add no transpose)**. Sony FX30, 29.97p, S-Cinetone / Rec.709 (grade as Rec.709, no log LUT). One stereo LPCM audio stream.

## Build

- Green screen: key with the approved house key (`.claude/skills/_shared/chroma-key/README.md`), calibrated to these rolls.
- Pick the best take of every line across all takes listed above. Watch the whole range; hook restarts and retakes are common on these rolls.
- Graphics follow the Soft Blue Light HyperFrames standard. AI clip frames, if any, go to Dan as START and END pairs first.
- First review before any full render, per `.claude/skills/_shared/PRE-RENDER-APPROVAL.md`.

## Round 1 first review

The opening uses the third filmed read. Dan raises both fingers for the comparison, then points toward the baked potato on screen right. The two 4.64-second previews use source frame 6371 of C1906 as their first frame. Timing, framing, presenter colour, narration, captions and food graphics are shared between the RA-20 white kitchen and the VSL wood kitchen.

The selected narration runs 46.68 seconds. It follows the opening with the continuous body beginning at about 4:05 and uses the last complete closing invitation from about 5:17. The study card shows the seven participants, ten days per diet and the original 371 and 468 ng/dL results ([Anderson et al., 1987](https://pubmed.ncbi.nlm.nih.gov/3573976/)). The food graphics reuse campaign artwork.

On December 1, Dan selected the VSL wood kitchen and House voice for S02 and approved the remaining first-review choices, including Matched colour and the graphics.

## Round 1 full ad review

[Watch the 46.68-second vertical ad](http://127.0.0.1:10131/). The native 1080 × 1920 export passed delivery checks and an independent visual review of all 11 edit boundaries. The edit holds the wider closing shot through the two-handed point, reprises the approved food art during the diet explanation, and restores the final sound of “steak” from the same lav take around 0:39. House voice was verified offline against the approved mix. The generic reference measures drier and lighter in bass.

Dan reviewed R1 and requested the framing revision below. The master and rebuild recipe are in `Codex Ad Videos/Put The Potato Back On Your Plate - RA-29/`. The working media and original quality receipts are in `/Volumes/SSK SSD/_edit_work/RA-29/r1`.

## Round 2 framing revision

On December 1, Dan asked: “At 28 seconds there's a weird zoom where, within a take, I switch positions. Fix that at 28 seconds”. The crop starts moving at 0:27.094 between the study and the next line of the same take. Hold the established study crop through that line and start the next food-swap reframe from the held position. The [R1 review](http://127.0.0.1:10131/) remains available. Dan moved R2 to the M2. The required 444 files passed checksum verification and a test render on the M2’s Extreme SSD.

[Approved R2](http://127.0.0.1:10132/). R2 holds the study framing as the graphic ends and through the next line. The independent review and all 39 applicable delivery checks passed. All 2,189 audio packets match R1. Dan approved R2 on December 1 after watching 0:26–0:30 and requested the [paid setup handoff for Gemini](../handoff-20261201-ra29-gat-s02-ad-setup.md).

## Deliver

One native 9:16 short ad, 0:59 or less. The 16:9 and square versions come later as List 3 jobs. Covers and upload/setup are separate tasks after Dan approves the film (Codex owns setup).

## Starter prompts

**Claude: Opus 5.5, high effort.**
> AD (Great Again T short ad). Name this chat "GAT S02 AD R1". Read `Handoffs/video-editing/00-RULES.md` and `Docs/SHOOT_1113_FOOTAGE_REPORT.md`, then execute `Handoffs/video-editing/RA-29-great-again-t-s02-put-the-potato-back-on-your-plate.md`: cut "Great Again T S02: Put The Potato Back On Your Plate" from the 11/13 green-screen shoot, rolls C1906. Use /ad-edit. Key with the approved house chroma key. Best take of every line, first-review approvals before the full render, every gate, independent audit, deliver, send me the review copy, update the queue.

**Codex: GPT-6.1 Sol, high effort.**
> AD (Great Again T short ad). Name this chat "GAT S02 AD R1". Read `Handoffs/video-editing/00-RULES.md` and `Docs/SHOOT_1113_FOOTAGE_REPORT.md`, then execute `Handoffs/video-editing/RA-29-great-again-t-s02-put-the-potato-back-on-your-plate.md`: cut "Great Again T S02: Put The Potato Back On Your Plate" from the 11/13 green-screen shoot, rolls C1906. Use `.claude/skills/ad-edit/SKILL.md`. Key with the approved house chroma key (`.claude/skills/_shared/chroma-key/README.md`). Follow the first-review approvals before the full render. Deliver, send Dan the review copy, update `00-MASTER.md`.

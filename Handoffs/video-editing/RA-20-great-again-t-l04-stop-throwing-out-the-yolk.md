AD (Great Again T long ad). Task name: `Stop Throwing Out the Yolk AD R1`.

# RA-20: Great Again T L04: Stop Throwing Out The Yolk

**Filmed source ready for editing.** Registered 2026-11-14 from the 11/13 shoot. Not edited, rendered, approved, uploaded or scheduled.

## Read first

`00-RULES.md`, `.claude/skills/_shared/VIDEO-RULES.md`, and the shoot report `Docs/SHOOT_1113_FOOTAGE_REPORT.md` (format, orientation, camera clock, full roll map).
Script: script L04 in Great Again T Ad Outlines (23 ads), Google Doc `1i_8S6ZkMDMdh17jSYe7K4JJmPNaXwnR-tGXhXhkZYU0`. The filmed wording wins where Dan departed from the script.

## Sources

Working copies: `/Volumes/Extreme/11:13 dan rose fitness shoot - green screen/`. Verified second copy: `/Volumes/Expansion/Abs By AI Raw Footage/11:13 dan rose fitness shoot - green screen/`. Never modify the originals.
Times are minutes:seconds into each roll from an audio pass: close, not frame-accurate. Read each roll's `.roll.json` sidecar (word timings, mic pick) before cutting; run `pick_lav.py` if a sidecar is missing.

| roll | range | notes |
|---|---|---|
| `C1911` | 4:39-9:07 |  |

Orientation: **landscape 3840x2160**. Sony FX30, 29.97p, S-Cinetone / Rec.709 (grade as Rec.709, no log LUT). One stereo LPCM audio stream.

## Build

- Green screen: key with the approved house key (`.claude/skills/_shared/chroma-key/README.md`), calibrated to these rolls.
- Pick the best take of every line across all takes listed above. Watch the whole range; hook restarts and retakes are common on these rolls.
- Graphics follow the Soft Blue Light HyperFrames standard. AI clip frames, if any, go to Dan as START and END pairs first.
- First review before any full render, per `.claude/skills/_shared/PRE-RENDER-APPROVAL.md`.

## Deliver

December 2, round 4, [current M6 review](http://127.0.0.1:10124/). At 0:11.6–0:18.5 the approved desktop diet interview and workout recordings show both YouTube counts without ad overlays. Independent review passed. Awaiting Dan. Receipts in the SSK job folder, round4/qa.

December 2, revised full cut: [Review on M6](http://127.0.0.1:10123/). Both Six Pack Shortcuts inserts at 0:12, reshaped meat and oil covers, and 3.6 seconds of live kitchen footage between the retitled first-person photo cards. Checked and awaiting Dan. Exact file and review receipts: SSK job folder, round3/qa.


December 2: the [full 2:38 review cut](http://127.0.0.1:10122/) is checked and awaiting Dan. All 1,958 approved opener frames match. New scenes include the three covered foods, the two photo sets and the Watch Now close. Exact-file, independent visual and review-player receipts are in `round2/qa` on the SSK. The three low-motion detections belong to the approved study card.


### Round 1 edit notes, November 30

Matched the L04 outline to the Seagate C1911 word timings and contact sheet. The measured lav is channel 1 (left) of the stereo stream. Source times below are transcript anchors in seconds, pending motion and audio checks at each join.

| Beat | Source anchors | Edit notes |
|---|---|---|
| Opening question | 287.94, 296.02, 303.52, 311.62, 318.60 | Five complete reads. Start the comparison with the fifth, which flows into “I’ll reveal the answer” at 324.42. Check each hand against whole eggs on Dan’s right and the carton on his left before locking the hook. |
| Founder and study | 326.74–344.96, 352.98–361.96 | Two fresh transcriptions of the lav agree on “over 4.4 million.” Both the lower third and caption use 4.4 million. The third egg-white line leads into “same amount of protein.” Check the apparent stumble in “testosterone” against the lav. |
| Answer and yolk explanation | 385.76–415.16 | Last complete reveal flows into the explanation. Align zero on the 30-second clock, the buzzer, check and X to “That’s right, whole eggs” at 388.30. Time the clock on the assembled audio. |
| Why it matters and three food swaps | 424.90–437.12, 443.42–467.22 | Check the two gaps against the recording before shortening. The three covered items stay covered. |
| First CTA and personal story | 470.52–487.64, 493.46–529.99 approximately | Resume on the second “That’s why” and use the second “This was me.” Preserve “So don’t procrastinate” ahead of the closing pickup. |
| Final CTA | 534.00–538.18 or 539.82–544.12 | Two complete pickups. Check the down-point and end pose, then hold the Watch Now graphic through the final word. L05 starts at 548.18. |

Production resumed November 30 on the M6. The SSK passed a flushed write and readback. The live M2 edit queue showed no RA-20 claim, and the M6 acquired the edit slot. Work folder: `/Volumes/SSK SSD/_edit_work/RA-20`. The full C1911 source copy was independently read back and its SHA-256 matched the source (receipt in `source/C1911.sha256`). The first dialogue assembly is in `edit/dialogue-R1.fcpxml`, with frame ranges in `edit/dialogue-R1.json` and a mono lav assembly in `edit/dialogue-R1.wav`. Eight sections run 2:39.76. The fifth hook and first complete closing pickup are provisional.

### First-cut production on the SSK

December 1: Dan approved the complete revised opener including the pool press. Use `edit/opening-pool-press.mp4` for the opening of the continuing edit.

Dan selected Studio color and House voice for RA-20. After viewing the opening side by side, Dan chose the current white kitchen over the VSL wood kitchen. Use the white kitchen for this ad.

The working review is the first 1:05 of the 2:40 dialogue assembly. The fifth hook points to the plate on screen left and the egg-white carton on screen right. The countdown runs for thirty seconds and the answer falls at 0:38.28. The kitchen and food cutouts are the RA-17 assets. Real inserts are B0683 (Dan lifting), B0771 (separating the yolk) and B0323 (three whole eggs in the pan). The on-screen study credits Bagheri et al., 2021, PMID 33306586.

The opening sample calibration rendered 66 frames. On the SSK, `key/opening.log` tracks the four presenter sections and `qa/` holds the voice, graphics, assembly and benchmark logs. `recipe/wait_for_opening.py` starts the first-minute assembly when its inputs finish. The checked [1:05 opening](http://127.0.0.1:10120/) is ready for Dan. The served movie matched the independently checked file and the mobile playback check passed. The queue is at draft_review. No full-ad render or public upload is authorized at this stage.

One 16:9 long ad (3 to 5 minutes, YouTube ads). Vertical, square and 1-minute versions come later as List 3 jobs after you approve this cut. Covers and upload/setup are separate tasks after Dan approves the film (Codex owns setup).

## Starter prompts

**Claude: Opus 5.5, high effort.**
> AD (Great Again T long ad). Name this chat "Stop Throwing Out the Yolk AD R1". Read `Handoffs/video-editing/00-RULES.md` and `Docs/SHOOT_1113_FOOTAGE_REPORT.md`, then execute `Handoffs/video-editing/RA-20-great-again-t-l04-stop-throwing-out-the-yolk.md`: cut "Great Again T L04: Stop Throwing Out The Yolk" from the 11/13 green-screen shoot, rolls C1911. Use /ad-edit. Key with the approved house chroma key. Best take of every line, first-review approvals before the full render, every gate, independent audit, deliver, send me the review copy, update the queue.

**Codex: GPT-6.1 Sol, high effort.**
> AD (Great Again T long ad). Name this chat "Stop Throwing Out the Yolk AD R1". Read `Handoffs/video-editing/00-RULES.md` and `Docs/SHOOT_1113_FOOTAGE_REPORT.md`, then execute `Handoffs/video-editing/RA-20-great-again-t-l04-stop-throwing-out-the-yolk.md`: cut "Great Again T L04: Stop Throwing Out The Yolk" from the 11/13 green-screen shoot, rolls C1911. Use `.claude/skills/ad-edit/SKILL.md`. Key with the approved house chroma key (`.claude/skills/_shared/chroma-key/README.md`). Follow the first-review approvals before the full render. Deliver, send Dan the review copy, update `00-MASTER.md`.

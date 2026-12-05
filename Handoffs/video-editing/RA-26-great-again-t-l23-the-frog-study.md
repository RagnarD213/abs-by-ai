AD (Great Again T long ad). Task name: `GAT L23 AD R1`.

# RA-26: Great Again T L23: The Frog Study

## December 5 final approval

Dan approved and finalized the exact 3:31 Breaking News cut. The M6 master matches the approved review by SHA-256. [Paid setup handoff](../handoff-20261205-ra26-gat-l23-ad-setup.md). Dan wants this studio and its integrated video-wall graphics reused for [future fear-based hooks](../../Docs/memory/gat-breaking-news-fear-hooks.md).

## December 4 full cut review

**December 4, 2026. [Review the full Breaking News ad](http://127.0.0.1:10540/).** The 3:31 landscape cut awaits Dan's review. The first 1,681 pictures match the approved 56-second opening frame for frame. The study comparisons and quiz stay on the video wall, with real desktop channel proof at 2:33 and separate original photo panels at 2:45 and 2:59. The panels have 3.904 seconds of live presenter footage between them. The recorded close says, “Click the button below right now and start the quiz.” The matching VLC copy is in `Videos to Review`.

The final 1920×1080 render is 6,334 native frames with SHA-256 `d039991194a03d68b27028381cd0dae534bd3480597686781d7a91e3a372dc46`. The voice check passed at −14.2 LUFS and −1.5 dBTP. The exact-file watch judged all 59 artifacts, with 0 open defects and a separate 62-frame scan. The M6 mirror served matching bytes and sought to the photo section and final quiz. The player was handed back paused at the beginning with sound ready. Build, edit sheet, and check receipts are on the M2 in `/Volumes/Extreme/_edit_work/RA-26/r1/full-ad/`.

The generic off-set pacing measurements recorded 9% off the main scene, a 69.2-second palette hold and 7.7 detected picture changes per minute. The approved studio keeps the background fixed while proof graphics change on its video wall. The review stays on Dan’s requested treatment. The fixed-set exception is documented in `qa/locked-studio-style.json`. The full automated gate passed audio, picture integrity, script fidelity, the all-frame screen scan, and the independent watch. It flagged 14 intentional reframes that the boundary review cleared, plus a 19 px margin on the desktop captions against the 20 px target. The recheck with the current phrase-caption checker matched 156 of 157 starts, verified all artwork, and flagged timing differences on 20 cues including cues in the approved opening. The independent review cleared the visible cut. The automated results remain recorded in `qa/shared-delivery-gate.json` and `qa/phrase-caption-check.json`. This file is the creative review copy and approval is pending.

## December 4 approval to build the full ad

Dan approved the 56-second opening and directed the full edit. “I approve the longer opening. Keep the Breaking News set and the graphics on the video wall and go ahead with the full ad.” Lock the reviewed 1,681 pictures and stereo voice from the [56-second cut](http://127.0.0.1:10537/) with SHA-256 `69dbe404388512054358c4ea3fc20d8838cec06d9c7cd1b3f05d369525602a22`.

**December 4, 2026. [Review the 56-second Breaking News opening](http://127.0.0.1:10537/).** The approved opening is intact. The video wall carries the atrazine setup, comparison maps, study findings and the pivot to men over 40. Dan approved this opening and directed the full edit.

The checked 1080p file uses the original 169 opening pictures, followed by C1912 source frames [14135, 15426) and [15537, 15758). It uses the complete generations pickup. The voice measures −14.2 LUFS and −1.6 dBTP. The M6 review and VLC copies match the independently checked file, and the review player is paused at the beginning with sound ready. Recipes and receipts are under \`/Volumes/Extreme/_edit_work/RA-26/r1/longer-opening/\` on the M2.

**December 4, 2026. [Review the revised Breaking News opening](http://127.0.0.1:10536/).** Dan chose the Breaking News set. “The Frog Study,” the frog illustration, and the Male-to-Female change now sit inside the studio’s video wall, tracking its perspective and visible panel seams. The revised 5.64-second opening uses the original take, house key, framing, color, captions, timing, and bit-identical stereo audio. Dan approved this graphic and requested the longer cut.

The M2’s final review file, wall-graphic recipe, and independent check are in `/Volumes/Extreme/_edit_work/RA-26/r1/news-wall/`. The exact 1080p file decoded to 169 frames, matched the prior opening’s audio, and scrubbed in the M6 review player. The player was checked muted and left paused, sound-ready, and at the beginning.

The [earlier three-studio comparison](http://127.0.0.1:10532/) remains available for reference.

The M2 studio recipe, original landscape plates and checks are in `/Volumes/Extreme/_edit_work/RA-26/r1/studios/`. The M6 managed review mirror serves matching media hashes and supports scrubbing. The side-by-side player played through silently and scrubbed to its midpoint. All four players were returned to the beginning, paused and sound-ready.

The [earlier white and wood kitchen comparison](http://127.0.0.1:10530/) is still available for reference.

The M2 rendered the paired 1080p versions from C1912 frames 13966–14134 at 29.97 fps. Both exports share the same complete third hook, presenter crop and grade, captions, frog graphic and stereo voice. A source timing check identified and corrected a clipped last word before delivery. The final graphic leaves clear space between the illustration and its heading.

The key’s motion-compensated flicker was 0.399 overall and 0.255 at the hair relative to the camera footage. The skin-edge dark-rim fraction was 0.85% versus 5.58% in the source. Independent exact-file review confirmed at least 82 pixels of hair clearance, frame synchronization, identical audio payloads, and −14.1 LUFS / −1.7 dBTP. The managed M6 player was tested silently at desktop and 390-pixel widths. All three players were left paused and sound-ready. Work and receipts are on the M2 at `/Volumes/Extreme/_edit_work/RA-26/r1/`.

## December 4 background decision

Dan approved the **Breaking News** set and built-in video-wall graphic on December 4, 2026: “Okay, that looks good. Keep the Breaking News set and the graphic on the video wall. Go ahead with the longer cut.” Lock the approved 169-frame opening. Carry the wall treatment into the longer first review through the study and its payoff.

## R1 preparation

- The Extreme has C1912. The verified Expansion copy has the existing `C1912.roll.json` and `C1912.roll/words.json` sidecars. The roll is landscape 3840×2160, 29.97 fps, BT.709. The sound report verifies spoken narration on the left lav only, measured at −23.3 dB RMS with 35 dB signal-to-noise.
- The sidecar marks the L23 slate at 391.06 seconds, with opening reads around 428.16, 442.40, and 465.58 seconds. Start by checking the third opening, which flows into the full read. Check the hook gestures, exact frame boundaries, and closing pickups after 11:45 against the source.
- The current L23 script opens with Dan on the left, a frog on a lily pad on the right, and a male-to-female symbol change. Use the same frog artwork and timed graphic in both kitchen previews. The script's personalized quiz requirement applies when the ad is set up.
- The preceding same-roll job has the 16:9 house-key recipe and original kitchen plates on the M2 under `/Volumes/Extreme/_edit_work/RA-25/r1/`. The white plate is `assets/kitchen_photo.jpg`, and the VSL wood plate is `assets/vsl-wood-original.jpg`. Its clean C1912 frames at 400 and 405 seconds are calibration candidates. Check them against the chosen L23 take before keying. Compare the rendered previews with the approved RA-20 opening.
- Record Dan’s background choice before building the longer opening. Use the source map in `r1/edit/source-map.md` for the dialogue assembly. Finish the later asset approvals before the full 16:9 render.

## Read first

`00-RULES.md`, `.claude/skills/_shared/VIDEO-RULES.md`, and the shoot report `Docs/SHOOT_1113_FOOTAGE_REPORT.md` (format, orientation, camera clock, full roll map).
Script: script L23 in Great Again T Ad Outlines (23 ads), Google Doc `1i_8S6ZkMDMdh17jSYe7K4JJmPNaXwnR-tGXhXhkZYU0`. The filmed wording wins where Dan departed from the script.

## Sources

Working copies: `/Volumes/Extreme/11:13 dan rose fitness shoot - green screen/`. Verified second copy: `/Volumes/Expansion/Abs By AI Raw Footage/11:13 dan rose fitness shoot - green screen/`. Never modify the originals.
Times are minutes:seconds into each roll from an audio pass: close, not frame-accurate. Read each roll's `.roll.json` sidecar (word timings, mic pick) before cutting; run `pick_lav.py` if a sidecar is missing.

| roll | range | notes |
|---|---|---|
| `C1912` | 6:31-12:17 | complete take about 7:46-11:48 |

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
> AD (Great Again T long ad). Name this chat "GAT L23 AD R1". Read `Handoffs/video-editing/00-RULES.md` and `Docs/SHOOT_1113_FOOTAGE_REPORT.md`, then execute `Handoffs/video-editing/RA-26-great-again-t-l23-the-frog-study.md`: cut "Great Again T L23: The Frog Study" from the 11/13 green-screen shoot, rolls C1912. Use /ad-edit. Key with the approved house chroma key. Best take of every line, first-review approvals before the full render, every gate, independent audit, deliver, send me the review copy, update the queue.

**Codex: GPT-6.1 Sol, high effort.**
> AD (Great Again T long ad). Name this chat "GAT L23 AD R1". Read `Handoffs/video-editing/00-RULES.md` and `Docs/SHOOT_1113_FOOTAGE_REPORT.md`, then execute `Handoffs/video-editing/RA-26-great-again-t-l23-the-frog-study.md`: cut "Great Again T L23: The Frog Study" from the 11/13 green-screen shoot, rolls C1912. Use `.claude/skills/ad-edit/SKILL.md`. Key with the approved house chroma key (`.claude/skills/_shared/chroma-key/README.md`). Follow the first-review approvals before the full render. Deliver, send Dan the review copy, update `00-MASTER.md`.

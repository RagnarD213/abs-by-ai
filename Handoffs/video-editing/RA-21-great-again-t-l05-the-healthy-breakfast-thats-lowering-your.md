AD (Great Again T long ad). Task name: `GAT L05 AD R1`.

# RA-21: Great Again T L05: The "Healthy" Breakfast That's Lowering Your Testosterone

**Finalized December 5, 2026.** Dan approved the complete [R12 landscape cut](http://127.0.0.1:11321/). [Sol setup handoff](../handoff-20261205-ra21-gat-l05-ad-setup.md).

## Read first

`00-RULES.md`, `.claude/skills/_shared/VIDEO-RULES.md`, and the shoot report `Docs/SHOOT_1113_FOOTAGE_REPORT.md` (format, orientation, camera clock, full roll map).
Script: script L05 in Great Again T Ad Outlines (23 ads), Google Doc `1i_8S6ZkMDMdh17jSYe7K4JJmPNaXwnR-tGXhXhkZYU0`. The filmed wording wins where Dan departed from the script.

## Sources

Working copies: `/Volumes/Extreme/11:13 dan rose fitness shoot - green screen/`. Verified second copy: `/Volumes/Expansion/Abs By AI Raw Footage/11:13 dan rose fitness shoot - green screen/`. Never modify the originals.
Times are minutes:seconds into each roll from an audio pass: close, not frame-accurate. Read each roll's `.roll.json` sidecar (word timings, mic pick) before cutting; run `pick_lav.py` if a sidecar is missing.

| roll | range | notes |
|---|---|---|
| `C1911` | 9:08-14:47 |  |

Orientation: **landscape 3840x2160**. Sony FX30, 29.97p, S-Cinetone / Rec.709 (grade as Rec.709, no log LUT). One stereo LPCM audio stream.

## Build

- Green screen: key with the approved house key (`.claude/skills/_shared/chroma-key/README.md`), calibrated to these rolls.
- Pick the best take of every line across all takes listed above. Watch the whole range; hook restarts and retakes are common on these rolls.
- Graphics follow the Soft Blue Light HyperFrames standard. AI clip frames, if any, go to Dan as START and END pairs first.
- First review before any full render, per `.claude/skills/_shared/PRE-RENDER-APPROVAL.md`.

## Deliver

One 16:9 long ad (3 to 5 minutes, YouTube ads). Vertical, square and 1-minute versions come later as List 3 jobs after you approve this cut. Covers and upload/setup are separate tasks after Dan approves the film (Codex owns setup).

## R1 editing checkpoint, December 2

C1911 has a measured left lav and a word-timed transcript covering L05 through the final call to action. The M6 has a complete staged C1911 under the RA-20 source folder. Both kitchen photos and the same-roll 4K key calibration are in that job’s assets and key folders. Read these as source material and work in RA-21’s own folder. On the M2 the camera roll is on Extreme and its sidecar and words are on Expansion. The picked L05 script is also in section L05, Script 1, of `Handoffs/great-again-t-20261105/l03-l05-blind-test.html`.

The kitchen review uses the same opening in both versions. Compare the short read at 609.7 seconds with the complete “One of these breakfasts” read at 629.3–634.24 seconds. Use the latter. In the first read both index fingers go up on “these,” then the hands drop. In the second, Dan names the breakfasts, opens his hands to both sides, then lifts the hand on screen left on “the one you think is healthy.” Place the left food graphic outside that hand. Verify frame boundaries on the moving hook. Both breakfasts must be visible from the first frame. On screen left show the egg-white omelet and protein shake. On screen right show three whole eggs and fried potatoes. Fit the food to his actual gesture. The RA-20 egg-only comparison has different foods and order. Keep sound, captions, framing, presenter and food graphics identical across the two kitchens.

### Dialogue selects for the next cut

These are source seconds from the roll transcript. Verify boundaries and performance against picture and sound. Speech times can be off by more than a second near resets.

| Section | Candidate source ranges | Edit note |
|---|---|---|
| Hook and breakfast reveal | 629.3–634.24, 654.76–674.04 | Remove setup and the two abandoned research reads. Locate the actual “Because” in the final delivery. |
| Stakes and egg study | 677.58–691.22, 699.64–717.08 | Keep the continuous stakes read and the eggs comparison that continues into “Same amount of protein.” |
| Shake study and swap | 717.96–744.46 | Keep the spoken 10-day diet comparison and his gesture on the potato swap. |
| Reassurance, teaser and first invitation | 750.28–753.76, 759.3–773.34, 780.9–784.48 | Remove the repeated reassurance and teaser. Check which “meat to buy” delivery fits the join. |
| Four questions and founder story | 806.36–831.56 | Use the four-question pickup that continues into his introduction. Verify the channel figure against the recording before captioning it. |
| Transformation and close | about 841–870.54, 873.16–883.92 | Find the last complete “Once I started eating” after the three false starts. Keep the final spoken word, before the L07 slate. |

A direct measurement of the left lav found the opening speech rising at 629.52 seconds and the final word decaying after 634.16. Preserve a short pickup and the decay when setting frame boundaries. The existing source sheet shows an empty green screen around Dan at this point, so the two breakfast plates need to be supplied in the edit. The end of the repeated transformation lead-in has a clean break before speech resumes at 841.44 seconds.

The initial selects total roughly 2:48. The 787–806 second break is a camera reset. Dan leaves his mark, the transcript has no intervening ad line, and the left lav averages roughly -46 to -54 dBFS from 788 through 805 seconds. Keep the complete story and final CTA and report the actual runtime after editing.

The first owner decision is the kitchen for this ad. After that, provide the opening, colour and level-matched sound options and the remaining graphics and clips in spoken context for approval before the full render. For a same-shoot landscape benchmark, Dan approved RA-17’s H3 opening with larger food graphics and house voice. Its approval and link are in the RA-17 delivery’s notes-r7.md. The complete RA-28 egg ad is a second same-shoot reference. Use them for comparison, run silent checks, and put the checked review link in this chat and the M6 notification. The checked 150-frame kitchen comparison is available at the link above. The two versions share the same keyed frames, graphics, captions and voice. Dan selected Wood for this ad. Resume on the M2 in /Volumes/Extreme/_edit_work/RA-21, using the exact frame selects in edit/dialogue-selects.json and the level-tested audio in audio/house.wav.

## Opening on wood, December 2

The M2 produced four 350-frame motion samples and four matched 30-second voice auditions. The first 5 seconds preserve the selected wood opening. The ad then cuts to the two breakfast plates and returns to Dan with the egg-white plate as he names the foods. Recommended choices are House colour, original framing and House bass. The exact review media, independent verdict and browser checks are in the M2 job’s round2 folder. Dan approved all three recommendations on December 2. Use the locked reference for the remaining graphics and clips in narrated context.

## Foreground breakfast table comparison

Dan requested both breakfasts physically on the table in front of him, compared with the previous cards. Preserve Wood and use the approved RA-22 table-v2 layout as the reference. The checked [side-by-side](http://127.0.0.1:10421/) shows the new table on the left and the exact prior graphics on the right. Both retain the same 350 frames of dialogue, with a table close-up at 5.005 seconds in the new version. The files and audit are on the M2 in round3-table. Dan chose the breakfast cards because the table did not look real enough. Wood and the cards are approved for L05. Dan subsequently approved the recommended House colour, original framing and House bass.

## Breakfast swap and free-video invitation, December 2

[Four checked, narrated R4 excerpts](http://127.0.0.1:10521/), in review order. The time ranges below are positions in the ad.

| Watch range | Excerpt |
|---|---|
| 1:04–1:18 | Shake to potatoes. The answer plate and caption arrive together on “potatoes.” |
| 1:38–1:45 | First invitation. The meat-and-oil promise gives the viewer a reason to click, then the actual quiz screen appears. |
| 0:34–0:50 | The whole-egg and egg-white servings land with Dan’s read. |
| 1:48–1:55 | The original channel interview cuts to the ab workout with each video’s counts visible. |

Dan closed the study question. The editor owns routine proof details. The M2 checkpoint is `round4-proof` with the render recipe, source alignment, exact-file checks and owner-player receipt. Dan approved all four excerpts on December 3 and instructed the editor to proceed. The transformation sequence, remaining body footage and final film are still pending.

## Transformation and close, December 3

Dan approved all four R4 exports. Their exact hashes are recorded on the M2 in `round4-proof/dan-approval.json`. The 5,014-frame ad is mapped to its original camera takes and checked inserts in `edit/body-conform.json`. Caption timing and copy are in `edit/body-cues.json`. The “wrong” token after “same breakfast tomorrow” is a transcription error. Preserve the original spoken pause.

[Review the final visual sequence and ending](http://127.0.0.1:10621/). The transformation is at 2:02–2:17. Three real before photos give way to 120 frames (4.004 seconds) of Dan on camera in the wood kitchen, then three real after photos on “I got abs.” Both sets are labelled “Real Photos of Me.” At 2:39–2:47, the approved invitation artwork carries the final spoken click. The M2 checkpoint is `round5`. After Dan's visual approval, use the exact reviewed renders in the full 16:9 film and the approved opening and R4 inputs; finish the remaining live footage, full-film sound mix and delivery checks.

## Starter prompts

**Claude: Opus 5.5, high effort.**
> AD (Great Again T long ad). Name this chat "GAT L05 AD R1". Read `Handoffs/video-editing/00-RULES.md` and `Docs/SHOOT_1113_FOOTAGE_REPORT.md`, then execute `Handoffs/video-editing/RA-21-great-again-t-l05-the-healthy-breakfast-thats-lowering-your.md`: cut "Great Again T L05: The "Healthy" Breakfast That's Lowering Your Testosterone" from the 11/13 green-screen shoot, rolls C1911. Use /ad-edit. Key with the approved house chroma key. Best take of every line, first-review approvals before the full render, every gate, independent audit, deliver, send me the review copy, update the queue.

**Codex: GPT-6.1 Sol, high effort.**
> AD (Great Again T long ad). Name this chat "GAT L05 AD R1". Read `Handoffs/video-editing/00-RULES.md` and `Docs/SHOOT_1113_FOOTAGE_REPORT.md`, then execute `Handoffs/video-editing/RA-21-great-again-t-l05-the-healthy-breakfast-thats-lowering-your.md`: cut "Great Again T L05: The "Healthy" Breakfast That's Lowering Your Testosterone" from the 11/13 green-screen shoot, rolls C1911. Use `.claude/skills/ad-edit/SKILL.md`. Key with the approved house chroma key (`.claude/skills/_shared/chroma-key/README.md`). Follow the first-review approvals before the full render. Deliver, send Dan the review copy, update `00-MASTER.md`.

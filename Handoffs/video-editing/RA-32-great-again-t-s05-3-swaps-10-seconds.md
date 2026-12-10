AD (Great Again T short ad). Task name: `GAT S05 AD R1`.

# RA-32: Great Again T S05: 3 Swaps, 10 Seconds

**December 3, Codex. [Opening review](http://127.0.0.1:10435/).** The M2 rendered and checked the 5.47-second white and wood kitchen comparison from the fourth C1906 opening take. Both versions share the same framing, captions, food reveal timing and encoded narration. Whole eggs appear on the leftward point and egg whites on the rightward point. Recommend the wood kitchen for clearer contrast around the egg graphics. Matched colour and Full voice are the starting picks.

The sample was benchmarked against the approved S01 master and cleared by an independent reviewer. The keyed edges are steadier than the camera picture, and the largest transparency readings come from the portions of the glasses that extend past the face. Both sample copies are 1080×1920. The M6 review page passed silent playback and seeking checks, with every player paused and ready for sound on Play. The samples and checks are in `/Volumes/Extreme/_edit_work/RA-32/r1`.

**Approved by Dan, December 3.** “Wood. Keep the matched color and full voice, and go ahead with the rest of the ad on the M2.” Carry these choices into the 9:16 full-ad review. The rest of the edit stays on the M2.

The opening transcript and source frames confirm the remaining food cues. Butter and chicken breast appear on the left, and olive oil and steak on the right. The frame and word cues are in `r1/hook-cues.json` on the M2. Body dialogue alignment is staged for the next available M2 edit slot.

**M2 restart, December 3.** At 1:28 p.m. Central the earlier runner acquired a slot and released it after the Extreme drive failed the space check. Reclaimed 5.21 GB of opening-key intermediates, verified every archived file, and reserved 5 GB for bounded picture batches. The opening preview and approval remain in place. The archive receipt is `r1/key/archive-20261203.json`. The M2 admitted RA-32 and accepted the dialogue alignment, wood-kitchen hook continuation, and food graphics jobs into the render queue.

The M2 assembled the first full export at 3:44 p.m. Central. The editor resumed quality checks at 5:06 p.m. After the checks flagged early captions and exposed picture edits, the M2 retimed the captions, widened the air quotes and close, and used food and study cutaways. Two pauses are shorter and every spoken line remains in the cut.

**Full ad delivered for review, December 3.** [Watch the 53.72-second cut](http://127.0.0.1:10440/). The 1080 × 1920 master uses the approved wood kitchen, Matched color and Full voice. The published review page includes the 540p copy, full captions and the voice comparison. The exact master passed the delivery and audio checks. An independent reviewer judged all 14 edit boundaries and 31 watch images with no open defects. The review page was checked silently on the M6 and is sound-ready on Play. Dan's full-film approval is pending.

**Round 2 quiz draft, December 4.** [Watch the 58.725-second M2 cut](http://127.0.0.1:10442/). Dan asked to smooth the graphics and append a five-second provisional quiz card. The opening food images, tags and names now stay still after their eased reveals. The study and food cutaways hold steady, the zinc result fades in on its original cue, and the closing arrows stay in place. The original edit and voice are retained. The exact draft passed picture, caption, timing and silent playback checks. Independent review checked all 33 watch images, 15 boundaries and 18 intentional artwork holds, with zero open defects.

The new card runs from 0:53.720 to 0:58.725. It says “Click Take Quiz to start the free testosterone quiz.” Its two sample question screens have no visible question count or progress indicator. The final quiz design is pending from Dan. Replace the provisional panel, then return the updated cut for final approval.

## Read first

`00-RULES.md`, `.claude/skills/_shared/VIDEO-RULES.md`, and the shoot report `Docs/SHOOT_1113_FOOTAGE_REPORT.md` (format, orientation, camera clock, full roll map).
Script: script S05 in Great Again T Ad Outlines (23 ads), Google Doc `1i_8S6ZkMDMdh17jSYe7K4JJmPNaXwnR-tGXhXhkZYU0`. The filmed wording wins where Dan departed from the script.

## Sources

Working copies: `/Volumes/Extreme/11:13 dan rose fitness shoot - green screen/`. Verified second copy: `/Volumes/Expansion/Abs By AI Raw Footage/11:13 dan rose fitness shoot - green screen/`. Never modify the originals.
Times are minutes:seconds into each roll from an audio pass: close, not frame-accurate. Read each roll's `.roll.json` sidecar (word timings, mic pick) before cutting; run `pick_lav.py` if a sidecar is missing.

| roll | range | notes |
|---|---|---|
| `C1906` | 10:20-13:48 |  |

Orientation: **portrait (stored 3840x2160 with rotation -90; decode to 2160x3840, add no transpose)**. Sony FX30, 29.97p, S-Cinetone / Rec.709 (grade as Rec.709, no log LUT). One stereo LPCM audio stream.

## Build

- Green screen: key with the approved house key (`.claude/skills/_shared/chroma-key/README.md`), calibrated to these rolls.
- Pick the best take of every line across all takes listed above. Watch the whole range; hook restarts and retakes are common on these rolls.
- Graphics follow the Soft Blue Light HyperFrames standard. AI clip frames, if any, go to Dan as START and END pairs first.
- First review before any full render, per `.claude/skills/_shared/PRE-RENDER-APPROVAL.md`.

For the proof section, the existing egg and olive-oil campaign cards have directly relevant study results. Bagheri compared whole eggs with whites during 12 weeks of resistance training in 30 trained young men. Derouiche reported a 17.4% increase in testosterone in the olive-oil group after three weeks. [Egg study](https://pubmed.ncbi.nlm.nih.gov/33306586/) · [Olive-oil study](https://pubmed.ncbi.nlm.nih.gov/23472458/).

The 73% figure comes from 20 weeks of zinc restriction in four men. Use that result under the spoken mineral line. Use the chicken and steak art to illustrate the swap. [Zinc study](https://pubmed.ncbi.nlm.nih.gov/8875519/).

## Deliver

One native 9:16 short ad, 0:59 or less. The 16:9 and square versions come later as List 3 jobs. Covers and upload/setup are separate tasks after Dan approves the film (Codex owns setup).

## Starter prompts

**Claude: Opus 5.5, high effort.**
> AD (Great Again T short ad). Name this chat "GAT S05 AD R1". Read `Handoffs/video-editing/00-RULES.md` and `Docs/SHOOT_1113_FOOTAGE_REPORT.md`, then execute `Handoffs/video-editing/RA-32-great-again-t-s05-3-swaps-10-seconds.md`: cut "Great Again T S05: 3 Swaps, 10 Seconds" from the 11/13 green-screen shoot, rolls C1906. Use /ad-edit. Key with the approved house chroma key. Best take of every line, first-review approvals before the full render, every gate, independent audit, deliver, send me the review copy, update the queue.

**Codex: GPT-6.1 Sol, high effort.**
> AD (Great Again T short ad). Name this chat "GAT S05 AD R1". Read `Handoffs/video-editing/00-RULES.md` and `Docs/SHOOT_1113_FOOTAGE_REPORT.md`, then execute `Handoffs/video-editing/RA-32-great-again-t-s05-3-swaps-10-seconds.md`: cut "Great Again T S05: 3 Swaps, 10 Seconds" from the 11/13 green-screen shoot, rolls C1906. Use `.claude/skills/ad-edit/SKILL.md`. Key with the approved house chroma key (`.claude/skills/_shared/chroma-key/README.md`). Follow the first-review approvals before the full render. Deliver, send Dan the review copy, update `00-MASTER.md`.

---

## Round 3 review · December 7, 2026

[Round 3 review](http://127.0.0.1:10444/) · Watch **0:53.720–0:58.725**.

The M2 replaced the provisional quiz artwork with the first two real mobile quiz screens. The crop shows both questions and all answer options and leaves the count, progress bar and quiz-length hint outside the frame. The existing headline, five-second end-card timing and question transition cues are preserved. The full voice, caption file and first 1,610 decoded picture frames match Round 2.

The private review copy was checked against Round 2 and verified on Dan’s Mac with silent playback. Players start paused and ready for sound. Awaiting Dan’s review.

---

## Round 4 review · December 9, 2026

[Round 4 review](http://127.0.0.1:10445/).

- 0:23.790–0:28.996 uses the original keyed wood-kitchen camera for the recap. The close-to-wide cut at 0:26.360 falls between sentences.
- 0:32.933–0:39.439 uses moving microscope B-roll for the nutrient and mineral line (licensed library clip B0250).
- 0:39.439–0:46.780 uses the original camera with the zinc study in an upper-left overlay. The existing caption states return to the restored camera scene, and the result appears on its original cue. The returning caption carries through the end of the original spoken phrase.
- 0:53.720–0:58.725 shows the real quiz inside an iPhone frame. The two question screens, cropped length cues, headline and five-second duration carry forward from Round 3.

The M2 cut was checked against Round 3. The original audio, frame timing and caption sidecar match exactly. The unaltered shots before the closing camera segment were carried over directly. The verified M6 review opens paused and ready for sound.

The exact-file cut check flags the visible framing change at 0:26.360. It is available for Dan’s review at that timestamp.

---

## Round 5 review · December 9, 2026

[Round 5 review](http://127.0.0.1:10446/).

- 0:26.360–0:32.933 stays on a tight camera shot for the free-video passage, with the cut on the original sentence pause.
- 0:39.439–0:46.780 places a larger zinc study title, citation and result across the top above a wide shot. The card stays clear of Dan’s head and the captions.
- The original voice, caption file, frame timing, all other decoded picture, and the approved iPhone ending match Round 4.

The M2 draft was compared against Round 4. The verified M6 review opens paused and ready for sound. The close-to-tight framing change at 0:26.360 remains visible and can be reviewed there.

---

## Round 6 review · December 9, 2026

[Round 6 review](http://127.0.0.1:10447/) · Watch **0:53.720–0:58.725**.

The closing screen shows the live Great Again T sales page, with the opening of the approved sales video playing inside the phone. Dan points to the foods in the actual sales-video footage. The headline reads “Click the Button Below to Learn All the Food Swaps That Boost T” in title case. The bottom action reads “Watch The Free Video.” The embedded footage plays silently.

The first 1,610 picture frames, voice, captions and runtime match Round 5. The review page opens paused and ready for sound. The prior visible camera cut at 0:26.360 remains as reviewed.

---

## Round 7 end-screen options · December 10, 2026

[Compare A, B and C](http://127.0.0.1:10448/) for the 0:53.720–0:58.725 end-card slot. Awaiting Dan’s background choice.

- A uses a moving American flag.
- B uses a cropped, graded [Statue of Liberty sunset photograph by Elijah Lubetkin, CC0](https://commons.wikimedia.org/wiki/File:Statue_of_Liberty-New_York_City.jpg).
- C uses a vintage stars-and-stripes print.

Each 150-frame option shows the real mobile quiz moving through the same two questions in the Round 4 iPhone. The question count, progress bar and length hint remain outside the crop. The headline “Tap the button below to start the free testosterone quiz.” is white. The end-screen candidates and source layers are in the M2 RA-32 working directory under `r7/`.

All three served previews were verified against the M2 exports at phone width. They are picture-only design excerpts. The previous full cut is Round 6. Its spoken closing line, “and watch my new video,” refers to the sales video.

---

## Round 8 end-screen options · December 10, 2026

[Compare A–E](http://127.0.0.1:10449/) for the 0:53.720–0:58.725 end-card slot. Awaiting Dan’s background choice.

- A uses a faded [American flag photo by Sabalo22](https://commons.wikimedia.org/wiki/File:Us_flag_in_the_wind.jpg), CC0.
- B uses faded [footage of a real flag in the breeze by John Hill](https://www.pexels.com/video/video-of-a-waving-flag-7049943/), Pexels license. A fixed crop and color grade preserve the original flag motion.
- C uses a [night photo of the Washington Monument and its reflection by Harajuku](https://commons.wikimedia.org/wiki/File:Washington_Monument_during_night.jpg), public domain.
- D uses an [archival Independence Hall postcard by Sabold-Herb Co.](https://commons.wikimedia.org/wiki/File:Independece_hall.jpg), public domain.
- E uses a flat navy background with thin red and ivory trim.

Each export runs 150 frames and uses the exact previous white headline and Round 4 iPhone quiz motion. Two real quiz questions are shown with length cues out of the crop. The five picture-only options are in the M2 RA-32 work directory under `r8/review/`. Round 6 is the existing full cut.

---

## Round 9 flag comparison · December 10, 2026

[Compare Original B and Mirrored B](http://127.0.0.1:10450/) for the 0:53.720–0:58.725 end-card slot. Awaiting Dan’s choice.

Original B is the exact Round 8 review file. Mirrored B flips the flag footage horizontally so the stars are on the left. Both use the same grade, white headline, iPhone frame, two quiz questions and 150-frame duration. The two picture-only previews are in the M2 RA-32 work directory under `r9/review/`.

---

## Round 10 review · December 10, 2026

[Review the full cut](http://127.0.0.1:10451/) · Watch **0:53.720–0:58.725**.

Dan selected Mirrored B. The full cut uses the exact 150 approved ending frames, with the stars on the left, the white headline and both real quiz questions in the iPhone. The first 1,610 decoded picture frames, AAC packets and timing, and caption file match the Round 6 review. The spoken line leading into the ending still says “and watch my new video.” The new quiz overlay is a picture change only.

Dan finalized the exact Round 10 full cut on December 10, 2026 with “This is finalized. Proceed to setup”. Mirrored B is the [standard Great Again T end-screen design](../../.claude/skills/_shared/GRAPHICS-STANDARDS.md#great-again-t-end-screens), with the approved portrait reference and native landscape adaptation. The [paid-ad setup handoff](../handoff-20261210-ra32-gat-s05-ad-setup.md) carries the verified master and captions.

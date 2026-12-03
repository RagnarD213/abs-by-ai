AD (Great Again T short ad). Task name: `GAT S03 AD R1`.

# RA-30: Great Again T S03: Less Of This Meat, More Of This Meat

**[Full R1 review](http://127.0.0.1:10142/), December 2, 2026.** Dan approved the 41.31-second, 1080×1920 cut on December 2, 2026. The exact master is finalized in the Edit Queue. The white kitchen, Matched colour, Full voice and approved food, study, comparison and closing arrow graphics are in the review copy. [Opening comparison](http://127.0.0.1:10140/), [body graphics review](http://127.0.0.1:10141/).

## Read first

`00-RULES.md`, `.claude/skills/_shared/VIDEO-RULES.md`, and the shoot report `Docs/SHOOT_1113_FOOTAGE_REPORT.md` (format, orientation, camera clock, full roll map).
Script: script S03 in Great Again T Ad Outlines (23 ads), Google Doc `1i_8S6ZkMDMdh17jSYe7K4JJmPNaXwnR-tGXhXhkZYU0`. The filmed wording wins where Dan departed from the script.

## Sources

Working copies: `/Volumes/Extreme/11:13 dan rose fitness shoot - green screen/`. Verified second copy: `/Volumes/Expansion/Abs By AI Raw Footage/11:13 dan rose fitness shoot - green screen/`. Never modify the originals.
Times are minutes:seconds into each roll from an audio pass: close, not frame-accurate. Read each roll's `.roll.json` sidecar (word timings, mic pick) before cutting; run `pick_lav.py` if a sidecar is missing.

| roll | range | notes |
|---|---|---|
| `C1906` | 5:25-7:47 |  |

Orientation: **portrait (stored 3840x2160 with rotation -90; decode to 2160x3840, add no transpose)**. Sony FX30, 29.97p, S-Cinetone / Rec.709 (grade as Rec.709, no log LUT). One stereo LPCM audio stream.

## Build

- Green screen: key with the approved house key (`.claude/skills/_shared/chroma-key/README.md`), calibrated to these rolls.
- Pick the best take of every line across all takes listed above. Watch the whole range; hook restarts and retakes are common on these rolls.
- Graphics follow the Soft Blue Light HyperFrames standard. AI clip frames, if any, go to Dan as START and END pairs first.
- First review before any full render, per `.claude/skills/_shared/PRE-RENDER-APPROVAL.md`.

## Deliver

One native 9:16 short ad, 0:59 or less. The 16:9 and square versions come later as List 3 jobs. Covers and upload/setup are separate tasks after Dan approves the film (Codex owns setup).

## First-review preparation

- Start with the first complete hook near 5:46. It points clearly left, then right, while staying close to camera. The second take looks higher and adds an extra “eat.” The remaining takes have weaker pointing for this comparison.
- Reuse the approved campaign food artwork. Reveal the chicken breast on “less of this meat” at screen left and the steak on “more of this meat” at screen right. The opening preview changes only the background between the RA-20 white kitchen and the VSL wood kitchen.
- The sidecar identifies the left lav. The provisional spoken cut runs about 41 seconds, pending exact cut checks. The clean explanation near 6:15 leads into the study pickup near 6:42. Use one “Now, here’s what most guys never figure out” read, one permission line and a complete closing pickup.
- Identify the proof card as Prasad et al., *Nutrition* (1996), with 20 weeks of zinc restriction in four young men. The study reports the group mean moving from 39.9 to 10.6 nmol/L. Use that context for the 73% result. [Source](https://pubmed.ncbi.nlm.nih.gov/8875519/)

| Beat | Provisional C1906 range | Notes |
|---|---|---|
| Opening | 346.20–351.44 s | The two gestures land near 349.35 and 351.13 s. |
| Why zinc matters | 375.28–380.06 s | Keep “Here’s why” and the complete zinc line. |
| Study and zinc comparison | 401.72–415.78 s | Use the clean study pickup and continuous sirloin comparison. |
| Food swap | 419.00–428.66 s | Use the second “Now” and the first complete permission line. Check the retake at 429.80 s for delivery and the join. |
| Free video and closing invitation | 458.22–465.64 s | Start with the last complete pickup. Compare its downward point with the previous pickup near 450.32 s. |

## Opening review receipt

The two 1080×1920 views use 157 matching camera frames starting at C1906 frame 10376. They share the approved house key, grade, captions, food overlay and encoded narration. The food reveals land at 2.20 and 4.22 seconds. The overlay clears the presenter’s face and hair throughout. The page includes three colour treatments and four level-matched voice options. White, Matched and Full are recommended.

Benchmarked against the approved S01 master from the same roll. The independent audit cleared the preview. All served files match the checked versions, and the M6 browser verified muted playback and seeking before leaving the page paused with sound ready. Voice was checked by decoding and measurement. The M2 has the recipe and receipts under `/Users/danielrose/Projects/_edit_work/RA-30/r1`.

## Body graphics and dialogue review

- Keep the approved opening and the Full voice settings. The body uses one complete read of every line. The four edit joins land between phrases, including the cut past the repeated “Now.”
- The study graphic runs at 0:10–0:19.1, the equal-weight zinc comparison at 0:19.1–0:24.2, and the closing arrows at 0:38.9–0:41.3. The page pairs each proof with that part of the narration.
- The four 1080×1920 proofs were checked against finalized S01 from the same roll. The independent audit cleared them for graphics approval. The 41.3-second audio measured −14.3 LUFS and −1.9 dBTP. Two numerical background-level flags remain at 0:10 and 0:24.2, with no interrupted words or measurable edit click. No audible listening was performed.
- The working edit moved to `/Volumes/Extreme/_edit_work/RA-30` on the same M2. The old copy and original review link remain available. The destination was verified by hashes and a local test render. The current plan, approval record and checks live under `r1/body/`.

## Full R1 review receipt

Dan approved the body graphics on December 2. The final cut uses five C1906 segments and all 1,238 source-timed output frames. The white kitchen and Matched colour are carried through with the house key. The captions were aligned to the decoded speech, including two onset adjustments in the approved opening.

- The study starts at 0:09.78 and leads into the sirloin comparison through 0:26.96. The approved opening steak graphic returns at 0:31.63–0:34.63, over the cut into the invitation. The closing crop widens slightly before the downward point to keep both forearms visible.
- The exact film passed the delivery checks and an independent picture audit. The review covered 24 watch images, all 11 boundaries and 30 compliance frames. The 24 caption phrases cleared the graphics by at least 36 pixels and the audio checks detected no click at any of the four joins.
- The selected Full voice matches the audition mix sample for sample. It measured −14.3 LUFS and −1.9 dBTP. The generic comparison kept two flags for room decay (88 ms against an 80 ms target) and spectral variation (0.080 against approximately 0.079). The exact-mix check passed. Audio checks were silent. The review page includes the voice comparison.
- The exact review file SHA-256 is `85211ebc5b8144487bcb8603c730438f935279548016c4bd91e9100d7e2812ed`. The mirrored review was checked on Dan’s Mac. Both players were left paused with sound ready. The build and verification files are on the M2 under `/Volumes/Extreme/_edit_work/RA-30/r1/full`.

## Paid ad setup

Dan asked Codex to set up S03 in this chat. The approved master and captions were filed under `Codex Ad Videos/Less Of This Meat, More Of This Meat - RA-30` and verified byte for byte against the private Drive backup. [Private approved master](https://drive.google.com/file/d/1E8uMCVu1CC3nQL-FD_9m7XYpdyZPhxMg/view)

The YouTube description and ad copy are drafted. The tracked Great Again T destination loads over HTTPS and preserves its ad tracking values. The live account has no Great Again T Demand Gen campaign. Dan declined the eight first-round thumbnails and requested five with the same pointing pose. Round 2 shows his right hand on the viewer’s left pointing up at an appetizing steak and his left hand on the viewer’s right pointing down at dry chicken breast. Both labels use Dan’s exact wording. The unlisted YouTube upload follows his pick. [Round 2 thumbnail review](http://127.0.0.1:10144/) · [Previous thumbnail review](http://127.0.0.1:10143/)

Dan chose Round 2 X4 as the base and requested five variations with new backgrounds, a shirtless upper-body portrait, subtle late-40s aging, salt-and-pepper hair, and no glasses. Round 3 keeps the X4 pointing pose, foods and wording. The thumbnail awaits Dan’s pick before the unlisted upload. [Round 3 thumbnail review](http://127.0.0.1:10145/)

Dan chose Round 3 X2 as the base. Round 4 has two versions with slightly more open eyes, a lightly browned chicken breast placed lower right, and the chicken caption lower left so the abs stay visible. X1 is glasses-free and X2 has glasses. The unlisted upload awaits Dan’s choice. [Round 4 thumbnail review](http://127.0.0.1:10146/)

Dan picked Round 4 X2 with glasses. The final lettering uses “Eat this meat!” larger at upper right and “Don't eat that meat!” larger at lower left, with arrows to the meats. The exact 41.31-second approved cut is uploaded unlisted. The revised thumbnail was set and checked on YouTube. The Google Ads draft is ready. Placement awaits account and budget approval for a Great Again T campaign. [Unlisted S03](https://youtu.be/vyCCjwZgyB4) · [Setup receipt](../../Docs/RA30_GAT_S03_AD_SETUP_RECEIPT_20261202.md)

## Starter prompts

**Claude: Opus 5.5, high effort.**
> AD (Great Again T short ad). Name this chat "GAT S03 AD R1". Read `Handoffs/video-editing/00-RULES.md` and `Docs/SHOOT_1113_FOOTAGE_REPORT.md`, then execute `Handoffs/video-editing/RA-30-great-again-t-s03-less-of-this-meat-more-of-this-meat.md`: cut "Great Again T S03: Less Of This Meat, More Of This Meat" from the 11/13 green-screen shoot, rolls C1906. Use /ad-edit. Key with the approved house chroma key. Best take of every line, first-review approvals before the full render, every gate, independent audit, deliver, send me the review copy, update the queue.

**Codex: GPT-6.1 Sol, high effort.**
> AD (Great Again T short ad). Name this chat "GAT S03 AD R1". Read `Handoffs/video-editing/00-RULES.md` and `Docs/SHOOT_1113_FOOTAGE_REPORT.md`, then execute `Handoffs/video-editing/RA-30-great-again-t-s03-less-of-this-meat-more-of-this-meat.md`: cut "Great Again T S03: Less Of This Meat, More Of This Meat" from the 11/13 green-screen shoot, rolls C1906. Use `.claude/skills/ad-edit/SKILL.md`. Key with the approved house chroma key (`.claude/skills/_shared/chroma-key/README.md`). Follow the first-review approvals before the full render. Deliver, send Dan the review copy, update `00-MASTER.md`.

CONTENT (LFC). Task name: `I'm 41. If I LFC R1`.

# RO-40: I'm 41. If I Were 25 Again, This Is Exactly How I'd Get In Shape.

**Filmed source ready for editing.** Registered 2026-11-14 from the 11/13 shoot. Not edited, rendered, approved, uploaded or scheduled.

## Read first

`00-RULES.md`, `.claude/skills/_shared/VIDEO-RULES.md`, and the shoot report `Docs/SHOOT_1113_FOOTAGE_REPORT.md` (format, orientation, camera clock, full roll map).
Script: script A15 in Next Shoot Filming Scripts, Google Doc `1y9hR6wV0Sj7PEVZbfL6bsV_WTD48W8N8RjUfW6bwcI4`. The filmed wording wins where Dan departed from the script.

## Sources

Working copies: `/Volumes/Extreme/11:13 dan rose fitness shoot - green screen/`. Verified second copy: `/Volumes/Expansion/Abs By AI Raw Footage/11:13 dan rose fitness shoot - green screen/`. Never modify the originals.
Times are minutes:seconds into each roll from an audio pass: close, not frame-accurate. Read each roll's `.roll.json` sidecar (word timings, mic pick) before cutting; run `pick_lav.py` if a sidecar is missing.

| roll | range | notes |
|---|---|---|
| `C1914` | 7:10-12:28 | first half, hook restarts, cut off mid-take |
| `C1915` | 0:19-3:55 | pickup that finishes the video (second card) |

Orientation: **landscape 3840x2160**. Sony FX30, 29.97p, S-Cinetone / Rec.709 (grade as Rec.709, no log LUT). One stereo LPCM audio stream.

## Build

- Green screen: key with the approved house key (`.claude/skills/_shared/chroma-key/README.md`), calibrated to these rolls.
- Pick the best take of every line across all takes listed above. Watch the whole range; hook restarts and retakes are common on these rolls.
- Graphics follow the Soft Blue Light HyperFrames standard. AI clip frames, if any, go to Dan as START and END pairs first.
- First review before any full render, per `.claude/skills/_shared/PRE-RENDER-APPROVAL.md`.

## Deliver

One 16:9 long-form. Shorts are cut from it later (List 2), nothing else. Covers and upload/setup are separate tasks after Dan approves the film (Codex owns setup).

## Pre-made AI clips (Dan selected 2026-11-15, Flow-credits batch 4: existing library clips)

- **A0243**: plays under "Train 15 minutes every morning, every day / do it in the morning". AI you in bed before dawn opens his eyes and taps the glowing 5:30 alarm, calm (4.9 s, 16:9). `clip_library.py show A0243`. Label it AI-generated on the picture.
- **A0173**: plays under "I eat less junk, and I do less late night eating". Night kitchen: a man pulls a pizza box loaded with ice cream and cake out of the fridge, spoon in mouth (16:9; use about 1.6 to 5.4 s of the take). Also used in RO-08. `clip_library.py show A0173`. Label it AI-generated on the picture.
- **A0144**: plays under "If you're not weighing yourself, you don't know if what you're doing is working". A shirtless man on a bathroom scale looks down and puts his hand to his forehead (4.0 s, 16:9). Also used in RO-10. `clip_library.py show A0144`. Label it AI-generated on the picture.

## Pre-made AI clips (Dan approved 2026-11-15, Flow-credits batch 4: new clips)

- **A0273** (Learning To Love It): plays under "After a few months I actually started to ENJOY eating like this.". Forcing down a huge plate turns into enjoying it. (7.8 s, 16:9, silent; full usable length, trim in context). `clip_library.py show A0273`. Label it AI-generated on the picture.
- **A0274** (Can't Look): plays under "Trying to get abs without weighing yourself daily is like trying to get rich while never looking at your bank account.". He can't bring himself to look at the scale, then peeks. (5.3 s, 16:9, silent; full usable length, trim in context). `clip_library.py show A0274`. Label it AI-generated on the picture.

## December 2 first-review decisions

Dan reviewed the first opening and chose Balanced picture and Voice C (reference-fitted lav with the bass lift). Keep those settings through the revisions. R1 remains available at http://127.0.0.1:10240/.

- Open with moving shirtless footage side by side. Label the older footage “Six Pack Shortcuts” and the current footage “Age 41.” Compare the 2011 three-minute home abs workout, the original M-100s, and the 2010 deadlift against the real poolside shoulder press and other shirtless takes.
- At 0:04.19 put “The five things I do differently” on the left third. Blur the actual five rows. Reveal them as the corresponding sections begin, with all five readable at step five. The filmed points are get lean first, start with machines and cables, train 15 minutes every morning, fix your drinks and snacks, and weigh yourself every morning.
- At 0:27.2 put two illustrated examples behind the presenter through the four-pack and ripped-six-pack lines. At left use a slightly defined torso, red X and “Don't Bulk.” At right use a clearly ripped torso, green check and “Bulk.”
- At 0:44 show a moderately overweight younger Dan, shirtless, digging into a mountain of bulking food, including ground beef and mashed potatoes. The next review needs the start and end frames for approval before motion. Label generated motion “Dramatization - AI Generated Animation” throughout.
- Separate the existing before and after stills by at least three full seconds of live presenter and label each “Real Photo of Me.” The opening comparison uses two real moving clips.

### Source comparison

I checked the archived excerpts and sampled 13 videos in the early-channel speaking inventory. The best matched front view is the [2011 three-minute home abs workout](https://www.youtube.com/watch?v=GJHDRlepMTM). Dan is shirtless on the left. Use the relaxed, hands-on-hips passage with his head and waist together. The [M-100s video](https://www.youtube.com/watch?v=bkD9LwDBWW0) has stronger ab separation, especially its smiling finish. The [2010 deadlift](https://www.youtube.com/watch?v=-UJHNZHbhiw&t=275s) has a usable shirtless Dan but more foreshortening and a spotter crossing the shot. The 2011 outdoor response is framed too close to compare torsos in the sampled images. The other interview excerpts generally showed clothing.

I compared 38 current catalog clips, including presses, curls, lat spread, posing, vacuums and outdoor workouts. Use B0449, the real seated poolside dumbbell press from C1675, for the current half. The front-facing press keeps his abs and shoulders visible during the rep. B0429, hands on hips, and B0450, lateral raises, are alternatives. For the two teaching cards use separate real stock sources B0087 (slight definition) and B0089 (deep definition). Crop to the individual torsos, match their scale and keep the labels visible on a phone.

## Round 2 delivered for approval

[Revised opening and four chapter previews](http://127.0.0.1:10241/). Dan approved Balanced color and Voice C fitted with bass lift in R1. R2 awaits Dan’s review. The 62.03-second opening uses the shirtless three-minute Six Pack Shortcuts workout and B0449, the real seated shoulder press. The five-habit board returns at each section. At 0:27 the two torso cards sit behind Dan. The before and after stills each read “Real Photo of Me” and are separated by 3.57 seconds of moving presenter.

The proposed food scene spans 0:43.28–0:51.25. Start and end frames were made with a young-Dan reference in Flow and reframed using the Codex subscription. The preview holds them under the actual narration. Dan must approve them before animation, then review the motion before the full render. No AI video was generated this round. No full-length master was rendered or published.

The opening and four 1080p chapter clips passed independent inspection. The opening WATCH logged 37 images, 17 boundaries and zero open defects. Voice matched C. The scale, toes and readout remain clear of the disclosure in the fifth preview. Browser playback and seeking were checked silently on the M6, both players were left paused and sound-ready, and the owner notification was sent. Opening SHA-256 is `e1d65afc59505245f428002bfb6e1f91b5d69176fe22214c7c8311edb6e6f8c1`. The matching MP4 and SRT were placed in Videos to Review. M2 work and QA are in `/Volumes/Extreme/_edit_work/RO-40/r2`.

## Starter prompts

**Claude: Opus 5.5, high effort.**
> CONTENT (LFC). Name this chat "I'm 41. If I LFC R1". Read `Handoffs/video-editing/00-RULES.md` and `Docs/SHOOT_1113_FOOTAGE_REPORT.md`, then execute `Handoffs/video-editing/RO-40-im-41-if-i-were-25-again-this-is-exactly-how-id-get-in-shape.md`: cut "I'm 41. If I Were 25 Again, This Is Exactly How I'd Get In Shape." from the 11/13 green-screen shoot, rolls C1914 + C1915. Use /longform-edit (long-form green-screen standard: `.claude/skills/longform-edit/reference/longform-greenscreen-standard/README.md`). Key with the approved house chroma key. Best take of every line, first-review approvals before the full render, every gate, independent audit, deliver, send me the review copy, update the queue.

**Codex: GPT-6.1 Sol, high effort.**
> CONTENT (LFC). Name this chat "I'm 41. If I LFC R1". Read `Handoffs/video-editing/00-RULES.md` and `Docs/SHOOT_1113_FOOTAGE_REPORT.md`, then execute `Handoffs/video-editing/RO-40-im-41-if-i-were-25-again-this-is-exactly-how-id-get-in-shape.md`: cut "I'm 41. If I Were 25 Again, This Is Exactly How I'd Get In Shape." from the 11/13 green-screen shoot, rolls C1914 + C1915. Use `$long-form-content-edit` with the long-form green-screen standard (`.claude/skills/longform-edit/reference/longform-greenscreen-standard/README.md`). Key with the approved house chroma key (`.claude/skills/_shared/chroma-key/README.md`). Follow the first-review approvals before the full render. Deliver, send Dan the review copy, update `00-MASTER.md`.

## Round 3 opening review, December 2

[Play the 62-second opening and four later list reveals](http://127.0.0.1:10242/). Balanced color and Voice C fitted with bass lift carry forward. Dan’s opening, graphics and eating-scene decisions are pending.

| Film time | Revised picture |
|---|---|
| 0:00–0:04 | Full-screen comparison labeled “me in my 20s” and “Me at 41”. Younger Dan stands relaxed 17.50–21.70 seconds into the full original M-100s upload, before the workout. The right side is the real seated dumbbell press, B0449. |
| 0:04–0:09 | “The five things I would have done differently” with all five habits blurred and one moving highlight. The same title and accent return on all five reveals. |
| 0:11–0:22 | Two separate house three-photo cards from RO-32. The real before trio and studio after trio each carry “Real Photos of Me”. 3.57 seconds of live presenter separate them. |
| 0:27–0:35 | The red example is retained. The green card uses the flexed competitor at 0:44 in B0189. Dan’s arm passes in front of the photo. |
| 0:43–0:51 | Two proposed frames show younger Dan wearing his dark rectangular glasses and smiling as he scoops and takes a bite. Dan reviews these endpoints before animation and the motion before a full render. |

The exact 1080p opening and four narrated contexts passed independent visual inspection. The locked opening is `b9ce00db150ee6ade94ad12e27bd809bce0c62c4bce9d9a10d930e14f7601773`. This round generated still images only. No paid generation or full-film export.

## Round 4 meal motion review

December 3. Dan approved the R3 opening shots, graphics, and both meal frames. The [62-second narrated opening](http://127.0.0.1:10243/) uses “Me In My 20s” and “Me At 41” over the approved moving shots at 0:00–0:04. The single new decision is the eating motion at 0:43.28–0:51.25. The full-film render follows Dan’s motion approval.

Two Veo 3.1 Fast takes were generated in Flow using 20 subscription credits total and $0 in paid API charges. Both full originals were archived on M2 and Drive with matching SHA-256 values under G-6fbbc1f25bb50d66 and G-60b6b5ca9dc9ff13. The edit uses the second take from native frames 0 through 166 at 87.26% playback speed, ending on the approved smiling bite. The late repeated motion is excluded. Permanent keeper registration awaits Dan’s approval. The original R3 Voice C fitted with bass lift and subtitle sidecar match byte for byte.

The two graphics and meal cut were verified on the actual 1920×1080 export. The independent check covered all 17 transitions and all 239 rendered meal frames. The disclosure stays visible throughout. Exact edit SHA-256 is `1bd37be973d0b49fc004b7d45637aeb997441f2ffad913b170442b707872f1b8`. The review MP4 and SRT are also in Videos to Review on Expansion. The independent report and the frame, voice, archive and browser receipts are in the R4 edit folder.

The delivery check passed 38 rows and flagged five lower-third samples as possible burned captions. All 36 sampled bands were visually checked on the outgoing copy. The scene contains the required disclosures and food highlights, and the spoken captions are in the SRT. The automatic flag and the visual finding are retained in the R4 QA folder.

## Round 5 smile and bite review

December 3. [Review the narrated opening](http://127.0.0.1:10245/). Watch **0:43–0:47**. Younger Dan smiles over the food, scoops and opens his mouth once for the bite. At 0:46.28 the live presenter returns on “And that habit.” Dan’s decision on this revised motion is the remaining approval before the full-film render.

The cut uses archived Flow take G-60b6b5ca9dc9ff13, native frames 0–49 for the wide smile and 152–166 for the tighter bite. A first internal pass still contained a brief mouth movement. The final pass starts the close-up with his lips settled. All 90 frames were matched to the source and checked for the required disclosure. The original Voice C narration and 19-cue SRT are identical to R4. This revision used no new generations or paid services.

The independent review checked 17 transitions, the return to camera and all four source-sync windows. The 39 delivery checks passed. The review copy and matching subtitle file are in Videos to Review on Expansion. Opening SHA-256 is `13d23c311500ff01db10e2bc52828b653d74671558999fedebd75b759f5161c9`. The independent review, delivery check and owner playback receipts are in the r5b QA folder.

## Round 6 approved full edit

December 3. Dan watched the R5 smile and bite and said “Looks good. Proceed with the edit.” All first-review decisions and the generated motion are approved. Finish the full film on M2 using the existing long-form content edit workflow. Deliver the checked full-length review copy and matching subtitles, the review link in chat, the M6 review notification, and the updated master list. Stop for Dan’s review of the full film. No publishing or paid generation.

Use the job on /Volumes/Extreme/_edit_work/RO-40 and its existing C1914 + C1915 narration, takes, words and cut map in r1. The full selected timeline runs about 6:19. Preserve the exact approved R5 opening picture from r5b/publish/media/opening.mp4 (SHA-256 13d23c311500ff01db10e2bc52828b653d74671558999fedebd75b759f5161c9). Match the smooth join to the rest of the film and the original continuous narration. r1/audio/selected-voice.json identifies the full approved Voice C as recommended-v4.wav. Apply Balanced color and the calibrated house key from the previous rounds. Reuse verified source spans and flat components, preserving the first-minute proof, presenter break and food disclosure. Preserve the R3 five-habit graphics and later approved reveals, existing full-resolution demonstrations and all approved contextual inserts. Check every insert against the adjacent narration and picture. Read all later-round sections of this brief before using the original asset plan.

Preserve fresh M2 storage with short independently verified key chunks, losslessly pack clean output and reuse the approved caches. Expansion has ample room for working and delivery media. Reconcile the two existing Flow originals and register the newly approved clean keeper span(s) on M2 with the clip-library workflow, preserving the rejected part and both complete originals. See r4/qa/source-reconciliation.json, r5b/qa/source-reconciliation.json and the native-frame review for the selected source. No new generation is required. Inspect the actual full export and subtitles, including all five reveals, every cut back to camera, source-mouth sync, and the ending. Obtain independent exact-file review, benchmark against the approved master in r1/qa/reference.json and run the shared delivery checks. Follow the current project instructions for silent checks and hand the owner a paused, sound-ready player. Use a fresh managed review URL on M2, verify its mirror on M6, copy the MP4/SRT to Videos to Review, and update this job, 00-MASTER.md and the edit queue. Use the installed Codex executor. Do not use Google subscription CLIs, paid APIs, or publish the film.

Both Macs acknowledged the full-film request under `chat-RO-40-R6` with Codex assigned to M2. The approved opening remains available [here](http://127.0.0.1:10245/).

## Round 6 full-film review copy

December 4. [Play the full 6:19 film](http://127.0.0.1:10246/). The M2 session started December 3 at 5:29 p.m. Central and finished the full MP4 at 8:49 p.m. The original review address conflicted with an older cached page. The replacement on M6 serves the verified 1080p MP4 and matching SRT. Its SHA-256 is `058d54bc2509dafd718ad4276879c549461c6612981367eb9171e56e44f42aa4`. The editor checked the film. Independent review is pending the recorded quality disposition for Voice C, the meal disclosure at 0:45.65–0:46.28 and eight wider presenter holds. Visual inspection identified the 13 subtitle-detector flags as picture elements.

## Round 7 full-film revisions on M6

December 4. Dan requested the edit move to M6. The M6 started the Round 7 editor at 12:44 p.m. Central. The verified local working folder is `/Volumes/SSK SSD/_edit_work/RO-40`. The file manifest, source readback and transfer smoke test are in `r7/checkpoint.json`. The M6 and its render queue both resolve to this folder. The [previous full-film review](http://127.0.0.1:10246/) stays available.

The immutable job `chat-RO-40-R7` carries the full revision brief. It calls for matching squat/deadlift X marks, new machine and cable sequences and distinct poolside workouts, cuts to the two spoken restarts, Dan eating well, believable electrolyte powder, the left/right food comparison, improved backgrounds and an overall visual pass. Check the complete revised export and matching subtitles before review.

## Round 7 approved completion on M2

December 5. Dan approved reframing the smiling meal shot and adjusting fitted Voice C while retaining the bass lift. He moved R7 to M2 for completion. All 127 checkpoint files matched by SHA-256 and a test render decoded on the M2. Both the licensed barbell back squat and existing deadlift footage are staged. The M2 queue accepted the complete revision, including an illustrated red X on each lift, both spoken corrections and all other timestamped changes. The production brief is at `/Volumes/Extreme/_edit_work/RO-40/r7/R7-M2-approved-continuation.md` on the M2. The queue receipt is `chat-RO-40-R8`. The film and review page are R7. The earlier decision page plays the R6 reference. Deliver only after checking the new export.

M2 editing started at 9:03 a.m. Central on December 5.

## Full R7 review copy from M2

December 5. [Watch the revised 6:15 film](http://127.0.0.1:10580/). The full 1080p export was checked from first frame to last. Each lift has its own illustrated red X at 1:32–1:34. The photo wall is gone at 1:45. The signed-off meal reframe, fitted Voice C with bass lift, both dialogue repairs, food swaps and fresh workout footage are in this copy. Independent review cleared this copy for Dan to watch. At 0:11, the standing and deckchair photos retain their genuine source edges. At 3:59–4:05, the image of the electrolyte packet is accompanied by an illustrative powder pour. Dan's final review is pending. The video SHA-256 is `bad63a10345f69e3e31e7acab520a2fe9e453414e0031eb15573862951abce21`.

## R8 background selection and revised scenes on M2

December 6. [Review the five backgrounds and three revisions](http://127.0.0.1:10648/). Dan requested three clear gym choices and two other settings before applying one throughout the presenter footage, including the closing. A is the daylight machine gym, B the industrial gym, C the free-weight room, D the walnut studio and E the pool terrace. The same final line uses the existing house key and bass-lifted Voice C. Updated scenes show a steadier cable curl at 2:13, poolside lunges before the handle push-ups at 2:29, and chips, trail mix and dried fruit on the left of the 4:11 snack comparison. Eggs and sardines stay on the right. The full cut awaits the background choice. M2 working folder is /Volumes/Extreme/_edit_work/RO-40/r8. Carry the existing 1:50 hand reset and 3:04 framing checks into the new presenter pass.

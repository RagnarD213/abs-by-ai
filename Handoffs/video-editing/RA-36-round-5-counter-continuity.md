AD
# All American Greens L01: Top 3 Superfoods That Detox Your Body | Round 5

Dan starts this round in Codex on M6, GPT-6.3 Astra, High effort. Name the chat “AAG L01 R5 Top 3 Superfoods”. Work on the existing M2 job RA-36. Revise, render and check the entire 16:9 ad, then deliver one new private review link in that chat. Dan reviewed Round 4 and requested changes on December 21, 2026. He has not approved the film.

## Dan's direction

> At 20 seconds the counter gets way higher than it was in the beginning. We need to keep the counter at one consistent height so in that tight shot it shouldn't be visible

> At around 46, 47 seconds, the two in the broccoli sprouts are vibrating. Fix that

> Here's another instance of the counter visibly changing height at 1:01 when we change shots. The counter stays the same height but it needs to not be the same height in different shots. From the viewer's point of view it makes it look like the counter is at different heights in every shot

> Same vibrating issue on the 2 on the broccoli sprouts at 154. Fix that Very slight amount of pause at 3:12. You can trim out

> I want you to look through the entire video for the two main issues:
>
> 1. Just make sure the counter doesn't change heights throughout the video. It shouldn't be visible in the very tight shot or, if it's a medium shot, then only the top should be visible. Make sure that, from the viewer's point of view, the counter doesn't appear to change heights.
> 2. AI artifacts at vibrating 2 on the broccoli sprouts. I want you to double-check all the AI clips a little more closely. Just make sure there are no AI artifacts like that vibrating too.

## Start from the exact reviewed film

- [Round 4 private reference](http://127.0.0.1:13648/). M2 job root `/Volumes/Extreme/_edit_work/RA-36`. Use `r4-film/review/superfoods.mp4`, SHA-256 `efae32decf630e99641dc85bd515584324dbcf98e011c6eb74d27d6278fc0cb8`. 7,109 frames, 237.204 s, 1920×1080, 30000/1001, Rec.709. Use this hash and the current recipe, not earlier internal candidates. All timecodes below refer to this file. Frame numbers are zero-based with the end excluded.
- On M6 open `/Users/danrrose/.absbyai-editroute/ra36/round5-feedback-20261221/`. Check `SHA256SUMS`. Dan’s three original screenshots are `dan-0020.png`, `dan-0047.png`, `dan-0101.png`. Use only the video panes as visual references. Keep the screenshots private and out of reviewer uploads. `round4-shot-map.jpg` samples each section, `insert-checks.jpg` samples the motion, `shot-checklist.csv` covers all 7,109 frames, `number-2-track.csv` measures the green digit on each of the three inserts. Copy the checklist into R5 for the new checks.
- Read the current project and shared video rules, ad editing skill, pre-render checks, review budget and standing silent-check authorization. Inspect Git and coordination. From M6 run `python3 .claude/skills/_shared/editroute/resume.py check RA-36`, then `editroute.py pick RA-36 --kind AD --round 5` from its shared folder. Verify M2 ownership, drives, space, raw C1996.MP4 and channel 0 lav narration, holds and workers. Acquire the M2 editcap slot for this new chat and use renderq. If queued, verify the wait and stay attached through delivery. Use the established M6 resume route for M2 commands.
- Work in a new sibling `r5/`. Keep previous rounds, reports and links intact. Inspect `r4-film/{CHECKPOINT.md,DECISION.md,recipe/,plan/,proof/join-record.json}`. Adapt paths and imports in copies before any writes. The R4 scripts change working directories, use absolute frame boundaries and skip existing parts. Preserve approved intermediates with their hashes. Rebuild every affected part, including caption boundaries across cuts. Use the original timeline for source lookups and a separate updated output timeline for the pause trim.

## 1. Keep one physical counter across every camera cut

Keep option 4, 135 px lower, as the **wide** reference. The rear edge is at y=959 in the settled 1080p wide. Keep approved option 1 with two loose sprouts together and one to their left, four wheatgrass clippings to the right of 3 and all powder inside 1. Keep lighting, perspective, scale, contact shadows, real presenter framing and White Kitchen. No new height comparison.

- R4 `recipe/setfilm.py` in `layer()` enlarges the set and then pins its front row to the bottom with `j=round(1056-455*z)`. This raises it against Dan. Project the entire anchored wide set, including dishes, cards, shadows and loose pieces, through the same camera crop as the presenter. Clip to the viewport. Never reposition individual props to rescue visibility.
- Verify the actual crop for each path. In `r3/recipe/base.py`, wide/medium/tight boxes in 3840×2160 coordinates are (0,0,3840,2160), (272,8,3296,1854), (496,12,2848,1602). For matching 1080p layers those medium and tight crops start at (136,4) and (248,6). The wide rear edge then projects to about y=1113 and y=1285, below frame. Check underlying plates for old counter pixels, incomplete torsos, missing hands or baked edges. Rebuild from clean keyed footage where necessary.
- **Tight** at 0:16.58–0:20.69, 0:31.30–0:34.60, 0:51.92–0:53.39, 2:45.63–2:47.93 and 3:43.76–3:47.19. No countertop, towels, dishes, food or numbers in these presenter crops.
- **Medium** at 0:05.67, 1:01.16, 1:17.54, 2:00.82, 2:14.40, 2:29.48, 2:37.49, 2:56.01, 3:08.79, 3:18.30 and 3:32.61. At most the natural tops of objects can peek in. No full dishes, labels or visible counter surface. Check both three- and five-dish scenes. The opening uses a separate `r4-lower/recipe/quad.py` path via `samples()/wide4()`. Also inspect `plated()`, `bridge()` and later keyed shots. Preserve the deliberate title tilt, actual food close-ups and phone footage.
- Compare each cut in motion with neighboring wides. Check counter height relative to the presenter, especially through gestures, during the first title return, and after graphics. Verify all 58 checklist intervals on the final file, including those split for inserts.

## 2. Repair the vibrating 2 and inspect every AI clip

- The two reported uses share the same 35-frame motion. **0:46.35–0:47.51** [1389,1424) calls `setfilm.sprouts()`. **1:53.35–1:54.51** [3397,3432) comes through `bridge() → q.at()` and `r3/scatter/recipe/movie.py`. Both use `readins(2,n+16)` with the local insert index and the sprout track. Changing just one path leaves the other broken. Also check **2:19.54–2:21.61** [4182,4244), a separate camera move based on `sprouts(22)`, all wide returns and nested footage.
- The first two uses show the same holds followed by digit jumps of up to about 2.5 pixels vertically in one frame. Measure the digit against the corners of the card, the dish and camera movement to distinguish rigid travel from wobble. Use one clean rigid number and card with consistent perspective, softness and shadow. If the whole source jitters, rebuild the close-up with a stable clean plate and a single smooth camera move shared by the food, card and loose pieces. Preserve natural motion. No doubled edges, pulsing focus, floating labels, morphing sprouts or frozen holds.
- Inspect every AI-derived shot and reuse at native resolution in motion and frame by frame. Include all towel lifts, all ingredient details, other digits, hands, cloth, loose greens, glass, face, food, reflections, mattes and nested screen inserts. Check optical interpolation between source frames. Address any visible defects, including the brief pale edge on the first towel near 0:08.4. Check the faint rectangular phone shadow at 2:31–2:37. Keep the approved sip and smile timed to the recipe and inspect the real phone pan. Follow the current disclosure rule and retain real-photo credits. Keep evidence before and after repair for each occurrence.

## 3. Trim the slight pause near 3:12

R4 cuts from S15 to S16 at frame 5734, about 3:11.32, between “were behind me” and “Instead of resigning myself”. The isolated voice is quiet around 3:10.90–3:11.80. Check it by ear silently through the audio tool. Remove just enough dead air at that join for a natural cadence. Preserve the end of “me”, the initial sound of “Instead”, every spoken word and natural breaths. Trim synchronized picture and voice at the existing cut, keep the music continuous, retime all downstream captions, cues, photos and chapters. Avoid double-processing voice E. Verify the exact time removed, sync, smooth joins, final word and music fade.

## Deliver only after checking the new file

Preserve all unaffected choices, including the study cards, both invitations, genuine channel footage without sidebar thumbnails, the three-to-five dish reveal with 4 and 5 covered, before/after spacing with at least three seconds of live presenter, green and gold graphics and the full 300-frame waving flag with the real presentation opening in the phone. Keep at least the established technical quality, about −14 LUFS and true peak at or below −1 dBTP.

Watch the complete new export at normal speed with sound through silent tools. Recheck every cut and every AI shot at native size, slow and frame-stepped, against the reference. Use the checklist and local movement measurements in addition to independent Astra and Neon picture and sound checks on the exact new export. R4 reviewers missed the height and vibration problems. Keep prior reports, answer new findings and recheck fixes. For the Claude pass use private Duet only with verified sufficient promotional credit and paid Usage Credits OFF before and after. If unavailable, record pending and continue. No Opus, Fable, paid credits or alternate route. No foreground UI, mouse takeover or system volume change.

Deliver one new verified full 16:9 private review link on both Macs, with the revised timestamps and short watch ranges for each change. Test muted, pause and verify before restoring normal owner sound without playing. Update the queue, notify Dan once on M6, release the slot and wait for his review. No adaptations, setup, publishing, campaign changes or additional rounds.

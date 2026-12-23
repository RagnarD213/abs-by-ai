AD (Great Again T upsell video). Task name: `GAT Upsell 4 AD R3`.

# Great Again T Upsell 4: Abs By AI, Round 3 full-film handoff

Dan reviewed Round 2 on November 21, 2026. Start Round 3 now in a new Codex chat on the M6, using the local job at `/Users/danrrose/Projects/_edit_work/WV-07`. Use the VSL editing workflow and the shared vertical AD gates. Work on the M6 internal SSD. Never use the M2 share, re-key the existing plates, or run `edl_build.py`. Keep all 91 saved picture segments. The two additional B-roll cuts sit inside the existing workout scene.

## Dan’s decisions

| Round 2 time | Round 3 edit |
|---|---|
| **2:26.18–2:31.92** | Show Dan doing side laterals, then leg press, then side laterals. Use the real poolside dumbbell footage for the first and last shot as the working choice. Pick different parts of the motion so the return feels deliberate. |
| **2:38.99–2:44.20** | Keep the approved recipe photos exactly as shown. Salmon X1 first, steak X2 from **2:41.92**, both in the real meal-plan screens. |
| **4:35.38–4:40.35** | Use the standard Soft Blue Light call-to-action graphic from the other Great Again T upsells. Keep the existing Abs By AI instruction, downward motion toward the sales-page button, and spoken captions. Use plain text and down arrows with no in-video button or pill. |
| **Rest of the film** | Dan said everything else looks good. Carry forward the checked Round 2 film, including the Wood Kitchen framing, Matched grade, House Bass audio, timing, caption fixes and other graphics. |

### Picture sources

- **Side laterals:** The verified M6-local file is `demos/src/B0450_dan-dumbbell-lateral-raises-poolside_16x9_8s.mp4` (241 frames). Start from the Round 2 grade and crop in `demos/GRADE.md`. The opening and return shots should both show the action clearly and keep the arms in frame.
- **Leg press:** Use Dan’s approved B0620 wide take, master `O23-C1815-01-T01`. The approved demo starts with 6.03 seconds of the wide view from source 8.17–14.20 seconds. Pick a clean moving section within that first shot. The high-quality local `Media/exercise-demos/real/leg-press/leg-press-REAL-1080.mp4` in the project is ready if the native source is unavailable on the M6. The source ranges are in the adjacent `edit.json`. Use picture only and check the grade and crop in the final vertical composite.
- **Cut points:** Keep the current workout scene’s outer edges. Try leg press around “Your body” (2:28.57) and the return to side laterals around “Your schedule” (2:30.14). These are proposed beats. Set the exact cuts to the speech and visible rep motion, then report the actual frame times.
- **CTA reference:** The M6-local Upsell 2 reference is `/Users/danrrose/Projects/_edit_work/WV-05.moved-to-m2-20261119/film/recipe/graphics.py`, function `build_cta`, with `r7card.template.htm` next to it. It uses the same basic down-arrow element as WV-07 Round 2, so copying it alone would largely recreate the current look. Compare the latest other-upsell review endings available on M6 for the visual preset Dan remembers. If the exact ending cannot be identified, use the established Soft Blue Light palette and motion in the shared HyperFrames family, with the soft blue treatment visibly replacing the current dark fade. Keep “Click The Button Below / To Try Abs By AI” clear under the captions. Record the reference or the design choice on the review page.

## Render and check

1. Read the project’s shared `VIDEO-RULES.md` and `CUT-CONTINUITY-QC.md`, plus the M6 job’s `round2-plan/RESUME.md` and `round2/ROUND-2-DELIVERY.md`. Confirm the job route and acquire `editcap.py acquire WV-07 --title "GAT Upsell 4 AD R3" --type AD`. Follow the shared edit slot and render queue. Write new artifacts under `round3/`.
2. Start from `round2/GAT Upsell 4 AD R2 - Wood Kitchen Checked Review.mp4`, verified on M6 as SHA-256 `a640c45ed53b755de3f9176dc9bc21743e20e420df2849d0f1bffaf4d3dd0109`. Reuse the checked master and change only A01 and C01. Use `demos/demo_insert.py`, `film/recipe/graphics.py`, and the Round 2 bounded rendering and splice recipes as references. Preserve repaired captions, the SRT and all narration packets. Verify unchanged picture outside the two edit windows and identical decoded frames in any extended splice windows outside those edits. Export the complete **4:40.347**, **1080 × 1920**, **29.97 fps**, **8,402-frame** film.
3. Run the picture, audio, caption, watch and AD delivery gates on the exact Round 3 export. Independently review the exact candidate, including all new workout cuts in motion, the unchanged recipe shots, and the end graphic’s legibility and motion through the last frame. Fix confirmed regressions and repeat checks on any re-export. Recheck and report the five open Round 2 rows from `ROUND-2-DELIVERY.md` individually, including House Bass room decay and tone. Preserve Dan’s approved look and voice. If gate failures persist, label the export for private review and report the actual results.
4. Deliver one full Round 3 film and review page with watch links and exact timestamps for each workout cut and the ending CTA. Note the approved recipe photos, name the CTA reference or design choice, and verify the delivered copy hash. Test in silent review mode, pause every player, verify the pause, and finish the owner handoff so Dan’s next deliberate Play has sound. Follow the Round 2 delivery workflow and release `editcap.py release WV-07 --review`. Stop for Dan’s review.

## Starter prompt

> AD (Great Again T upsell video). Name this chat GAT Upsell 4 AD R3. Work on the M6 in `~/Projects/_edit_work/WV-07`. Read `Handoffs/video-editing/WV-07-round-3-revisions.md` in the Abs By AI project and execute the full Round 3 edit. At 2:26, show me doing side laterals, then leg press, then side laterals. At 4:35, use the standard Soft Blue Light CTA from the other upsells. Keep the recipe photos and the rest of the checked Round 2 film. Never use the M2 share, re-key, or run `edl_build.py`. Keep 91 segments. Render and check the entire film, get an independent review, deliver the timestamped Round 3 review page, release the slot with `--review`, and stop for me.

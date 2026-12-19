AD | All American Greens Upsell 3: ACV Detox Gummies | Round 10 | Codex on M2

December 19, 2026. Codex GPT-6.3 Astra, Max effort, Standard speed. Name this chat "AAG WV-11 R10 ACV Detox Gummies". Dan starts this round himself. Editorial ownership returns to Codex. Edit on the M2. Deliver one private review in the chat he starts and wait for his decisions. Never upload elsewhere, publish or schedule. No setup, ad adaptations, script changes, marketing writing, full-length export for distribution or next-round launch.

## Dan's notes (December 19, 2026, verbatim)

> Okay, this after-dinner smile still doesn't work. I want you to cut it off after he nods for the second time at 43 seconds in the sample clip.
>
> The dinner plate doesn't work because his hair and beard went sparkly. It went like glittery. This is awful quality. You got to get your clips up to Codex's standards because your quality checks on these are seriously lacking here. No way a clip full of sparkly glitter like this should have made it to my review. Let's go with Dan on camera for this dinner plate scene.
>
> Same thing for kitchen lights. Let's keep me on camera for that because his hair is sparkling.
>
> 9 morning and dinner. That's the right shade for the gummies, but it looks awful. This looks fucking terrible. The gummies don't look real in his hand. They just appear over it like a floating graphic. In the handoff, I'm going to have Codex do this and just tell Codex to do this again here. And then compare it to the camera scene in the next round.

Context Codex needs. Dan's screenshot was taken on the **Round 8** page (port 11118). Claude's **Round 9** cut (port 11119, `r8/page9/review.mp4`, SHA-256 `63fb2a3495c4cdb7f8150abf804c57913bf9e6266660315873e75087c90bce75`) had already cut the smile at review 0:43.10, put Dan on camera for 07 kitchen lights and 08 belt notches, and kept the 06 plate clip. Build Round 10 from the Round 9 cut. Dan's notes above control where they differ.

## Root cause of the sparkle (found by Claude, verified)

Claude's Round 8 render (`r8/recipe/motion8r.py`) used Google Flow's **"1080p Upscaled"** download. Codex's Round 7 pipeline (`r7/recipe/motion7.py`) asserted the native 720 × 1280 take and enlarged it with a plain bicubic resize. Flow's upscaler invents hair and stubble detail that changes every frame. Measured flicker on the face box with `.claude/skills/_shared/framecheck/sparkle.py`:

- Plate clip: 1080p upscale 13.9, native 720p 5.4, camera 4.7. The upscale is 2.96× the camera, so it fails; the native take is 1.15× and passes.
- Fridge clip: the 1080p upscale is 1.96× the camera, so it fails.

xreview hands reviewers 2 fps, 480 px wide sheets, which cannot show a flicker between frames. That is why Astra, Neon and Claude's still-based checks all missed it.

**Standing for this job:** never use a Flow "1080p Upscaled" file in the edit. Use the native take and enlarge it the R7 way. Run `sparkle.py` on every AI shot of a person, using the exact file the cut uses against the matching camera chunk. It must pass (ratio ≤ 1.35) before any page or reviewer sees it. Then watch hair, beard, skin and hands at 100% frame by frame.

## Revisions (times are positions in the Round 9 review)

Film frames are zero-based with the end excluded, 1080 × 1920 at 30000/1001.

- **05 After-dinner smile · 0:41.01 to 0:46.05.** Dan wants the smile insert to end right after his second nod, around 43 s. Round 9 returns to camera at review 0:43.10 (film 8488 onward is camera). Watch the smile frame by frame. If any downward or upward head movement after the second nod is still in the insert, end it on the last frame of the second nod and return to continuous camera there. Report the exact frame. Keep the "Just 2 a day" card on its approved timing (fades in at 0:43.11) and carry it across the cut. No retake.
- **06 Dinner plate · 0:53.22 to 0:59.23 · film [8942,9122).** Remove the MealB-X1 plate clip entirely. Dan on camera, continuous original footage, approved grade A, original narration and captions. Remove the generated-person disclosure line from these frames. The on-camera chunks `r8/private/cam8942.mp4` … `cam9110.mp4` were built for the Round 8 A variant; verify them against the original before reuse. Check both seams at speed.
- **07 Kitchen lights · 0:59.23 to 1:05.47 · film [9122,9309).** Keep Dan on camera exactly as in Round 9 (no fridge clip, no disclosure line).
- **08 Two belt notches · 1:05.47 to 1:12.01 · film [9309,9505).** Keep Dan on camera exactly as in Round 9, including Claude's fingertip repair over the product table at film [9374,9410) (`r8/recipe/hands.py` recovery range, chunks `cam9374`, `cam9398`). Verify that the fingertip stays whole.
- **09 Morning and dinner · 1:12.01 to 1:23.52 · film [9505,9850).** Keep the live lead-in and the approved morning greens through film 9716 untouched. Redo only the two gummies in the dinner beat [9717,9850) so they look like real objects resting in Dan's palm, not a graphic laid over it.
  - **What to keep:** Dan approved the red shade in Round 9.
  - **Shape and size (from Round 8 and 9 notes):** apple-shaped, red, flat and nearly round, a small top notch and a tiny molded stem. About twice the original size, flatter and less rounded on top. Use the Rocktomic ACV gummy look (product reference in `WV-11-round-8-Claude-M2.md`) and `r6/private/dish1.png` (SHA-256 `ac9aa91b41b7cf46aa5ed790185327c9bffee68789c615091ad7af3dcb0c373a`).
  - **Physical realism (required):**
    - the gummies' weight presses into the palm, with contact shadows and ambient occlusion under each piece;
    - fingers occlude the gummies where they curl;
    - lighting and specular highlights change as the hand turns;
    - motion blur matches the hand;
    - grain, sharpness and color match the surrounding footage;
    - the gummies are present from the first frame the palm is visible, never popping in over an empty palm;
    - they never sit on the finger crease or float.
  - **Method:** your choice. You have the right to regenerate the dinner beat in Flow from corrected START and END frames where the gummies already sit in the palm (Veo 3.1 Lite, vertical, silent, x1, native 720p, bicubic enlargement). You may also build a lit, occluded, tracked composite. Up to three Flow takes for 09, on included credits only. Verify the live balance and the displayed cost before each one. At the previous five credits a take, three takes estimate 15 credits, $0 paid.
  - **Archive:** every take, frame and receipt goes in `r10/07 AI Generation Source Archive/RoutineA-X1`.
  - **Comparison:** Dan wants this compared to the camera scene. Give 09 an A/B switch: **A · Dan on camera** for film [9717,9850), the approved morning greens unchanged before it, versus **B · New gummies**. Use the same spoken moment, narration, captions and grade. If no attempt reaches realistic quality, show the best one labeled diagnostic only, next to camera, and say so plainly.
- **10 Afternoon walk.** Unchanged from Round 9 (walk removed, original camera).

**Keep everything else** exactly as in the Round 9 cut and every earlier lock listed in `WV-11-round-8-Claude-M2.md` ("Keep everything else"): 01 to 04, 11, S1 to S3, counter 08, dish1, Greens assets, R6 tips [6444,6550), R5 hands [12566,12678), film reveals 5914 and 7632, paired card [7677,7841), price C, seal, Corvette, flag, prompt, arrow, ending and extra ten seconds.

## Execution and checks

1. **Start on the M6, edit over SSH on `m2`.**
   - M2 project: `/Users/danielrose/Projects/Claude/Projects/Abs By AI`.
   - Job root: `/Volumes/Extreme/_edit_work/WV-11`. Work in a fresh `r10` folder. Preserve `r8` and every earlier round and page; M6 originals stay read-only.
   - When you start, remove only this OPEN entry from M6 `Handoffs/README.md`.
   - Read current AGENTS.md, `Docs/rules/video-editing.md`, `Docs/rules/ai-generation.md`, `Docs/rules/claude-review-budget.md`, shared VIDEO-RULES.md in full, and `.claude/skills/_shared/veo/FLOW-RUNBOOK.md`.
2. **Get the edit slot.**
   - Run `editroute/resume.py check WV-11`, `editroute.py where WV-11`, then `editroute.py pick WV-11 --kind AD --round 10 --host m2`.
   - Run `editcap.py acquire WV-11 --title "All American Greens Upsell 3: ACV Detox Gummies" --type AD`.
   - Exit 3 means wait: verify resumption and follow through. Errno 35 is lock contention; retry.
   - Use bounded renderq steps grouped WV-11.
3. **Verify the Round 9 inputs.**
   - Check `r8/page9/review.mp4` against the SHA above.
   - Read `r8/plan/assembly9.json`, `r8/recipe/{assemble9,camera8,gummy9,hands}.py`, `r8/R9-BRIEF.md` and `r8/R9-DELIVERY.md`.
   - Re-render into `r10`. Never run older scripts against their original output paths.
4. **Run `sparkle.py`** (`.claude/skills/_shared/framecheck/sparkle.py`; copy it to the M2 checkout if Git hasn't synced it yet).
   - Run it on every AI shot of a person in the final cut, plus each 09 candidate.
   - Use the box on hair, beard and face, and the nearest camera chunk as the reference.
   - Record the results in the delivery. Watch every changed section at speed and frame by frame at full size, and both seams.
5. **Get independent reviews.**
   - Run current production xreview with Astra and Neon on the exact review export, with B and A both included for 09.
   - Fable is not authorized. Opus and Duet are allowed under `Docs/rules/claude-review-budget.md`.
   - Tell the reviewers explicitly to inspect hair and skin for frame-to-frame shimmer and the gummies for contact, occlusion and lighting.
   - Record the findings and holds honestly.
6. **Deliver.**
   - Serve a fresh free port with `review_server.py`, mirrored privately to M6. Preserve 11011 and 11113 to 11119.
   - Verify phone and desktop playback, the 09 A/B sync and seeking on both Macs.
   - Keep tests silent, leave the player paused and restore the sound setting without playing.
   - Release the slot at Dan's review and send the macOS notification on M6.
   - Deliver the link first, with review time ranges, the sparkle results and both wrap-up boxes. Stop for Dan's decisions.

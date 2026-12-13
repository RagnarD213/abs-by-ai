AD | All American Greens Upsell 2: Eternal Burn AM/PM (WV-10), Round 2. Codex, M2 job. Dan, 2026-12-13: "Handoff to continue edit in new Codex task."

## Where things are
- Job: M2 `/Volumes/Extreme/_edit_work/WV-10/r1` (stays on the M2, rule 1). Graphics recipe: M6 `/Volumes/SSK SSD/_edit_work/WV-10-gfx/graphics/recipe/gfx.py` (synced to M2 `r1/graphics/recipe/` by `sed s#/Users/danrrose/#/Users/danielrose/#`, then `manifest.py`). Sync/render pattern: see the M2 `r1/NOTES.md`.
- R1 review page: http://127.0.0.1:11010/ (`r1/review/recipe/build_page.py`). Opening + offer drafts only; the full render has not been made.
- Locked: house key RIM=3 Y_GARBAGE=400, voice E (approved again 12/12), colour B_wv08r16match (built to match the VSL; check side by side against the VSL R5 and switch to the VSL's colour A only if they differ), forest/gold theme, T1 titles (48 px, ls 1.5, stroke 0.6), white kitchen, WIDE2 push at take joins, F2 starts at the picture join 66.093, keypoint cards kept, natural pauses kept.
- Done 12/12: F2 says "365-Day" and its seal reads 365 DAYS (interim; original in `graphics/assets/hf/gold_seal_1year.png`, old renders in `graphics/fullyear_r1`).
- Edit slot: a WV-10 waiter is registered in the M2 queue. Run `editroute.py pick WV-10` then `editcap.py acquire WV-10` on the M2. Produce nothing while waiting. Release with `--review` when you stop for Dan.

## Read first
- Dan's verbatim R1 notes + Claude's plan: M2 `r1/DAN_NOTES_R1.md`.
- VSL carry-through: `~/ew/WV-08/AAG_VSL_DECISIONS_20261212_R4.md` (both Macs; also in the job root), plus `r1/NOTES.md` section "2026-12-12 WV-08 full-draft decisions".
- The VSL counter method: M6 `~/ew/WV-08/r5/` (`recipe/counter.py`, `PROGRESS.md`). Reuse only files Dan has approved there.

## Round 2 work, in order
1. **Counter first, before anything else.** Dan decides what is on the counter before the round proceeds. Show stills of 3 dressings, made with the VSL R5 counter method (counter follows camera crops: natural in wides, none or a correct sliver in tight shots; no fixed strip). Claude's advice, given to Dan 12/12: from frame 1, the AAG tub, a glass of dark green drink with a spoon, fresh produce. Eternal Burn AM + PM are not on the counter until he names them at the P1 stack reveal (~3:38); then a 2 s insert of a hand setting both bottles beside the tub, then a wide with them standing. Show that as option A, B = cutaway only, C = bottles from the start. Wait for Dan's pick.
2. **Packing clip at ~0:10** ("Your All American Greens is being packed"): AAG tubs packed into a kraft box, modelled on Joint Vigor `M2 /Volumes/Extreme/_edit_work/SRM-JV-OTO1-R2/stock_d2/ai_K1a.mp4` (hands place product in box, tape gun, END flaps closing). START+END pairs, blind Google + Codex, frame gate + fresh frame reviewer.
3. **Transformation clip** at "complete head to toe transformation": lean, athletic, ripped (not bodybuilder) happy shirtless man drinking All American Greens ("athletic greens" in his notes is dictation), people looking at him with admiration. Several START+END options, blind Google + Codex, gated.
4. **Offer graphic at offer-draft 0:24 (O1, "Both Bottles $97 Instead Of $134")**: 3 better options (real-looking product photo/clip, VSL style, flag look as one option).
5. **Tiers at offer-draft 0:46 (T1)**: redo like Upsell 1 (M2 `/Volumes/Extreme/_edit_work/WV-09/r2/graphics/recipe/gfx.py` build_tiers): green, hero card in the middle. Layout 1 Of Each | 6 Of Each (hero, middle, chip) | 3 Of Each. Dan's pick 2: per-bottle pricing, not "for both": hero line "$20.58 Per Bottle" ($247 / 12 bottles). Dan's exact words are in DAN_NOTES_R1.md; Codex does not write other copy.
6. **Guarantee seal**: replace the interim seal with the VSL's seal (check the current VSL file with its owner; `~/ew/WV-08/r4/qc/seal1440.png` is the R4 candidate).
7. Other 12/12 VSL carry-through still open: fix the 0.27 s presenter flash between P1 (ends 228.36) and W2 (starts 228.63) by starting W2 at 228.36; real-photo options for text-only cards S1, S2, AM1, PM1 (W2 borderline); 10 s waving-flag end screen after E1.
8. Show Dan all options on one review page, wait for picks, then the full render, every gate (true peak <= -2 dBTP; the drafts measured -1.8/-1.7), independent audit, transition scan of every join, deliver, `queue.py set WV-10 delivered`.

## Never
No upload, scheduling or publishing. No paid Gemini API/Vertex; Flow included credits only. Raw footage read-only. No em dashes in on-screen text. Do not start the next round's handoff yourself.

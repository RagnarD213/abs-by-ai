# Handoff: All American Greens VSL (WV-08), round 4 (Codex Astra 6.3, M6)

> **Ownership (2026-12-12 08:40):** Dan's own Codex chat (thread 01a26aaf) owns this round. A background Codex run Claude started by mistake (01a26aac) was stopped; it only read files and ran editcap acquire, which Claude released. Run editroute pick and editcap acquire yourself.

Kind: AD (the All American Greens VSL). Dan marked this a critical edit.
Written 2026-12-12 by Claude (Opus 5.5), the round 1 to 3 editor. Dan assigned round 4 to Codex `gpt-6.3-astra`, effort high: "make a handoff to continue this edit using Codex Astra 6.3 for the next round. This is a critical edit."

## Read first
1. `AGENTS.md`, then `Docs/rules/video-editing.md`, `ai-generation.md`, `thumbnails-covers.md` (not needed until setup), `handoffs-and-models.md`.
2. `.claude/skills/_shared/VIDEO-RULES.md` in full, `.claude/skills/ad-edit/SKILL.md`, `.claude/skills/_shared/PRE-RENDER-APPROVAL.md`.
3. Dan's round-3 notes, word for word: `/Users/danrrose/ew/WV-08/r4/DAN_NOTES_R3_FULLDRAFT.md`. They win over anything in this file.
4. Timestamp map (each note's time, the spoken lines there, a frame): `/Users/danrrose/ew/WV-08/r4/TIMESTAMP_MAP_R3.md`, frames in `r4/notes_frames/`.
5. Decisions sheet sent to the four upsell edits: `/Users/danrrose/ew/WV-08/r4/AAG_DECISIONS_R3_FOR_UPSELLS.md`. Follow it here too.
6. Job history: `/Users/danrrose/ew/WV-08/HANDOFF-R1.md` (checkpoints at the end), `r3/BUILD_R3.md`, `r3/R3_PLAN.md`.

## Where things are (all on the M6; J = /Users/danrrose/ew/WV-08)
- Full draft Dan reviewed: `J/r3/review/full_draft_r3.mp4` (25:18, 45,500 frames, 29.97 fps). Review page http://127.0.0.1:11019/ (served from `J/r3/review/draftpage`).
- Build recipe: `J/r3/recipe/` (`plan_r3.py` -> `r3/plan/*.json`; `body_gfx_A/B/C/PH.py` graphics; `assemble_r3.py` assembly, verify, gate plan, gates; `finish_r3.sh`). Keyed green-screen pieces `J/r3/key`, composites `J/r3/comp`.
- First minute (approved earlier, voice E): `J/r3/review/first_minute_r3.mp4`. The draft uses it unchanged.
- Round 3b picks (approved 2026-12-11, NOT yet applied in the draft): T1 gold titles (`J/r3b/recipe/titles.py`, RGB 229,200,134, Poppins Bold, list 48 px, name card 40 px, spacing 1.5, stroke 0.6), remove the 0:08 "Detox Your Body" title, counter opening A (not A2), five-plate layout A, mixing frames X1.
- Open picks page (Dan has not answered): http://127.0.0.1:11018/ (`J/r3c`). Mixing motion M1 = `J/r3b/mixing/motion/veo/MIX1-flow-t4L.mp4` (default pick), M2 = t3L. Hand reveal X1 = `J/r3b/handreveal2/blindset/blind/X1.jpg` (approve, or build in code). Carry both questions onto the round-4 options page.
- AI source archive (M2): `/Volumes/Extreme/_asset_library_stage/Abs By AI - Video Asset Library/07 AI Generation Source Archive/`, register merged under `clip_library.catalog_lock()` on the M2.

## Locked decisions (do not reopen)
Colour A, voice E, white kitchen, forest/gold tub look, 54% frosted lower third, name card "FOUNDER, SIXPACKABS.COM / Daniel Rose", BEFORE 40 list, three channel clips, unextended daughter photo (WV-08 only), AI cake clip kept, testimonials cut, label render beside Dan, plus the 3b picks above. Dan on round 3: "the key is looking good, and the kitchen is looking good."

## Round 4 work, in this order
Run `editroute.py pick` and `editcap.py acquire` before any production work. Release the slot when you stop for Dan.

### A. Counter in first (Dan: "critical to get the counter in as soon as possible on the next round")
Put the approved counter (opening A) into every camera scene of the body, not only the first minute, and re-check every graphic and lower third against it. The counter graphics adjustment is in progress: carry it through.

### B. Fixes Dan named (no options needed)
| Time (r3 draft) | Fix |
|---|---|
| 2:02, 5:10 | Presenter flashes on screen, then a cut to something different. Smooth the cut. |
| 11:18 | Repeated footage at "showed you twice". Remove the repeat. |
| 13:14 | "Every milligram listed, nothing hidden" flashes for about 1 s. Hold it long enough to read. |
| 13:23 | Bar chart: the 513 mg bar floats above the axis. Bars sit on the axis. Remove the floating "most popular greens powder" label. |
| 13:53, 23:32, 25:07 | Presenter flashes between graphics. Go straight graphic to graphic, or hold camera at least 2.0 s. |
| 15:15 | Trim the small pause. |
| 15:47 | Add a labelled placeholder: Dan personally taking All American Greens (next shoot). Add it to the next-shoot pickup list. |
| 16:21 | Replace the soda shot with a clip of someone drinking All American Greens and loving it (from the drinking clips in C). |
| 17:16 | The cut clips the end of "All American Greens". Restore the full word plus its natural decay. |
| 20:58 | Guarantee graphic: "365-day", not "1 year"; better gold seal that stands out on the green. Give 2 to 3 seal options. |
| End | Patriotic flag end screen, 10 seconds (Great Again T look, see D). |
Also from round 3's own gate: five dead-air gaps (6:23.96, 9:46.88, 11:00.88, 21:22.42, 25:06.80) and the 38.3 s static run at 11:14 (add a cutaway).

### C. New AI and stock clips (START and END frames to Dan before any motion; Flow included credits only)
1. Spirulina: better images or clips for 6:51, 7:25 and the following beat. Dan: the current one is "off-center and weird-looking... very weird, generic green powder". 3 or more options.
2. Every ingredient (spirulina, wheatgrass, broccoli sprouts, chlorella, artichoke leaf): image or clip options, especially the ingredient section around 9:14.
3. 11:17 hero clip, replacing the blurred ingredient graphic: the All American Greens tub with a mixed dark green drink beside it, the ingredients arranged all around, each labelled on the clip. Natural and real-looking. Use the approved tub label (pixel-composited, as in the mixing clip) and the darker forest-green drink colour.
4. 11:48 split screen, kept but made about juicing: buying vegetables to juice, washing them, chopping them, then choking down a green smoothie that tastes disgusting.
5. People drinking it: in-shape, happy people drinking All American Greens, one man clip and one woman clip, smiling like it tastes delicious. Several options. Used in addition to the hand-mixing shot, and at 16:21.
6. 12:06 to 12:08: replace the watermelon graphic ("cheap and weird"). Options: the tub with green ingredients and watermelon nearby, then cut to someone drinking it and smiling on "tastes like a sweet treat".
7. Sweatshop clip (the barrels shot, just after 12:08): replace it with a supplement sweatshop. Dan's words are in the notes file. Show a crowded, grim overseas supplement factory full of exhausted Asian workers.
8. 21:52: clip of All American Greens being mixed, a few options.
9. The 22 round-3 placeholders still stand (listed on http://127.0.0.1:11019/): Clogged Drain, Two 1967 Corvettes, He Turns The Key, Gunk Inside Engine, Sputter, Pond Spoon, Lawn Clippings, Back Of Cabinet, Morning Glass, Light After Dinner, Classic Corvette Oil Change (AI), Canned Soup, Wheatgrass shot at a juice bar, Smoggy China city (stock), table reveals PH0 to PH5 (layout A plates + hand reveal), tub reveal PH6, mixing PH7.
Rules: search the clip library first, then generate. START and END together from the first step. Frame gate plus an independent frame review before Dan sees a pair. Archive every output (used, rejected, unreviewed) in 07 AI Generation Source Archive before pausing for review. Each parallel Flow job gets its own Flow project. Stop all Google work on any Google warning or CAPTCHA and tell Dan. Moving AI imagery carries "Dramatization - AI-generated animation".

### D. Full-screen graphics redesign (Dan's biggest area for improvement)
Dan: "A lot of these look very basic and like AI slop graphics, and I feel like we can do a lot better." Give Dan 2 to 3 options for each:
- 12:31: patriotic full-screen graphic, American flag background like the Great Again T end screen.
- 12:53: replace the supplement-facts label ("wall of microtext", unreadable on a phone at 360p). Full-screen options built around pictures of the key ingredients.
- 13:45: maybe a clip with wheatgrass and spirulina and the milligrams beside them.
- 14:28, 14:48 (no word lists or AI pills), 15:05 (scrap it; the can is twisted, so keep products straight-on; maybe a series of clips), 16:18, 17:48 (no text and pills on a page), 19:52 ("This isn't the type of quality that we can ship"), 20:28, 22:26, 24:27.
- 17:09: full-screen call-to-action graphic on the patriotic flag background.
- 18:25: a clip of the tub with the ingredients and a graphic on top, plus one patriotic flag option.
- 21:29: full-screen text graphic on the patriotic flag background, then hold 3 to 4 seconds of silence before returning to camera.
- 23:28: better options, maybe with the American flag background.
- Then review the whole video yourself for other weak full-screen graphics, and offer a clip or a better graphic where it would help. Dan: "review the whole video outside of things I pointed out."
Flag look reference (M6): `/Volumes/Extreme/_edit_work/RA-27/r9-horizontal/horizontal-end-screen.mp4`, `/Volumes/Extreme/_edit_work/RA-25/r18/edit/end-screen.mp4` (waving flag, white bold Poppins text). Every graphic must read on a phone at 360p; no microtext. On-screen words come from the filmed script or Dan's own words: Codex writes no new marketing copy. If a graphic needs wording the script does not give, put the exact spoken line on it, or ask Dan.

### E. Transition audit (Dan: "make sure to thoroughly review many different times for the transitions")
- Rule: no camera shot under 2.0 s between two non-camera shots, and no cut that clips a word. Measure every shot length from the assembly plan, list every violation, fix it, then re-measure on the rendered file.
- Then check every join by eye in at least three separate passes (full play-through at 1x, a contact sheet of the frames either side of every cut, and a listen of every cut's audio), and log all three passes.
- Complete the deliver-gate plan: declare B-roll and card cuts (round 3's splice_visibility failed 42/114 on undeclared cuts), and add captions_ass, source_audio, label chips, script fidelity and a watch log.

## Round 4 review page (before any full render)
Per PRE-RENDER-APPROVAL: one page with the first minute re-rendered (3b picks + counter), the options for every C and D item, the open picks from http://127.0.0.1:11018/ (mixing M1/M2, hand reveal X1), and the B fixes shown as before/after stills. Dan picks, then the full render.

## Independent reviews (Dan, 2026-12-12)
Dan: "because we're low on Claude usage, let's do a Gemini Neon review and then a[n] Opus review." So: Neon (`agy -p`, watches and listens) first, then Opus (`ra-reviewer`, frames and audio measurements). Fable is dropped this round to save Claude usage; Dan's instruction overrides the critical-tier table. Use `xreview.py run ... --only neon`, then `--only opus`, and record Dan's instruction in the round notes. Run both on the options page assets that are AI frames (frame reviews) and on the full render. Answer or fix every finding before Dan sees the cut.

## Delivery
Gates on the delivered file, review page with a reply box, a macOS notification on the M6, a board entry (`AI_COORDINATION.md`, WV-08 line), and the two-box wrap-up with the review link. Release the edit slot when you stop for Dan. When shared assets (hero clip, drinking clips, flag graphics, guarantee seal, mixing clip) are approved, message the four upsell edits (WV-09 local_00dfd4c8, WV-10 local_8562f4a2, WV-11 local_6fcfb754, WV-12 local_6e598cd1) with the file paths.

## Done looks like
Round 4 options page live with every C and D item optioned, the counter in, the B fixes applied, the transition audit logged, Neon and Opus reviews clean or answered, Dan notified. Then, after his picks: the full render, all gates, both reviews again, delivery.

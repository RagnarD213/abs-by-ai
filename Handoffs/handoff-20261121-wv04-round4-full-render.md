# Great Again T Upsell 1: Prepaid Packs · Round 4 full render

**Job WV-04 · Category AD · Next task title `GAT Upsell 1 AD R4` · M2 · Codex GPT-6.2 Sol High**

Dan gave the clip picks and approved the checkbox on November 21, 2026. Start this handoff when Dan launches the next task. Round 4 has not started. The goal is the full vertical film, checked and delivered for Dan’s review. Subscription only, $0 extra. The needed media is already downloaded and checked.

## Dan’s decisions

| Review cue | Pick | What to do in the full film |
|---|---|---|
| 0:34 · Wide Awake on the Sofa | **AI clip in context** | Use Sofa X1, Flow take 2. Insert at **33.600–37.010 s**. |
| 0:59 · Great Again T Every Morning | **Current film** | Keep the existing picture through this passage. |
| 2:05 · Water Every Day | **Storyblocks** | Use the hands pouring water, SBV-338411336. Insert at **125.480–129.860 s**. |
| 5:34 · $10 Restaurant Salad | **AI clip in context** | Use the checked salad excerpt from Flow take 1. Insert at **335.006683–336.973317 s**, as in the approved preview. The price is spoken in the narration. |
| 7:00 · Monthly shipments | **Current film** | Keep the existing picture through the shipping line. |
| 7:15 · Checkbox | **Approved** | Keep the unchecked cream checkbox labeled **Keep My Monthly Shipments** at **434.6676–440.5401 s**. |

The spoken notes were read in the order of the review page. “Skip that AI clip” applies to the 0:59 morning clip, “let’s use a Storyblocks clip” to the 2:05 water cue, and “let’s use an AI clip in context” to the 5:34 salad cue. Dan’s words are preserved below. The five extra graphic auditions and revised pool shot are outside this render brief.

[Combined clip review](http://127.0.0.1:9938/) · [Earlier Round 3 film review](http://127.0.0.1:9937/)

## Exact inputs on the M2

Project `~/Projects/Claude/Projects/Abs By AI`. Job root `/Volumes/Expansion/_edit_work/WV-04/`. If the Codex shell is on the M6, run through `ssh m2` from a valid shell directory. Paths below are relative to the job root.

**Start from** `round3/working-cut/GAT Upsell 1 AD R3 - checkbox working cut.mp4`. It is 1080 × 1920, 30000/1001 fps, 15,306 frames, approximately 8:30.7. SHA-256 `c34ba6cc2c2d989671c0534dcc7f676a04648f507e9f1ec826037340a3aa7305`. The proof in `round3/working-cut/working-cut-check.json` verified all 23,941 audio packets, exact video presentation times, and matching picture outside the checkbox splice. The older `round3/GAT Upsell 1 AD R3.mp4` has the superseded orange button graphic.

| Asset | Native source and reviewed treatment | Original SHA-256 |
|---|---|---|
| Sofa X1 | `veo/WV04-R3-SOFA-X1-flow-t2.mp4`. Checked range **0–93** inclusive at 24 fps. Start at source frame 0 and use the reviewed 3.410 s placement. Match the unobtrusive `AI-generated` chip in the top left. | `adf9cb343446ce61b3fdff0ff957ef121d394cee3664bf218123cc919e710c3e` |
| Pouring water | `round3/stock-previews/SBV-338411336 - Pouring water.mp4`. Start at source **1.250 s**. Reviewed vertical crop is **608 × 1080 at x=714, y=0**, scaled to 1080 × 1920. Public ID **SBV-338411336** and connector ID **10890944** identify the same listing. | `8018336c5e942ccbe34c32f44eff732c44e8412504ce5cbab6bee22fac207813` |
| Restaurant salad | `veo/WV04-R3-SALAD-flow-t1.mp4`. Use only checked range **46–93** inclusive at 24 fps inside the reviewed 1.967 s placement. This is the clean push toward the salad. Keep the $10 line in the existing narration and captions. | `410acb1f89dcf65c9e82b4344d6f91f4e7e9fa28a445af92fd696035edc2c6e6` |

The three exact comparison clips are `round3/clip-preview-context/WV04-R3-SOFA-X1-in-context.mp4`, `SBV-338411336-in-context.mp4`, and `WV04-R3-SALAD-in-context.mp4`. Match their picture and timing. Use the native originals as edit sources and the exact preview files as references. `ai-context.json` and `stock-context.json` in the same directory contain the preview hashes, insert spans and context bounds. Motion gate and independent-review stamps are next to the Flow files. The seven original Flow generations are accounted for in `veo/motion-qc/archive-verification.json`.

## Render and check

1. Read `.claude/skills/_shared/VIDEO-RULES.md`, `.claude/skills/ad-edit/SKILL.md`, `.claude/skills/_shared/CUT-CONTINUITY-QC.md`, and `round3/ROUND-3-NOTES.md`. Verify ownership with `python3 .claude/skills/_shared/editroute/resume.py check WV-04`. On M2 acquire `python3 .claude/skills/_shared/editcap/editcap.py acquire WV-04 --title "GAT Upsell 1 AD R4" --type AD`. Follow the shared queue if a slot is unavailable. Create a separate `round4/` output directory after acquiring the slot.
2. Verify the listed hashes. Build the full 9:16 film around the three approved picture inserts. Match the preview crop, entrances and exits to the corresponding film frames. Keep 15,306 frames and the original timing and narration. The exact approved caption chunks and styles are in `film/recipe/captions.py` and `film/recipe/compose.py`. Preserve those captions over the inserts, use the AI disclosure on the sofa, and keep all source clip audio out of the mix. The M2 recipe or short GOP-aligned patches can reuse the working cut. `round3/working-cut/build_checkbox.py` and `check_checkbox.py` show the tested splice method. If the film is rebuilt from plates, point K05 at `round3/working-cut/hf/shared/renders/K05.mov` and use the existing placements and shared manifest for the rest. **Never re-key pieces A or B.**
3. Run the picture, caption continuity, audio and `ad9x16` delivery checks on the exact R4 file. Verify unchanged AAC packets and presentation times, correct full duration, and picture equivalence outside the new picture spans or their splice windows. Inspect the six insert edges in motion, the retained morning and shipping shots, the checkbox, AI label clearance, and existing end CTA. Use one fresh independent review of the exact candidate. Fix confirmed issues and recheck any rebuilt spans. Carry the known Round 3 gate exceptions forward only where the exact evidence supports them. See `round3/ROUND-3-NOTES.md` for House Bass tone, early decay, the intentional slower edit, and the false repeated-take flag near 6:08.
4. Deliver one Round 4 full-film review page on the M6 through the managed M2 review server, with revision timestamps, watch buttons and **What I decided**. Test its links, seeks, playback and full screen with task audio muted. Finish checks for owner and verify playback is paused and sound-ready. Put the exact checked copy in `Videos to Review/`, verify its hash and served page, and update the job and release the edit slot for Dan’s review. Render and review are the scope of this handoff. Publication, scheduling and final approval are separate.

## Dan’s dictated notes

> Okay at 34 seconds, let's use the AI clip in context. At 59 seconds let's use the current film. Skip that AI clip 205 water every day. Let's use a Storyblocks clip at 534 let's use an AI clip in context 700, let's use the current film. Don't use that Storyblocks clip checkbox at 7:15 looks good. Give me a handoff for the next round to render the full video

## Starter prompt

> Start **GAT Upsell 1 AD R4** on the M2, job **WV-04**. Open `Handoffs/handoff-20261121-wv04-round4-full-render.md` from the Abs By AI project. Render the full film with the picks in that handoff, run the checks and one fresh review, and deliver the Round 4 review page. Reuse A/B, subscription only, $0 extra.

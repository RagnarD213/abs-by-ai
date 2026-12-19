AD | All American Greens S02: Are Vegans Healthier? | Round 4

# Handoff: RA-44 Round 4 for Codex: a more realistic greens counter, a new 0:11 clip, title capitalization

- **Written:** 2026-12-19 by Claude. **OPEN for Dan to start in Codex.** No Round 4 work, claim, slot or spend has started.
- **Job:** `RA-44`, *All American Greens S02: Are Vegans Healthier?*
- **Category:** `AD`, one native 9:16 short ad, 1080x1920, 30000/1001 fps, Rec.709, at most 0:59.
- **Chat name:** `AAG S02 R4 Greens Counter`
- **Owner this round:** Codex, GPT-6.3 Astra, High. Claude has stopped editing RA-44.
- **Mac / workspace:** M6, `/Volumes/SSK SSD/_edit_work/RA-44/r1/`. Round 3 build is `r3/`. Create a sibling `r4/` and copy recipes into it. Never edit `r3/` or move the job.
- **Read first:** `AGENTS.md`, `Docs/rules/video-editing.md` (especially "First-round realism for virtual counters", "Counter continuity in All American Greens ads", "Full-screen graphics and guarantee seals", the end-screen section and "When to ask Dan for video review"), `Docs/rules/ai-generation.md`, `Docs/rules/claude-review-budget.md`, `.claude/skills/_shared/VIDEO-RULES.md`, `.claude/skills/ad-edit/SKILL.md`, `Handoffs/video-editing/00-RULES.md`.
- **Hard stop:** deliver one private review page with the whole ad and the counter and clip choices, then stop for Dan. No upload, setup, campaign change, other formats or new round.

## 1. Dan's feedback, verbatim (2026-12-19, after Round 3b)

> "At 11 seconds, I don't like this clip of the bottled green juice. I want a better clip of just the green superfoods only. Have Codex get me a better clip at 11 seconds of only green superfoods with no green juice. In the next round, I also want Codex to work on the Greens Superfoods counter that appears after 18 seconds and see if it can give me some options to improve upon that and make it look more real.
>
> For the full-screen graphic at 39 seconds, use title capitalization in the first line. Never use all-lowercase capitalization like this on these. Always use title capitalization on these, regardless of what capitalization I use in my prompt, because I'm using Wispr Flow. Let's make this a rule across all AI video editors: we always use title capitalization in full-screen graphics, regardless of the capitalization in the prompt."

Earlier, still in force (2026-12-18): "The junk food mountain is looking good, though. The foods are looking good. Excellent job with the counter this round." Keep the junk mountain and its counter exactly as they are.

He did not comment on the smoothie clip, the rest of the 0:34 panel or the end-screen design. Keep them. Do not record them as approved, and do not redesign them.

## 2. What to build

Frames from the delivered file showing each problem are in `r4-evidence/` in the job folder.

### 2a. The greens counter (first task, biggest one)

It is on screen from 12.78 s to the end screen, not only after 0:18: 12.78 to 24.11, 26.18 to 33.90 and 39.64 to 43.10. The 0:18 to 0:19 stretch is where it looks weakest, because the shot punches in at 19.15. The table in Round 3b is `T05`, a stand-in Claude chose. Dan never picked it, or any of the twelve Round 3 tables.

**Why it looks fake.** Checked on the delivered file at frames 545 (0:18.2) and 580 (0:19.4):

1. **The food is far sharper than Dan.** Edge energy (Laplacian standard deviation, frame 545): hands 5, face 6, wheatgrass 25, artichokes 28, basket 38. Texture explains part of that. The rest is a crisp still laid over softer video. Match the food to the sharpness, grain and compression of the presenter plate, with focus falling off from front to back.
2. **The countertop does not match the approved one.** The junk slab averages about RGB 190/182/182 and the `T05` slab about 210/199/189, so it is lighter and warmer, and its speckle and front edge differ. The counter appears to be replaced along with the food. Every option should sit on the approved junk-scene counter, or on one that matches its colour, speckle, front edge and height.
3. **Too big and too crowded.** The basket covers just over half of the frame width. Dan recently declined every first option on *All American Greens S05: Top 3 Superfoods* and asked for portions the size of the sales video's. Use those portions as the scale reference, then check each item against his hands and forearms, allowing for distance to the lens.
4. **Weak contact and flat light.** The basket and wheatgrass tray cast almost no shadow on the stone behind the front row. Nothing reflects in the polished surface, and no food shadow or green bounce reaches him.
5. **Pink fringe.** Magenta key residue is still visible on the wheatgrass tips at the right edge.
6. **Too perfect.** The spirulina is a clean cone, the chlorella tablets are identical and the wheatgrass is one even, very saturated green.
7. **The punch-in slices the bowls.** At the tight framing (scale 1.16, from 19.15, 31.29 and 41.25) the bottom of the frame cuts through the spirulina, chlorella and sprouts. Choose the layout and framing together so no container is cut awkwardly.

**What to deliver**

- **Twelve strong numbered options**, the working default in the counter rule. Fewer than twelve convincing ones is acceptable only if you say why. Show the current `T05` beside them as the old version, outside the count.
- Each option needs different objects, containers, heights and spacing. Recolours and shifted crops do not count. At least three should be simple and low, with real empty stone between items.
- Keep all five foods recognizable: spirulina powder, chlorella tablets, wheatgrass, broccoli sprouts and artichoke. His lines are "the green superfoods on this table" and "all the superfoods on this table".
- No product tub, packaging, smoothie, juice, glass, blender, text or number cards on the counter.
- Judge on the moving composite at native size, at phone size, in both framings, and where his hands pass behind and above the food. Reject anything that looks pasted on before Dan sees it.
- Put your strongest option in the full ad. Give one specific reason for it.

**Head start** (look first, build second)

- *All American Greens L05: Stop Eating Broccoli! Eat This Instead* (RA-40, M2): Dan selected its counter 10, with broccoli sprouts in a celadon bowl on gray stone. The sprouts treatment is the closest approved reference. Read only, because that job is active: `/Volumes/Extreme/_edit_work/RA-40/r3/plan/approved-counter-10.json` and `/Volumes/Extreme/_edit_work/RA-40/r3/work/choice2/p10.png`.
- *All American Greens S03: Can This Green Powder Fight Hunger?* (RA-45, M2), finalized: X2 speckled stoneware, 9:16, same shoot and kitchen. Best match for format, scale and contact. `/Volumes/Extreme/_edit_work/RA-45/`.
- *All American Greens VSL* (WV-08): the sales video's own food close-ups and dish sizes. Final film on M6: `Codex Ad Videos/All American Greens VSL/All American Greens VSL - R12 - FINAL.mp4`.
- *All American Greens S05* (RA-47, M2) `r1/look3/`: **declined by Dan.** Useful only to see what not to repeat.
- Reach M2 jobs from the M6 with `python3 .claude/skills/_shared/editroute/resume.py run <JOB> -- <command>`.
- All twelve Round 3 tables are on one sheet: `r4-evidence/round3-twelve-tables.jpg`. Most share the same faults, especially oversized portions and crowding.
- Round 3 method, if useful: `r3/recipe/layers3.py` (table images on a magenta plate, `r3/ref/junk_window_magenta.png`), prompts in `r3/gen/`. Changing the method is fine. Building food as separate photographic objects, each with its own focus and shadow, may beat one generated table image.

### 2b. The 0:11 clip: only green superfoods

- **Where:** `CUTAWAY = (11.10, 12.78)` in `assemble3.py`, 1.68 s, under "green superfoods." ("...if you're eating **green superfoods**."). Reject: `set/cutaway/work/A_juice_greens_smooth.mp4`.
- **Show:** green superfoods, nothing else. Use the five foods in this ad so the clip and the counter after it agree.
- **Never show:** juice, smoothie, any drink, bottle, glass, jar, blender, pouring or mixing. Claude's reading of "only green superfoods" also rules out the apple, lime, cucumber and celery in the old clip, people's faces, and the product.
- **It has a second job.** It hides the change from the junk mountain to the greens counter, and the take join at 12.646. It must fill the frame completely for the whole span. If you move it, keep both changes hidden.
- **Motion:** a slow push, slide or overhead move with real parallax. Clear at phone size in under two seconds. Keep the caption "green superfoods." readable over it.
- **Source order:** private library first, then real stock, then included Google Flow credits. On December 19 the library returned no indexed match for wheatgrass, spirulina powder, broccoli sprouts, artichoke or green superfoods. The other Round 1 options (spinach toss, powder sift, blender) do not fit this request.
- **Give Dan three playable choices in context:** your pick in the ad plus two alternates. Food only, so no AI label.

### 2c. Title capitalization on both full-screen graphics

| Where | Now | Change to |
|---|---|---|
| 33.90 to 39.64, first line | in the next video: | **In the Next Video:** |
| 43.11 to the end, headline | Tap the button below / to start the next video. | **Tap the Button Below / to Start the Next Video.** |

- Dan named the first. The second breaks the same rule, so fix both. The words do not change. "Five Most Powerful Green Detox Superfoods." is already correct.
- First line: `r3/phone/next/index.html` line 35, `<p class="lead">`. Copy `r3/phone/` to `r4/phone/`, re-render `next`, keep the gold line, phone, timing and motion.
- Headline: `LINES` in `r3/recipe/endflag3.py` line 32. At Poppins Bold 69 the new lines measure 743 and 802 px wide, so they fit with no size change.
- Before rendering, print the text of every full-screen graphic and read it. Rule: `Docs/rules/video-editing.md`, "Full-screen graphics and guarantee seals".

### 2d. Keep everything else from Round 3b

Reference: `r3/out/RA-44_R3_T05.mp4`, 53.120 s, 1592 frames, SHA-256 `21fec79824fc71151c056f88589848320547bedfb76861a49f225f6036a9a4aa`. Page: http://127.0.0.1:14245/ (leave it and 14244 untouched).

- **Cut and timing:** `plan/edl.json`, takes P1 to P3 plus the close. Same length.
- **Presenter:** house key and colour A, `look/colour_work/ra44_comp.py`.
- **Junk mountain, 0:00 to 11.10:** `r3/layers/junk.png`, SHA-256 `4535e041d40daac485366ee918f68449fdd7023b9703db2aa5cf2e92176d7470`.
- **Smoothie sip, 24.11 to 26.18:** `r3/recipe/sip3.py`. The same clip, with its small gray label.
- **Flag end screen:** ten seconds, 300 frames. Only the capitalization changes.
- **Audio:** `audio/options/E_r3bed.wav`, SHA-256 `a90ebdb50293c6779653596d4c4e027a959c6186d8455247aadabeeb3139eb26`. Do not change it.
- **Captions:** same style and position. Recheck them against the new counter and clip.
- **Recipes:** `assemble3.py`, `plan3.py`, `gates3.sh`, page builder `review/recipe/build_page_r3b.py`. Paths are hard-coded to `r3`, so update them in the `r4` copies.

## 3. What Dan sees

One review page with the whole ad loaded and two decisions: a counter number and a clip number.

1. The whole ad, with your recommended counter and clip in place.
2. All counter options in a numbered overview. For each: full-size wide, tight framing, close detail and a short playable sample with his hands moving.
3. The three clips, each playable from about 0:09 to 0:14.
4. Before and after stills of both corrected graphics.

Options stay unlabelled by author or tool. Use a new port. Sound on when Dan presses play; automated checks stay silent.

## 4. Gates and delivery

- **Slot first:** `python3 .claude/skills/_shared/editcap/editcap.py acquire RA-44 --title "All American Greens S02: Are Vegans Healthier?" --type AD`. Both M6 slots were busy on December 19, so expect a wait. Exit 3 means wait and do no production.
- **Checks:** `gates3.sh` copy, the delivery gate with `--format ad9x16`, and every return to the counter for continuity. Confirm no magenta remains anywhere on the food edge.
- **Reviews:** `xreview` under the newest entry in `Docs/rules/claude-review-budget.md` (ads use direct Claude subscription Opus, plus the assigned Astra and Neon audiovisual checks). No Fable.
- **Known traps:**
  - Keep the picture as stream 0 in the export (`-map 0:v` first), or Neon cannot open it. Set `XREVIEW_NATIVE_WINDOWS=1 XREVIEW_SMALL_WINDOWS=1`.
  - Run `xreview` from copies in `~/ew/RA-44/r4/`, not from the SSK drive.
  - Neon wrongly reported jump cuts at 0.95 s and 42.86 s in Round 3b. Both sit inside continuous takes. Evidence: `~/ew/RA-44/round3/xreview/answers.json`.
  - A review moves the slot to feedback. Run `editcap.py corrections RA-44 <attempt>`, then acquire again before more rendering.
- **Generation:** included subscription credits only. Archive every take, including rejects, before pausing.
- **Deliver:** copy to `Videos to Review/AAG S02 AD R4 - greens counter.mp4` and verify the SHA. Run `notify_review.py`, set the queue, update the board entry, release the slot with `--review`, retire the OPEN entry in `Handoffs/README.md`, then stop.

## 5. After Dan approves (not this round)

Build the chosen counter and clip into the final if they differ from the draft. Then write the Codex ad setup handoff. Dan starts that chat himself.

## Starter

```text
AD | All American Greens S02: Are Vegans Healthier? | Round 4
Name this chat "AAG S02 R4 Greens Counter". Read and execute /Users/danrrose/Projects/Claude/Projects/Abs By AI/Handoffs/video-editing/RA-44-round-4-greens-counter-and-clip.md on this M6. Start now. First, build twelve realistic green superfood counter options on my actual footage. Then replace the juice clip at 0:11 with one showing only green superfoods, and put both full-screen graphics in title capitalization. Keep the junk food mountain, its counter, the voice, the music and the timing exactly as they are. No Fable. Show me the whole ad with the options on one review page and stop for my review.
```

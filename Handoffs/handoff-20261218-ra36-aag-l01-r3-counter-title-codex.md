AD
# Handoff: RA-36 Round 3 for Codex: All American Greens L01 three-food counter options and counter title

- **Updated:** 2026-12-19. Replaces the 2026-12-18 version of this file (round 3 had not started).
- **Job:** `RA-36`, *All American Greens L01: Top 3 Superfoods That Detox Your Body*
- **Category:** `AD`, one 16:9 YouTube long ad (1920x1080, 30000/1001 fps, Rec.709).
- **Chat name:** `AAG L01 AD R3`
- **Owner this round:** Codex, GPT-6.3 Astra High. Claude has stopped editing RA-36. Dan starts this chat himself.
- **Mac / workspace:** M2, `/Volumes/Extreme/_edit_work/RA-36/`. Round 2 build: `r2/`. Create `r3/`. Never move the job. From the M6 use `python3 .claude/skills/_shared/editroute/resume.py run RA-36 --need 8 -- <cmd>`; never open `/Volumes/Extreme` from the M6.
- **Read first:** `AGENTS.md`, `Docs/rules/video-editing.md` (incl. "First-round realism for virtual counters", "Counter continuity in All American Greens ads", "All American Greens graphics: Tub Forest Green and Gold"), `Docs/rules/ai-generation.md`, `.claude/skills/_shared/VIDEO-RULES.md`, `.claude/skills/ad-edit/SKILL.md`, `Handoffs/video-editing/00-RULES.md`.
- **Hard stop:** deliver the counter options, the first minute and one short five-food transition sample. Do not build the full film. Never upload, schedule or publish. Stop for Dan's pick.

## 1. Dan's feedback, verbatim

**Newest (2026-12-19). Controls wherever it differs from the older message:**

> "I want you to modify the handoff prompt for the next round in Codex. I want it to redo the counter and give me many different options for the counter. I want it to give me an initial counter with only three things in front of me, and then I want to transition to the five-foods counter with the three things revealed and then two other ones concealed in front of it.
>
> I'd like to make these: one option in the next round can be the same plates as we have in the VSL, but I would like at least ten other options of things that are different than what we have in the VSL for the beginning three foods.
>
> Everything else in the first minute is looking good, or the first intro clip here."

**Earlier (2026-12-18). The counter title and the arsenic card still stand:**

> "I don't like the graphic that you put right at the beginning, at 3 seconds. I want you to replace that with a counter graphic. I want you to look at what Codex did in the VSL, where the camera appears to pan down and then it shows a graphic on the counter. I want you to do the same thing, but just make it the top 3 green superfoods you need to eat every day as a graphic on the counter, as the camera pans down at 3 seconds. On this graphic at 36 seconds, remove the pills, spirulina extract, zinc, and placebo-controlled.
>
> Everything else in that intro is looking good. Show me that counter graphic in the next round before building out the full film."

## 2. What to build

### 2a. The opening counter: exactly three items, at least 11 options (first task)
Round 2 opens on five covered dishes. Replace that with a counter holding **only three items**, in this order from the viewer's left: 1 spirulina, 2 broccoli sprouts, 3 wheatgrass. It stays on screen from the first frame until the change in 2c. No fourth or fifth dish, towel or number card anywhere in that stretch, including the edges of close-ups.

- **Option 01: the VSL plates.** Same white dishes, striped towels and number cards as the VSL, cut to three and re-spaced for 16:9.
- **Options 02 to 12: aim for eleven new ones. Dan's minimum is ten that differ from the VSL.** Each needs different objects, not a recolour, a new crop or the same dish moved. Vary the container, how the food is hidden, height, grouping and the counter surface. Starting ideas, yours to improve: speckled stoneware bowls with lids; glass cloches with a linen drape; wooden bowls with wood lids; small wooden crates; sage ceramic crocks; slate boards under domes; brushed metal domes; lidded glass jars in fabric sleeves; woven baskets with linen; enamel tins; a tray with three covered compartments.
- **Hidden first, revealed later.** Round 2 reveals each food on its spoken line and Dan likes the intro, so the three items start concealed. Show every option in both states: all three concealed, and all three revealed. (This is Claude's reading of "the three things revealed"; Dan did not say separately that the items start covered.)
- **Head start:** RA-47 (the vertical ad with these same three foods) already has twelve Codex food and bowl sets on M2: `/Volumes/Extreme/_edit_work/RA-47/r1/look3/counter01.png` to `counter12.png`, with `recipe/scene3.py`, `recipe/layouts.py`, `recipe/dress3.py` and food cut-outs in `source/food/`. Read only. They are 9:16, show the foods open and include two covered dishes, so rebuild for this camera instead of pasting them in. Dan has not picked from RA-47 yet; do not treat any of them as approved.
- **Realism:** one perspective for room, presenter, counter and objects; believable size against his hands and torso; real contact shadows and reflections; correct hand overlap. Test each on the actual keyed footage in the W, M and N framings, at full and phone size. Rework weak options privately. Fewer than eleven convincing options in total is not a finished round.

### 2b. The counter title with the camera pan
- **Remove** the left-side opening card `hook3` (frames 22 to 170, `r2/gfx/plan.py`) entirely.
- **Copy the VSL effect** from *All American Greens VSL R12* (M6: `Codex Ad Videos/All American Greens VSL/All American Greens VSL - R12 - FINAL.mp4`, about 0:17 to 0:22): the camera tilts down, the counter fills the lower frame, and the title sits on the surface in perspective in front of the dishes, holds, then the camera returns. Recipe on M2: `/Volumes/Extreme/_edit_work/WV-08/r8/recipe/titles8.py`, `titles8rev.py`, `panprobe8*.py` and `r8/plan/title-projection.json`. Use the title style that shipped in R12.
- **Words:** "Top 3 Green Superfoods You Need To Eat Every Day". Exactly these words, Title Case, no em dashes, in the VSL's two-line hierarchy.
- **Timing:** the pan starts at about 3.0 s, under "Here are the top three green superfoods you should be eating to help detox your body every single day." Return before the cut at frame 170 (5.672 s), or move that cut later if the move needs it. Do not change the voice.
- The title must read clearly on every option's surface, so adjust its ink for dark surfaces. Captions must clear it.
- The VSL is 9:16 and this ad is 16:9. The counter needs real surface below the current front edge. Round 2 camera boxes are in `r2/comp/recipe/fm2comp.py`; the RA-55 original is `/Volumes/Extreme/_edit_work/RA-55/r6/full/recipe/camera.py`.

### 2c. The change to the five-food counter
- **End state:** the five-food VSL counter with spirulina, broccoli sprouts and wheatgrass **revealed** in positions 1, 2 and 3, and positions 4 and 5 still **concealed** under the striped towels. Never reveal or name foods 4 and 5 on screen. Round 2 only has states up to two foods (`r2/set/assets/S2_food.png`); build the third.
- **Where:** roll C1996, "Now, spirulina, broccoli sprouts, and wheatgrass are a great start. **But there are actually two more green superfoods** that complete the five food daily detox list." Roll times: "Now" 516.6 s, "But" 520.64 s, "two" 521.44 s, "list" 524.64 s. This falls at about 1:56 in the full ad, after the first minute.
- **How:** hide the whole change behind a full-screen cutaway. Suggested: quick close-ups of the three foods over "Now, spirulina, broccoli sprouts, and wheatgrass are a great start," then return to the wide on "But there are actually two more" with five dishes in place. Nothing may pop, slide, fade or swap while the counter is visible.
- **Show it now** as a short playable sample: C1996 458.21 to 463.615 ("That's why you'll see people happily paying...") joined to 516.205 through the end of "list" (about 14 s), voice E, colour A, with captions. This range was not keyed in Round 2; key it with the same house key (`r1/key/CALIBRATION_C1996.md`).
- Build it playable for your recommended option. For every other option, give a still pair: its three-food counter revealed, then the five-food counter. If the jump from that option's containers to the VSL dishes looks wrong, show matching containers for all five and say so.

### 2d. Reveal close-ups must match the chosen counter
- Round 2 uses the VSL's own close-ups for spirulina (`SPIR=(234,283)`) and sprouts (`SPROUT=(1343,1424)`), made by `r2/cut/recipe/cut16.py`. They show white dishes and striped towels, so they fit Option 01 only, and only after checking the edges for dishes that no longer exist.
- VSL close-ups on M2 in `r2/vsl/work/`: `dish1B` spirulina, `dish2B` wheatgrass, `dish3B` sprouts. In this ad wheatgrass is number 3, so its card must change from 2 to 3. `dish2B` also shows a covered dish at lower right, which cannot appear while only three items exist.
- If you recommend a new option, make its spirulina and sprouts close-ups to match, at the same cut points. For the rest, revealed stills are enough until Dan picks.

### 2e. Arsenic study card (done, only check it in context)
Claude removed the "Spirulina Extract + Zinc" and "Placebo Controlled" tags and rendered `r2/gfx/renders/arsenic.mov` (frames 1037 to 1237, 34.6 to 41.27 s). Use it as is. The spirulina photo, headline and "More Arsenic Cleared vs Placebo" row stay.

### 2f. Keep everything else from Round 2
Dan: "Everything else in the first minute is looking good." Reference file: `r2/review/first_minute_r2.mp4`, 2476 frames, SHA-256 `36fdad0dc0fab31e052400624fa129220adc4ef947c41d8a5b704d731c0661fa`, page `http://127.0.0.1:11037/` (leave untouched).
- Picture: `r2/comp/recipe/fm2comp.py` (house key, colour A, W/M/N framings, `STEPS`). Only the counter layer and the matching reveal close-ups change.
- Graphics: the three study cards in `r2/gfx/plan.py`, each holding to its cut.
- Captions: `r2/plan/captions.py`. Re-check heights against the new counter and title.
- Audio: `r2/audio/mix.wav`, voice E plus the RA-55 music bed. Do not change.
- Assembly `r2/assemble.py`, QC `r2/review/recipe/qc_r2.py`, page builder `r2/review/recipe/build_page_r2.py`. Copy into `r3/` before editing.

## 3. What Dan sees
One review page, one decision: pick a counter number.
1. Numbered overview of all options, concealed and revealed.
2. For each option: full-size wide, close detail, and a playable opening (0:00 to about 0:09) with the pan and title.
3. The full first minute built with your recommended option, and one specific reason for the recommendation.
4. The five-food transition sample, plus the still pairs.

Use a horizontal 16:9 player with sound on when Dan presses play. Use a free port; 11037 and 11038 are taken.

## 4. Gates and delivery
- Edit slot first: `editcap.py acquire RA-36` on the M2. Both slots were busy with other jobs waiting on 2026-12-19, so expect a queue.
- Check hair clearance, counter continuity on every frame of the pan and both sides of every cutaway, joins, captions, and loudness (-14 LUFS, true peak at or below -1 dB).
- Reviews through `xreview`, following the newest entry in `Docs/rules/claude-review-budget.md` (2026-12-19: ads use direct Claude subscription Opus, plus Astra and Neon for picture and sound). No Fable.
- M2 traps from Round 2: an xreview started from launchd cannot read Extreme, so set `XREVIEW_TMP=/Users/danielrose/.absbyai-editroute/ra36/xr-tmp`. Set `XREVIEW_NATIVE_WINDOWS=1` so Neon can read the clip. A Claude 401 on the M2 means its sign-in token expired.
- AI images and clips use included subscription credits only. Archive every take, including rejects.
- Deliver: copy to `~/Movies/Videos to Review/AAG L01 AD R3 - first minute.mp4` on the M6 (verify SHA), run `notify_review.py`, set the queue to `draft_review`, update the board entry, release the slot with `--review`. Stop for Dan.

## 5. After Dan picks (not this round)
Carry the chosen counter through every shot, make its final reveal close-ups, then build the full ad with the standard All American Greens waving American flag end screen. Vertical, square and 1-minute versions follow.

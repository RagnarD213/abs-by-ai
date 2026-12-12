AD (All American Greens upsell video). Task name: `AAG Upsell 1 AD R3`.

# All American Greens Upsell 1: Pre-Paid Packs (WV-09): round 3 handoff (2026-12-12)

Written by the "AAG Upsell 1 AD R1/R2" Claude chat after Dan's round 2 review.

- **Model:** Codex GPT-6.3 Astra, High.
- **Mac:** the **M2** (Dan: "Tell the handoff to edit on the M2"). The job lives at `/Volumes/Extreme/_edit_work/WV-09` (Extreme is exFAT, so skip `._*` files). Work only there.
- **Reviews:** cross-family **Opus + Neon** (Dan: "We'll do Neon and Opus reviews on this"). This is `xreview.py --editor astra`, whose pair is exactly opus + neon.
- **Format:** one native 9:16 upsell (1080x1920, 29.97), Dan on green screen, 12/08 shoot, roll C1990. It is an AD: no organic channels, no extra formats.

## 0. Read first
- **Dan's round 2 notes, verbatim:** `/Volumes/Extreme/_edit_work/WV-09/r3/DAN_NOTES_R2.md`. Treat every line as an instruction.
- **The VSL decisions Dan wants carried into every upsell:**
  - The sheet: `~/ew/WV-08/r4/AAG_DECISIONS_R3_FOR_UPSELLS.md` (on the M6 it is `/Users/danrrose/ew/WV-08/r4/`).
  - Dan's VSL notes: `DAN_NOTES_R3_FULLDRAFT.md` in the same folder.
  - Copy both to the M2 if they are missing there.
- **How round 2 was built:** `r2/R2_PREP.md`. It covers the recipes, every fix, the R2e caption fix and the round 3 carry-in plan.
  - Builder: `r2/build/draft2.py`, which wraps `r1/build/draft.py`.
  - Timeline and captions: `r2/build/tl.py`.
  - Card timing: `r2/build/gtimes.py` and `placements.json`.
  - Graphics: `r2/graphics/recipe/gfx.py`.
  - Gate plan: `r2/gate/plan.json`.
  - Review page builder: `r2/review/build_page.py`.
- **Current master (R2e):** `r2/WV-09 R2 full 1080p.mp4`, sha256 `8ab084cf24addfd7d2b9270f4bcc00f0f1cdb5a3f111472d134aa35e2a766700`. Dan reviewed it on http://127.0.0.1:10919/.
- **Rules and skills:**
  - `Docs/rules/video-editing.md`, `ai-generation.md` and `ads.md`.
  - `.claude/skills/_shared/VIDEO-RULES.md` (top sections), `/ad-edit` and `.claude/skills/_shared/PRE-RENDER-APPROVAL.md`.
  - `CUT-CONTINUITY-QC.md`, `.claude/skills/_shared/cliplib/README.md` and `.claude/skills/_shared/veo/FLOW-RUNBOOK.md`.
- **The approved model for this format:** Great Again T Upsell 1 R5 at `/Volumes/Expansion/_edit_work/WV-04/round5/GAT Upsell 1 AD R5 - FINAL.mp4`. Its round 3 AI clips are in `/Volumes/Expansion/_edit_work/WV-04/veo/` (WATER, MORNING, SALAD, SOFA).

## 1. Locked by Dan (do not change)
- **Look and sound:** colour B, voice E (Dan kept it), the house green-screen key and the white kitchen.
- **Graphics style:** forest green and gold, with the T1 larger bold gold titles (Poppins Bold 48 px, letter spacing 1.5, stroke 0.6, RGB 229,200,134).
- **Kept from round 1:**
  - The CTA wording "Tap The Button Below / To Upgrade Your Order", with down chevrons.
  - "Instead Of $97".
  - The tiers card T1 (7:15).
  - K3 and K4.
  - The captions "coming" and "stay on".
- **Upsell-specific:** no mixing clip, no name card and no gray-shirt photo (all carried over from WV-08).
- **Captions:**
  - They stay burned over the full-screen cards, as in the approved template.
  - The R2e fixes stay: 3:51 "the stubborn belly" and 4:31 "know when our".
  - L111 "keep tumming" has one take only, and Dan chose the caption "coming".
- **Framing:** NEAR/FAR punches for camera shots. WIDE only while a top key-point card is on screen, with the card clear of Dan's hair by 40 px or more.

## 2. What round 3 delivers: options first, then the full render
Dan wants many options and will reject freely: "It's okay if I reject a lot of them, as long as we get what we need in the end." Follow `PRE-RENDER-APPROVAL.md`.

**Step A: options page, served on a NEW port on the M2 and verified on the M6.** It shows every candidate:
- AI clips as START/END frame pairs, through the frame gate and a `frame-reviewer` subagent per pair.
- Library and stock clips as playable previews in context.
- Each new graphic as a still plus a short motion preview.
- The counter options.
- One "pick" control per slot, and a single reply box.

Stop for Dan's picks, and release the edit slot while he reviews.

**Step B: build to Dan's picks.** Render, run all gates and the cross-family reviews, and deliver the R3 full cut.

### 2.1 Clip and graphic slots Dan named (film times are R2e)
| Slot | Time | Spoken line | What Dan asked for |
|---|---|---|---|
| S1 | 0:25.6-0:31.7 | L008 "I love hearing the stories of people who finally watched their stubborn belly fat come off and their bloating disappear." | Clips of people losing belly fat and bloating: the story they will live once they buy. |
| S2 | 0:31.8-0:34.2 | L009 "People who actually enjoy looking in the mirror again." | A **woman** enjoying the mirror again. |
| S3 | 0:34.2-~0:41 | L010 "...cruise through long work days and hard workouts with steady energy..." | A **man** cruising through a long workday and working out with energy. |
| S4 | 2:19.1-2:32 | L029-L032 water / dehydrated and cramping | Drinking water, then getting dehydrated (WV-04 has `WV04-R3-WATER-flow-t1.mp4`: check it first). |
| S5 | 2:32.7-2:39 | L034-L035 Corvette, gunk builds up in the engine | Gunk building up in a classic Corvette engine. |
| S6 | 2:39.0-2:41.6 | L036 "your engine is running clean" | The engine running clean. |
| S7 | 2:41.6-2:46 | L037 the watermelon scoop in seven seconds | Mixing the watermelon scoop, delicious, drinking it. **Reuse the WV-08 VSL clips once Dan approves them**: mixing M1 `~/ew/WV-08/r3b/mixing/motion/veo/MIX1-flow-t4L.mp4` (not yet approved) and the WV-08 R4 drinking clips (man and woman). Never duplicate them. |
| S8 | 2:46-3:00 | L038 bloating gone, stomach flattening, cruising past 2 PM | Clip options for each beat. |
| S9 | 3:08.6-~3:14 | L045 "The belly fat creeps back in..." | Belly fat creeping back in. **Close-ups of belly fat are allowed here**. Dan: an upsell is not under the ad-policy limits, so use real belly-fat close-ups to make the point. |
| S10 | same line, "...the lean, energized version of you slips away" | | The lean, energized version fading away, e.g. "that guy on the beach raising his arms that we use to illustrate the triumph scene", then a fade to black. Find that triumph clip (it is not in the clip library; look in the WV-08 VSL and Great Again T VSL/upsell builds and `07 AI Generation Source Archive`). Only if it does not exist, generate one. |
| S11 | 3:51.2-3:55.8 | L054 stubborn belly fat melting away | Clip or graphic options. |
| S12 | 3:55.9-~4:06 | L055 friends, family, co-workers asking | People noticing and complimenting. |
| S13 | 4:13.8-4:45 | L058-L063 scarcity | Clip and graphic options for scarcity. |
| S14 | ~4:43-4:47 (F1) | L065 "It can take 8 to 12 weeks" | "Something better" than the current restock card (text plus a numbered grid). |
| S15 | 4:45.6-~4:55 | L066 "We're sourcing 6,000 mg of organic wheatgrass..." | The All American Greens tub with the ingredients around it. Reuse the WV-08 R4 hero ingredient clip once approved; never duplicate it. |
| S16 | ~6:28-6:42 (O1) | L088-L090 offer | Options for a better offer graphic at 6:37. Keep the content Dan kept: 6 Tubs / $199 / Just $33 Per Tub / Instead Of $97 / Save $64 On Every Tub. The "Save $64" pill should become something less basic (VSL rule: no AI-drawn pills). |
| S17 | 8:20 | the join at film 500.42 s (L120 "...two options." into L121 "You can run out...") | Trim the small pause (about 0.55 s of silence, 500.24-500.82). Make it smooth: target a gap of about 0.25 s, no clipped word, no click. |
| S18 | end | after L130 | A **10-second full-screen CTA graphic** on the same waving American flag as the Great Again T end screen (`/Volumes/Extreme/_edit_work/RA-27/r9-horizontal/horizontal-end-screen.mp4` on the M6) and the WV-08 flag graphics. Text = Dan's kept CTA wording. |

### 2.2 Whole-video pass (Dan: "review this whole video, not just the timestamps I pointed out")
- Beyond S1-S18, propose further clip and graphic options anywhere a line can be shown rather than told. Aim for roughly 10 or more extra candidates.
- Keep it calm: no frenetic cuts, one idea at a time, and every insert held long enough to read.
- Re-judge every existing graphic against the VSL bar (below) and offer an upgrade where one falls short:
  - K1-K5 top cards and the CB checkbox card.
  - The F2 guarantee card.
  - The C01 and C02 CTAs.

### 2.3 The counter: a key creative decision, so give MANY options
- The same kitchen counter as the WV-08 VSL goes in front of Dan in **every camera shot**, from the first render of this round.
  - Use the VSL's counter plate and placement. If the VSL counter is not approved yet, build on its current candidate and say so on the page.
  - It must match across the NEAR, FAR and WIDE punch levels.
- Dan's ideas: one tub plus the mixed drink; a pyramid of the six-tub bundle plus the mixed drink; the pyramid plus drink with the green foods near it.
- Show at least 6 to 8 variants as stills at NEAR and FAR, and one WIDE with a top card. For example:
  1. One tub plus drink.
  2. One tub plus drink plus scoop.
  3. 6-tub pyramid plus drink.
  4. 6-tub pyramid plus drink plus ingredients.
  5. One tub plus drink plus ingredients.
  6. 3-tub stack plus drink.
  7. Bare counter (control).
  8. Tub plus drink on the other side.
- Constraints for every variant:
  - Real-looking: the real approved tub label (Watermelon), straight-on and readable, with a dark green drink.
  - Clear of Dan's hands and gestures, of the caption band, and of the C02 "Tap The Button Below" reminder in the last 70 seconds.

### 2.4 VSL decisions carried in (sheet section numbers)
1. **Transitions:**
   - Dan never shows on camera for a fraction of a second between two graphics or clips. Join them directly, or hold the camera at least 2.0 s.
   - No cut clips a word end.
   - Measure every shot length and inspect every join by eye, several passes, before delivery.
   - R2e measured clean (shortest visible camera piece 2.56 s; every join fades to -50 dB or below in the last 20 ms). New inserts must keep it that way.
2. **No basic "AI slop" full-screen graphics:**
   - No word lists, AI-drawn pills or text-only pages. Use a real-looking clip or photo with a short graphic on top.
   - Everything reads on a phone at 360p, with no microtext.
   - Products are straight-on, and chart bars sit on the axis.
   - Text holds long enough to read.
   - Give options. This applies to F1, O1 and F2.
3. **Flag look** for big statements and CTAs, and the 10 s end screen (S18).
4. Ingredients look real and appetizing (S15).
5. The man and woman drinking All American Greens (S7, reused from WV-08 R4).
6. **Guarantee F2 (5:43):**
   - The card text becomes "365-Day Money-Back Guarantee / On Unopened Tubs", with the new VSL gold seal (reuse it once approved).
   - Dan's spoken "full year" line stays as filmed.
7. The counter (2.3).
8. Reuse the WV-08 R4 assets once Dan approves them. Never duplicate them.

**Conflicts with Dan's own upsell picks: keep his upsell pick and flag it on the page.**
- The tiers card T1 stays (phone-readability check only).
- "Instead Of $97" stays.
- The CTA wording stays; the flag look changes only its background.

### 2.5 Words on screen
Codex does not write marketing copy (AGENTS.md).
- Every new graphic uses Dan's spoken words verbatim, the wording already on approved cards, or the exact text in this handoff.
- If a graphic needs other wording, put a visible `[TEXT NEEDED]` placeholder on the options page and name it in the report, so Claude can write it.
- No em dashes on screen.

## 3. Clip sourcing and generation
- **Search order:** the clip library first (`clip_library.py find ...`), then WV-04/WV-08 clips, then stock. AI generation comes only when nothing fits.
- **AI clips:**
  - Google Flow on Dan's included credits only. Verify the live balance and the displayed cost before submitting.
  - Each parallel Flow job gets its own Flow project.
  - START and END frames go together from the first step.
  - Any Google warning, CAPTCHA, verification or unusual-activity prompt: stop all Google work on both Macs and tell Dan.
- **Archive** every output (used, rejected, unreviewed) in `07 AI Generation Source Archive`. Register approved clips with `clip_library.py add`.
- **Labels:** AI imagery that could mislead viewers carries **"Dramatization - AI-generated animation"**.
- **People:** no recognizable real people. Dan's likeness only where a past approved clip already established it.

## 4. Edit slot, build and gates (on the M2)
1. **Edit slot:**
   - Run `python3 .claude/skills/_shared/editroute/editroute.py pick WV-09`, then `python3 .claude/skills/_shared/editcap/editcap.py acquire WV-09` on the M2.
   - Exit 3 means wait: verify the restart and tell Dan.
   - Release the slot when you stop for Dan's picks.
2. **Renders:** through `renderq.py run --group WV-09` (`--light` for gates). ffmpeg and ffprobe are at `Media/video_edit/bin/`.
3. **Gates on the final file:**
   - `audio_gate.py <file> --untreated audio/voice_E.wav.audio_untreated.json`. Tone fails, as on WV-04 R5. Explain it; don't "fix" Dan's chosen voice.
   - `watch.py <file> --plan <plan> --out <dir> --log <dir>/watch_pass.json`, then a FRESH subagent judges every image and you run `--judge`.
   - `deliver/gate.py <file> --format ad9x16 --plan <plan>`. Expected known fails: tone, coverage (should improve with the new clips) and splice_visibility on hidden take joins.
   - The `negative_events_scan` stamp has to match the final sha.
4. **Cross-family reviews (critical tier):**
   - Command: `xreview.py run /Volumes/Extreme/_edit_work/WV-09 --round 3 --video <file> --editor astra --tier critical --brief r3/R3-BRIEF.md --sha256 <sha> --title "All American Greens Upsell 1: Pre-Paid Packs"`. Opus and Neon both run.
   - Write `r3/R3-BRIEF.md` from `r2/R2-BRIEF.md`, updated with Dan's picks.
   - Fix every real defect they raise before delivery.
   - **Known Neon false alarm:** `xreview.py`'s alert pattern also matches Neon's own text ("WARNING" card, ffmpeg `-loglevel warning`), which kills the run and sets `agy.STOP` on both Macs. If it fires:
     1. Read Antigravity's own log (`~/.gemini/antigravity-cli/log/cli-*.log` for that run) for any real warning, suspension, verification or quota message.
     2. If there is any real one, stop all Google work and tell Dan.
     3. If there is none, record the evidence the way `r2/gate/AGY_ALERT_20261212.md` does, clear the stop on both Macs, and use `r2/gate/neon_run.py`. It keeps the hard stop for Antigravity's own error output, and it logs matches in Neon's answer instead of killing the run.
   - Astra's video reader failed twice on this 9-minute file, so Neon plus Opus is the right pair.
5. **Review page:** reuse `r2/review/build_page.py` (the style and the reply script).
   - Serve with `review_server.py <new port> <dir>` and verify on the M6 that the media Content-Length and the page text match.
   - Notify with `notify_review.py WV-09`.
   - Set the queue with `queue.py set WV-09 draft_review` on the M6, mirror it to the Edit Queue page, and update the board line.
6. Finish with the two-box wrap-up in chat, the review link first.

## 5. Done looks like
- **Step A:** the options page is live on the M2 and verified on the M6, with:
  - S1-S18,
  - the whole-video extras,
  - 6 to 8 or more counter variants,
  - the 365-Day F2 and the flag end-screen mockups.
- Every AI pair has passed the frame gate plus `frame-reviewer`. Everything is archived. Dan is notified and the slot is released.
- **Step B, after Dan's picks:** the R3 full cut is built to his picks, with the counter in every camera shot and the 8:20 pause trimmed.
  - All gates have run, with explanations for any known fails.
  - Opus and Neon have reviewed it, and their real defects are fixed.
  - The review page is live and verified on the M6, Dan is notified, and the queue and board are updated.

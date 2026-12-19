AD
# Handoff: RA-36 Round 3 for Codex: All American Greens L01 counter-title opening

- **Date:** 2026-12-18
- **Job:** `RA-36`, *All American Greens L01: Top 3 Superfoods That Detox Your Body*
- **Category:** `AD`, one 16:9 YouTube long ad (1920x1080, 30000/1001 fps, Rec.709). This round covers the first minute only (0:00 to 1:22.6, 2476 frames).
- **Chat name:** `AAG L01 AD R3`
- **Owner this round:** Codex (transferred from Claude session `ceeda2bc`, which stops editing RA-36). Dan chose Codex because the effect copies Codex's own VSL work.
- **Mac / workspace:** M2, `/Volumes/Extreme/_edit_work/RA-36/`. Round 2 build: `r2/`. Create `r3/` for this round. Never move the job mid-flight. From the M6 use `python3 .claude/skills/_shared/editroute/resume.py run RA-36 --need 8 -- <cmd>`.
- **Read first:** `AGENTS.md`, `Docs/rules/video-editing.md` (incl. "First-round realism for virtual counters", "Counter continuity in All American Greens ads", "All American Greens graphics: Tub Forest Green and Gold"), `.claude/skills/_shared/VIDEO-RULES.md`, `.claude/skills/ad-edit/SKILL.md`, `Handoffs/video-editing/00-RULES.md`.
- **Hard stop:** first minute only. Do not build the full film. Never upload, schedule or publish. Stop for Dan's Round 3 review.

## 1. Dan's Round 2 feedback (2026-12-18, verbatim)

> "I don't like the graphic that you put right at the beginning, at 3 seconds. I want you to replace that with a counter graphic. I want you to look at what Codex did in the VSL, where the camera appears to pan down and then it shows a graphic on the counter. I want you to do the same thing, but just make it the top 3 green superfoods you need to eat every day as a graphic on the counter, as the camera pans down at 3 seconds. On this graphic at 36 seconds, remove the pills, spirulina extract, zinc, and placebo-controlled.
>
> Everything else in that intro is looking good. Show me that counter graphic in the next round before building out the full film."

## 2. What to build

### 2a. Counter-title pan (the main task, Codex)
- **Replace** the Round 2 left-side opening card `hook3` ("3 / Top Green Superfoods / Help Detox / Every Single Day", frames 22 to 170, `r2/gfx/renders/hook3.mov`, built by `r2/gfx/plan.py` from `r2/gfx/src/forest-support.template.htm`). Remove it entirely.
- **Copy the VSL effect** from the approved *All American Greens VSL R12* opening (M6: `Codex Ad Videos/All American Greens VSL/All American Greens VSL - R12 - FINAL.mp4`, about 0:17 to 0:22): the camera tilts down so the marble counter fills the lower frame in front of the five towel-covered numbered dishes, the title sits on the counter in perspective as if printed on the stone ("The Five Most Powerful" small sans over "Detox Foods" large dark-green serif with underline), holds, fades, and the camera returns. Your VSL recipe: `/Volumes/Extreme/_edit_work/WV-08/r8/recipe/titles8.py`, `titles8rev.py`, `panprobe8*.py`, `r8/plan/title-projection.json` (poses from `r6 counter.py makezoom` / `fabric.py mat_zoom`). Use the style that shipped in R12.
- **Words (Dan's):** "Top 3 Green Superfoods You Need To Eat Every Day". Keep exactly these words (add none, drop none), Title Case, no em dashes. Same two-line hierarchy as the VSL: for example large "Top 3 Green Superfoods" with small "You Need To Eat Every Day", or the reverse. Pick one and say why.
- **Timing:** the pan down starts at about 3.0 s, on the spoken hook "Here are the top three green superfoods you should be eating to help detox your body every single day" (words 0.75 to about 5.5 s). Hold the title readable, then return up for the cut into the medium at frame 170 (5.672 s), or move that cut later if the move needs it. Keep the voice untouched.
- **Horizontal adaptation:** the VSL is 9:16; this ad is 16:9 with your RA-55 one-row counter (`r2/set/src`, `fabric.material(a,1884)`, assets `r2/set/assets/S0.png` 3840x2160, boxes W/M/N from RA-55 r6 `camera.py`). The pan needs counter surface below the current front edge and the title projected with the same camera. All five dishes stay covered (state `S0`) through the whole opening. No counter item may move, change or slide on camera.
- Dan's counter rule: show it on the actual footage, realistic, at full size and phone size. Recommend one version. Extra options are optional, not required: Dan asked to see "that counter graphic".

### 2b. Arsenic study card (Claude did this; verify it)
- Dan's "pills" are the two rounded tags on the arsenic card (frames 1037 to 1237, 34.6 to 41.27 s): "Spirulina Extract + Zinc" and "Placebo Controlled". Claude removed both in `r2/gfx/plan.py` (chip list now `[]`; with no tags the gold accent and result row move up to sit under the headline) and re-rendered `r2/gfx/renders/arsenic.mov` (done 2026-12-18 18:22, checked: tags gone, accent and result row directly under the headline). Use it as is; only re-check it in context. The spirulina photo, headline and "More Arsenic Cleared vs Placebo" row stay. Previous render kept as `r2/gfx/renders/arsenic_r2.mov`; previous script `r2/gfx/plan_v4_r2final.py`.

### 2c. Keep everything else from Round 2 exactly ("Everything else in that intro is looking good")
Round 2 delivered file: `r2/review/first_minute_r2.mp4`, SHA-256 `36fdad0dc0fab31e052400624fa129220adc4ef947c41d8a5b704d731c0661fa`, review page `http://127.0.0.1:11037/` (keep untouched; give R3 its own port, e.g. 11038). Astra and Neon SHIP on that file.
- Picture: `r2/comp/recipe/fm2comp.py` (house key plates from R1, colour A, RA-55 W/M/N boxes, `STEPS`, counter states S0/S1_food/S2_food; reveal cutaways `SPIR=(234,283)`, `SPROUT=(1343,1424)` from `r2/cut/recipe/cut16.py`, the VSL's own close-ups, sprouts card digit repainted to 2).
- Graphics: `r2/gfx/plan.py` (VSL study cards B_V062/B_V064/B_V072, every card holds to its cut, no exit fade).
- Captions: `r2/plan/captions.py` (Codex RA-55 style, raised to y=890 in wide shots, no flash at cuts). Recompute after any timing change; the opening's caption positions must clear the counter title.
- Audio: voice E plus your RA-55 music bed, `r2/audio/music.py` -> `r2/audio/mix.wav`. Do not change.
- Assembly: `r2/assemble.py` (frame-exact overlays, `-frames:v 2476`). QC: `r2/review/recipe/qc_r2.py`. Review page: `r2/review/recipe/build_page_r2.py`.

## 3. Gates and review
- Edit slot: `editcap.py acquire RA-36` on the M2 (Claude's slot is released after the arsenic render). Corrections with `editcap corrections` after each review attempt.
- Hair clearance, counter continuity on every frame of the move, joins, captions, loudness (-14 LUFS, TP <= -1 dB), still stretches only inside cards/reveals.
- xreview: Astra + Neon watch and listen; no Fable (Dan 2026-12-18). If you launch xreview from a launchd agent on the M2, set `XREVIEW_TMP=/Users/danielrose/.absbyai-editroute/ra36/xr-tmp` (GUI agents cannot read Extreme) and `XREVIEW_NATIVE_WINDOWS=1` (Neon's read_file reports the whole 40 MB clip as unavailable; the 35 s windows work). A Claude token 401 on the M2 means its stored sign-in expired.
- Deliver: R3 review page with the full first minute and a clear close-up section for the counter title, copy to `~/Movies/Videos to Review/AAG L01 AD R3 - first minute.mp4` on the M6 (verify SHA), `notify_review.py`, queue `draft_review`, board entry, release the slot with `--review`. Stop for Dan.

## 4. Next after Dan approves (not this round)
Full ad build with the standard All American Greens waving American flag end screen (Docs/rules/video-editing.md, 2026-12-18), then vertical, square and 1-minute versions.

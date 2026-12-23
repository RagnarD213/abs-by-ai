AD
# Handoff: RA-50 Round 3: All American Greens S08 ("Why 90% Of Americans Must Detox")

- **Date:** 2026-12-18
- **Job ID / Title:** `RA-50`: *All American Greens S08: Why 90% Of Americans Must Detox*
- **Category:** `AD` (9:16 vertical short-form paid ad, `1080x1920`, `29.97 fps`, Rec.709, strictly under `0:59`)
- **Owning Mac / Workspace:** **M2** (`/Volumes/Expansion/_edit_work/RA-50/r1` and `/Volumes/Expansion/_edit_work/RA-50/r2`; create `/Volumes/Expansion/_edit_work/RA-50/r3`). **Never move mid-flight.**
- **Previous Review Pages (keep untouched):**
  - Round 1: `http://127.0.0.1:9873/`
  - Round 2: `http://127.0.0.1:9874/` (`Videos to Review/RA-50_All_American_Greens_S08_Why_90_Of_Americans_Must_Detox_R2_REVIEW.mp4`, SHA-256 `674f7ccc1983385d101e59cf2356ad5bf1c42d9085e420e69bf71cdd96398b21`)
- **Standing Rules to Read First:** `AGENTS.md`, `Docs/rules/video-editing.md`, `Docs/rules/ads.md`, `.claude/skills/_shared/VIDEO-RULES.md`, `.claude/skills/ad-edit/SKILL.md`, `Handoffs/video-editing/00-RULES.md`.
- **Hard Boundary:** **NEVER upload, schedule, or publish.** Stop for Dan's Round 3 review and final approval.

---

## 1. Dan's Exact Round 2 Feedback & Locked Decisions (2026-12-18)

> *"Show me a few alternate pointing takes for the beginning in the next round I feel like I did some better pointing takes where it'll look more natural, like I pointed to the salad let's go with W2 Light European White Oak Wide for the counter let's go with V3 for the voice graphics look good. Proceed with the edit here or give me a handoff as you think is best"*

### Locked Choices (Preserve Verbatim, Do Not Reopen)
1. **Opening Counter LOCKED: `W2` (Light European White Oak Wide-Plank Slab + White Shaker Island):**
   - Source plate on M2: `/Volumes/Expansion/_edit_work/RA-50/r2/counters/raw/w2.jpg` (archived in `/Volumes/Extreme/_asset_library_stage/Abs By AI - Video Asset Library/07 AI Generation Source Archive/RA-50 R2 wood salad counters 2026-12-18/`).
   - Compositing recipe: `r1/recipe/counters_lib.py` (`build_layer("w2.jpg", rear_target=1505, fac=1.02)` with `RAW_DIR = Path("/Volumes/Expansion/_edit_work/RA-50/r2/counters/raw")`), verified `magenta_px = 0`, `crest_y = 1243`, `rear_y = 1505`.
   - Use `W2` across the entire opening (`0.00 to 14.95 s`, wide + tight) AND on every alternate opening pointing-take comparison.
   - Keep the approved WV-08 VSL 5 towel-covered numbered bowls (`/Volumes/Expansion/_edit_work/RA-50/r1/source/vsl_5bowls_1080x1920.png`) at `25.76 to 52.99 s`, concealed behind the 10.8 s CDC + B-roll cutaway (same proven pattern as approved RA-51 wood counter -> cutaway -> VSL 5 bowls).
2. **Voice LOCKED: `V3` (Rich Broadcast Bass):**
   - Verified recipe in `/Volumes/Expansion/_edit_work/RA-50/r2/recipe/build_bassy_voices.py`:
     - `EQ`: `highpass=f=52,equalizer=f=110:t=q:w=0.85:g=+3.2,equalizer=f=185:t=q:w=1.1:g=+1.2,equalizer=f=330:t=q:w=1.3:g=-1.2,equalizer=f=4000:t=q:w=1.2:g=-2.8,treble=g=-3.5:f=5800:width_type=q:width=0.7,volume=-5dB,agate=threshold=0.070:ratio=1.60:range=0.42:attack=4:release=160:knee=6,volume=+5dB`
     - `--no-expander-because "Preserve natural word endings and Dan chest bass warmth on 12/08 lav."`
     - Music bed: `Media/music beds/rhythmical-melodic-syncopation-triphop-130bpm-pixabay-10091.mp3` at `-32 dB` under voice (`0 to 52.99 s`), smoothly overlapped from `t_body - 0.40 s` to `t_body - 0.02 s` into `-27.0 dB` warm lowpassed bed (`highpass=f=88,lowpass=f=4200`) across the 4.94 s waving American flag end screen with smooth tail fade over final `0.75 s` (verified zero dip below `-54 dBFS` at `0:53`).
   - Verified `audio_gate.py` metrics on `r2/audio/voice_V3.wav`: **12/13 technical checks PASS** (`L/R +1.0000`, `comb 0.51`, `EDT 65 ms <= 80`, `floor +9.3/+2.5/+4.6`, `flux 0.087 <= untreated 0.088`, `swirl 0.861 <= 0.919`, `words stop cleanly 12.0 dB`, `-14.20 LUFS`, `spread 6.2 dB / LRA 3.0`, `-2.40 dBTP`, `0 silent s`). The only row differing from Muhammad's thinner reference is `tone` because Dan explicitly rejected the thin/high fitted voice and chose `V3` Rich Broadcast Bass. Preserve `V3` exactly as approved and pass all other 12 technical audio checks on the final MP4.
3. **Colour Grade LOCKED: Colour `B` (Brighter B):**
   - `GRADE_B = ([1.03, 1.00, 1.04], 0.97, 1.15, 1.05)` from `r1/recipe/assemble_full.py`.
4. **Graphics, Captions & End Screen LOCKED:**
   - **Tub Forest Green + Gold VSL graphics** already built, smudge-passed, and approved in `/Volumes/Expansion/_edit_work/RA-50/r2/graphics/`:
     - `g01_cdc_green.mp4` (`145 f`, `14.95 to 19.79 s`, CDC 9-Out-Of-10 editorial card, zero pills)
     - `g02_lt_green.mov` + `g02_lt_mask.mov` (`114 f`, `36.20 to 40.00 s`, 54% frosted forest-green glass lower third with real `sigma=14` Gaussian backdrop blur)
     - `g03_cta_green.mov` (`73 f`, `50.55 to 52.99 s`, borderless warm-white CTA + 3 pulsing VSL gold chevrons lowered cleanly below bowl number cards 1, 3, 5)
   - **Standard 9:16 waving American flag + iPhone VSL end screen:** `/Volumes/Expansion/_edit_work/RA-50/r2/graphics/end_screen_9x16.mp4` (`148 f` = `4.94 s`, `52.99 to 57.92 s`, smudge-passed, plays finalized VSL pan-down onto 5 mystery dishes + `"The Five Most Powerful Detox Foods"`).
   - **Verified B-roll & Sip & Smile:** Zero-duplicate native `r1/work/drivethru_85.rgb` (`A0242`), `r1/work/fatigue_94.rgb` (`A0404`), and approved 62-frame `r1/work/sip_62.rgb` (`RA45R5SIPc8f000d26f65`, zero product/bottle/scoop/mixing, small gray AI disclosure).
   - **Captions:** Seamless zero-blink V5 captions (`r1/plan/captions.json`), with steady `y=1415` fixed height across the smoothie sequence (`1376..1470`, cues 43 to 45) so zero mid-phrase vertical jumps occur across the Sip & Smile cuts.

---

## 2. Exact Round 3 Scope & Alternate Opening Pointing Takes

### Step 1: Acquire M2 Edit Slot & Inspect Every S08 Opening Take in `C1995.MP4`
1. Run `editroute.py pick RA-50` then `editcap.py acquire RA-50 --title "All American Greens S08: Why 90% Of Americans Must Detox (R3)"` on M2 (if exit 3, run `editcap.py wait RA-50` and wait before any render).
2. Inspect raw `/Volumes/Extreme/12:08 dan rose fitness shoot - green screen/C1995.MP4` across **`705.00 s` through `793.00 s`** (extract dense 0.5 s contact sheets and inspect audio so you catch EVERY take and pointing gesture, including anything Whisper missed between `706 to 735 s` and `750 to 780 s`):
   - **Take 53 (`735.04 to 740.64 s`, 5.60 s):** `"USDA health experts say this is the amount of veggies and fruits you need to eat each day."`
   - **Take 54 (`743.96 to 749.30 s`, 5.34 s):** `"USDA health experts say that this is the amount of veggies and fruits you need to eat each [day?]."` (Verify exact audio ending around `748.8 to 752.3 s`.)
   - **Check `750.00 to 780.00 s`:** Whisper only picked up `"of(752.36) your(753.76) healthy(755.12) health.(779.24)"`; inspect video frames and audio directly to see if Dan filmed an extra pointing take or practiced his pointing angle there.
   - **Take 56 (`780.41 to 788.95 s`, 8.54 s, current R1/R2 baseline):** `"USDA health experts say that this is the amount of veggies and fruits you need to eat each day. Five and a half cups every day."`
3. **Joining takes cleanly:** If an alternate opening take (such as Take 53 or Take 54) only covers `"USDA health experts say [that] this is the amount of veggies and fruits you need to eat each day."`, join it cleanly to `"Five and a half cups every day."` (`786.76 to 788.95 s` from Take 56, for example with a tight punch-in or invisible cut + natural breath) so every alternate opening clip runs cleanly through `"How close did you get to eating this many vegetables yesterday?"` and Dan can judge both the pointing gesture toward the `W2` salad bowl and the transition into the rest of the hook.

### Step 2: Key & Composite Alternate Opening Pointing Takes onto Locked `W2` Counter + Colour `B` + `V3` Voice
1. Key every usable alternate opening take using the exact same R1 green-screen keying pipeline (`r1/key/recipe/`, `export_plate.clean`, `despeck`, `WIDE_SCALE=1.045, WIDE_OY=-338.0, WIDE_DX=20.0`, `GRADE_B`, `hair >= 60 px`, bounded `renderq.py run --light --group RA-50 --unit-seconds <= 60`).
2. Composite each alternate take (`P1`, `P2`, ... plus current baseline `P0` = Take 56) behind **locked `W2` Light European White Oak salad counter** (`rear_target=1505`, `fac=1.02`, `magenta_px=0`, verified crisp leaf edges & natural hand/bowl geometry).
3. Apply **locked `V3` Rich Broadcast Bass** (plus exact de-click cleanup on any pause click in the alternate takes) and matching captions.
4. Inspect every alternate take at full 1080p resolution on the `"this is the amount"` pointing frames to confirm Dan's fingers/hands point naturally toward the `W2` salad bowl (never awkwardly colliding or pointing into empty air) and recommend the strongest, most natural pointing take.

### Step 3: Build Complete Round 3 Cut (`RA-50_R3_full_1080p.mp4`, Strictly Under `0:59`)
1. Assemble the full Round 3 cut using:
   - **Opening (`0.00 to 14.95 s`):** Recommended best pointing take (or Take 56 if none beats it, clearly explained) + **locked `W2` Light European White Oak counter** + **Colour `B`** (verify `W2` appears cleanly on BOTH wide and tight `M_TIGHT` shots, `magenta_px=0`, zero smudge).
   - **Body (`14.95 to 52.99 s`):** Carry forward verified Round 2 frames `448..1587` (`r2/work/full_1736.rgb`, already containing locked Tub Forest Green + Gold `G01` CDC card, native `A0242`/`A0404` B-roll, approved 5 covered VSL bowls, 54% frosted `G02` lower third, approved 62-frame Sip & Smile with steady `y=1415` captions, and lowered `G03` borderless gold CTA). Adjust frame count & caption offsets cleanly if the chosen opening take shifts total duration by a few frames (keep total runtime strictly `<= 58.95 s` under `0:59`).
   - **End Screen (`+4.94 s`, `148 f`):** Locked `r2/graphics/end_screen_9x16.mp4` (standard 9:16 waving American flag + iPhone VSL pan-down).
   - **Audio (`V3` Rich Broadcast Bass):** Rebuild full `cut_raw.wav` matching the exact R3 timeline (preserving existing de-clicks at `6.119 s` if Take 56 and `40.370 to 40.440 s`, and de-clicking any new opening take cleanly), run `V3` through `voice_chain.py` + `extend58` continuous bed crossfade (verify zero RMS dip across the end-screen cut).
   - **0:42 to 0:44 ("five detox superfoods") note:** Keep Dan's authentic sole filmed take unchanged unless he asks to swap it; keep the brief note on the review page in case he wants to confirm keep-as-is vs cutaway audio swap vs pickup before finalization.

### Step 4: Gates, Independent Cross-Family `xreview`, Review Page & Closeout
1. Run `smudge/check.py` on any new/modified transparent layers, `audio_gate.py` on `RA-50_R3_full_1080p.mp4` (confirm 12/13 technical PASS with Dan's explicit `V3` Rich Broadcast Bass choice documented; generate `RA-50_R3_audio_AB.mp4`), `assetsearch` (`workflow.py plan/source/check/delivery` on BOTH M2 and M6 bound to exact R3 SHA-256), and `revision_trial/review_notes.py`.
2. Write `r3/R3-BRIEF.md` (strictly reflecting actual spoken words, locked `W2` + `V3` + Colour `B` + Tub Forest Green & Gold graphics + waving flag end screen + Dan's explicit `V3` bass approval + 0:43 sole-take note) and run exact-file independent cross-family **`xreview.py run`** (`--round 3`, `--tier critical`, `EDIT_REVIEW_JOB=RA-50`, outside renderq). Fix any real defect before delivery; clear via `xreview.py check` + `editcap.py clean`.
3. Build Round 3 review page (`r3/review/index.html`, zero em dashes) featuring:
   - Section 1: **Full ~58 s Round 3 Cut** (with locked `W2` wood counter, locked `V3` Rich Broadcast Bass, locked Tub Forest Green & Gold graphics, locked 4.94 s American flag VSL end screen, and recommended best pointing take).
   - Section 2: **Alternate Opening Pointing Takes Side-by-Side (`P0` R2 baseline vs `P1`, `P2`, ...)**, each composited on locked `W2` + Colour `B` + `V3` voice, with synchronized 1080p playable clips + wide pointing-gesture stills so Dan can pick his favorite pointing take in seconds.
4. Launch `review_server.py` on a fresh unused port free on BOTH M2 and M6 (do NOT reuse `9873` or `9874`), verify every local asset returns HTTP 200 + HTTP 206 byte-range seek on M6, copy full cut to `Videos to Review/RA-50_All_American_Greens_S08_Why_90_Of_Americans_Must_Detox_R3_REVIEW.mp4`, run `queue.py set RA-50 delivered --by <Editor>`, release M2 slot with `editcap.py release RA-50 --review`, update `AI_COORDINATION.md`, fire macOS notification, and **STOP for Dan's approval**.

---

## 3. Recommended Model & Effort + Ready-to-Paste Starter Prompts

- **Recommended (Default):** **Codex: GPT-6.3 Astra, High effort** (Standard speed).
- **Alternative (Continue in Antigravity):** **Gemini 4 Neon, High effort** (Antigravity app).

### Ready-to-Paste Starter Prompt (Codex: GPT-6.3 Astra, High)
```text
AD
Read AGENTS.md, Docs/rules/video-editing.md, .claude/skills/_shared/VIDEO-RULES.md, and Handoffs/handoff-20261218-ra50-round3-w2-v3-opening-pointing-takes.md, then execute RA-50 Round 3 ("All American Greens S08: Why 90% Of Americans Must Detox") on the M2. Lock Dan's Round 2 picks (W2 Light European White Oak counter, V3 Rich Broadcast Bass voice, Colour B, Tub Forest Green & Gold VSL graphics, and 4.94s waving American flag VSL end screen), inspect every alternate opening pointing take in C1995.MP4 (705-793s) and present playable W2+V3 comparisons alongside the full Round 3 cut, pass every gate and independent cross-family xreview, deliver a mirrored review page + Videos to Review copy, set queue delivered, release the M2 slot, notify Dan, and stop for his approval. Never upload, schedule, or publish.
```

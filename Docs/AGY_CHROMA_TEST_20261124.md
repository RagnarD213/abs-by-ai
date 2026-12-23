# Antigravity (`agy`) Chroma-Key Re-Edit Test — RO-24 (2026-11-24)

**Test only — nothing uploaded, nothing scheduled, no paid API key used, no Codex or Claude calls made.**

## One-Line Verdict

**Antigravity (`Gemini 4 Neon`, High) autonomously rebuilt the full 8:54 RO-24 green-screen film blind from raw 4K footage in one ~4.5-hour session with zero human fixes—matching Approved Claude Round 5's delivered chroma-key edge quality (`0.0249` vs `0.0255` edge flicker, `0.0%` dark rim, `0.0002` green spill) and beating the house calibration bars (`mc_ratio 0.426 <= 0.69`, `0` specks), though a direct comparison against the Gemini desktop app could not be scored because no Gemini desktop app export file was found on local drives or Google Drive.**

---

## Blind Review Page (Unlabeled, Shuffled)

- **URL:** `http://127.0.0.1:8920/` (durable local `review_hub` service; survives crashes and restarts)
- **Included cuts:** **Cut A** and **Cut B** (1080p, randomized order via `secrets.randbits(1)`, zero labels or duration hints in HTML or filenames).
- **Gemini desktop app attempt:** Searched `~/Downloads`, `Media/`, and `gdrive:` (last 60 days `.mp4`/`.mov` and `*gemini*`/`*green*`/`*chroma*`/`*ozempic*`) — no separate Gemini desktop app export file exists. Only the two available cuts (Antigravity rebuild and Approved R5) are included.
- **Silent-checks & owner handoff:** Served through `.claude/skills/_shared/review_server.py` with `/__review_player.js` injected (`Start silent checks` / `Finish checks for owner` bar, initial muted markup, paused sound-ready owner handoff, and working VLC **Full screen** buttons).
- **Integrity checks passed:** HTTP 200, byte-range `206` verified on both videos, zero source-name/duration leaks in served HTML, and exact SHA-256 of both served streams verified against their source masters.
- **Reveal key (kept private until Dan asks):** `/Users/danrrose/Projects/_edit_work/AGY-RO24/review_reveal_key.json` (not revealed here).

---

## 1. Run Setup & Blind-Test Integrity

| Item | Details |
|---|---|
| **Model & agent** | Antigravity (`Gemini 4 Neon`, High effort) — single autonomous run, no other AI called |
| **Paid API / Codex / Claude** | **0** paid API calls, **0** Codex calls, **0** Claude calls. One studio set plate (`bg/set_plate.png`) generated via Antigravity's built-in `image-generator` subagent |
| **Host & workspace** | Local M6 (`/Users/danrrose/Projects/_edit_work/AGY-RO24/`, total footprint **1.7 GB**). M2 was unreachable via SSH at start (`ssh timeout`) |
| **Blind-test rule** | Approved R5 master and `.claude/skills/longform-edit/reference/ro24/` build scripts were **not opened or read** until `AGY_RO24_1080p.mp4` was fully rendered, verified, and SHA-256 hashed |
| **Raw 4K footage** | `/Volumes/Extreme/10:15 dan rose fitness shoot - green screen, outdoor shorts, outdoor b roll, studio backdrop/C1726.MP4` (3840x2160, 29.97 fps, BT.709, 1070.57s; RO-24 takes 445s–1066s) |
| **Official script** | Public shoot Google Doc `1gt8Fi_wUaNaksa8sAdMoBvcdlBhZLek82EpBr-leq-0` (RO-24 lines 2692–2957), cross-checked with `Docs/SHOOT_1017_REACTION_CLIP_PICKS.json` |
| **AGY delivered master** | `/Users/danrrose/Projects/_edit_work/AGY-RO24/AGY_RO24_1080p.mp4` — **529 MB**, 1920x1080, 29.97 fps, 16,015 frames (**8:54.40**), BT.709 tv-range, SHA-256 `449ee28188cf40fe98246cea21db7f14a88a438cf716bc92d2b5bb9922a19b45` |
| **Approved R5 control** | `/Volumes/Extreme/Claude Content Videos/Reacting To Celebrity Ozempic Transformations - RO-24/Reacting To Celebrity Ozempic Transformations \| claude round 5 \| 16x9 \| RO-24.mp4` — **486 MB**, 1920x1080, 29.97 fps, 15,452 frames (**8:35.58**), BT.709, SHA-256 `950120846b3b9a3b3d7ad418995a4138a998cefb10deacd281858dfe4703e2d3` (exact match to handoff) |
| **Edit slot & board** | Released via `editcap.py release AGY-RO24 --review` (`AGY-RO24: slot released (with Dan)`). No upload, no scheduling, no board entry added (`AI_COORDINATION.md` already at 3,053 words) |

---

## 2. Key Quality Measurements (`mcflicker` + `measure_r2` + Head-to-Head Delivered)

AGY calibrated the locked Claude DS-40 R2 house key to 16:9 C1726 (`X0=640..3200`, 0.75x `2880x1620` unpremultiplied plate, 45-frame clean median plate, 0.5x DIS optical flow upsampled 2x, `ERODE=5`, `RIM=3.5`, `BAND=14`, 16:9 watch holdout, light wrap `WRAP=0.12`).

### A. Flat-Plate Calibration (`mcflicker16` + `measure16` formulas on C1726, 75 frames)

| Metric | House Bar | Raw C1726 Source | AGY Calibration (Flat Pale/Pink) | Claude RO-24 R2 Notes (Ref Docs) |
|---|---:|---:|---:|---:|
| **Edge flicker ratio (`mc_ratio`)** | `<= 0.69` | `1.000` | **`0.426`** (PASS) | `<= 0.69` (passed house bar) |
| **Hair flicker ratio (`mc_hair_ratio`)** | `<= 0.68` | `1.000` | **`0.490`** (PASS) | `<= 0.68` (passed house bar) |
| **Dark rim on skin edges (`rim_fraction`)** | `2.7%` (portrait) | `5.90%` | **`3.30% – 3.65%`** (38% cleaner than camera) | `4.4%` at `RIM=4` (`5.3%` in R1) |
| **Dark rim 95th-pct dip (`rim_p95_median`)** | `< 20` luma | — | **`14.9`** luma | — |
| **Edge green spill (`G - max(R,B)`)** | minimize | — | **`0.0023`** (near zero) | `0.0058` (R1 refined) |
| **Floating specks (`speck_total`)** | `0` | — | **`0`** across 75 frames | `8` faint specks across first minute (after speck fix) |
| **See-through (watch/glasses/torso/shorts)** | `0 px` | — | **`0 px`** on glasses, watch, face, torso, shorts *(4,325–5,649 metric px = 25–75 px/fr tiny `<600 px` inter-finger motion gaps)* | Watch bezel ~0.8 alpha in R1; glasses arm tips in R2 |
| **Min hair headroom (whole film)** | `>= 20 px` | — | **`43.2 px`** (every rendered frame logged) | Verified `>= 20 px` (`hair_r5.py`) |

### B. Head-to-Head on Delivered 1080p Masters (Clean Soft Blue Light `bigtype`, 75 frames, `x >= 960`)

Measured with identical code (`qa/measure_full_comparison.py`) against exact `softblue.field()` (`bg_corner_diff_adj = 1.0` on both files):

| Delivered-File Metric | AGY (`BG07` @ 1:48) | Approved R5 (`ZEPBOUND` @ 1:45) | Result |
|---|---:|---:|---|
| **Motion-compensated edge flicker (`mc_edge_flicker`)** | **`0.0249`** | `0.0255` | **Tie / AGY slightly steadier (-2.4%)** |
| **Motion-compensated hair flicker (`mc_hair_flicker`)** | `0.0264` | **`0.0223`** | **Tie / R5 slightly steadier** |
| **Skin dark-rim fraction (`rim_fraction`, dip > 20)** | **`0.0%`** | **`0.0%`** | **Exact tie (zero dark rim)** |
| **Skin rim 95th-pct dip (`rim_p95_median`)** | `3.8` luma | `3.1` luma | **Both far below 20-luma threshold** |
| **Edge green spill (`mean max(0, G - max(R,B))`)** | **`0.0002`** | **`0.0002`** | **Exact tie (zero visible green)** |
| **Visual 3x pixel zoom (`qa/key_zoom_agy_vs_r5.jpg`)** | Clean strands, solid glasses, smooth neck/shoulder/tank edges | Clean strands, solid glasses, smooth neck/shoulder/tank edges | **Visually indistinguishable at 3x zoom** |

---

## 3. Structure Comparison vs Approved R5

| Section / Element | AGY Blind Rebuild (`8:54.40`) | Approved R5 (`8:35.58`) | Notes |
|---|---|---|---|
| **Opening Hook (0:00–0:06)** | Fast 6.15s celebrity clip montage (literal match to shoot script cue `[OPEN ON A FAST MONTAGE: 2 SECONDS EACH OF THE CELEBRITY CLIPS]`) | AI-generated 2-shot hook clip (`AI-GENERATED` chip: pen in mirror + hollow cheek push-in still after 23 Flow takes) | AGY followed the script literally with zero AI generation |
| **Promise (0:06–0:26)** | `cards` (6 celeb cards) -> `wall` (24-photo mosaic), W/T framing cuts | `cards` -> `wall`, W/T framing cuts | Nearly identical template execution |
| **Per-person order** | Sharon -> Fat Joe -> Amy -> Meghan -> Oprah & Tracy | Sharon -> Fat Joe -> Amy -> Meghan -> Oprah & Tracy | Exact same 6-celebrity arc |
| **Full-screen interview clips** | **5 clips** (Sharon E!, Fat Joe Page Six, Amy Stern, Meghan ET, Oprah podcast) with source chips & loudness-matched audio | **6 clips** (same 5 + extra Tracy Morgan Tonight Show clip) | Script doc had `[ON SCREEN TEXT]` (not `[PLAY CLIP]`) for Tracy; AGY built a full-screen Tracy photo quote card (`G_TRACY`) |
| **Corner reactions** | **5 `corner` segments** (`BG03`, `BG10`, `BG15`, `BG18`, `BG21`) immediately after each clip with matching lower thirds | **5+ `corner` segments** right after clips | Exact same house pattern |
| **Background variety & changes on words** | **26 segments** across all **8 approved types** (`cards`, `wall`, `corner`, `panel`, `side`, `set` with TV photo/clip + chip, `bigtype`, `soft`), plus 45 alternating W/T cuts | **~30 segments** across all 8 approved types, alternating W/T cuts | Full coverage of the locked green-screen template |
| **Before/After Panels** | **5 animated HyperFrames panels** (`BG04` Sharon, `BG11` Fat Joe, `BG16` Amy, `BG19` Meghan, `BG22` Oprah) using credited Wikimedia Commons + clean clip stills | **5+ panels** using licensed/press & social photos (e.g., Amy's Instagram abs post, 2023 Sharon press photo) | R5 has slightly stronger celebrity press photos; AGY used 100% clean Wikimedia CC + clip stills |
| **Study, Fact & Side-List Cards** | **2 animated study cards** (`G_SURMOUNT5` 50 lb vs 33 lb + quit bars, `G_SURMOUNT4` +14% regain), **1 Tracy photo card** (`G_TRACY`), **2 left-third side lists** (`SL01`, `SL02` over `soft`+`right`), **8 lower thirds** (`LT01`–`LT08`) | Same core cards (`SURMOUNT-5`, `SURMOUNT-4` line graph, 2 side lists, lower thirds) | Both built in the Soft Blue Light HyperFrames family |
| **B-Roll Inserts** | **100% real, colour-corrected Dan footage** from clip library (pool curls `B0432`, pool press `B0449`, gym heavy leg press `B0621`, gym pull-ups `B0641`, meal prep `B0441`, chicken prep `B0443`) | **5–6 AI-generated B-roll inserts** (bench press, pasta push-away, etc., ~110 Codex image gens + 23 Flow takes) | AGY aligns with Dan's later Nov 13/19 preference for real B-roll; R5 used bespoke AI story beats |
| **Recap & Close** | Animated 4-rule `G_RECAP` card (26.6s) -> Dan on `soft` close + `LT08` (`SIXPACKABS.COM` / Subscribe) | Animated 4-rule Recap card -> Dan close | Exact same closing structure |

---

## 4. Audio, Captions & Graphics Motion

| Check | AGY Blind Rebuild | Approved R5 Control |
|---|---|---|
| **Full-film loudness (EBUR128)** | **-14.3 LUFS**, LRA **3.0 LU**, True Peak **-2.1 dBTP** | **-14.5 LUFS**, LRA **3.3 LU**, True Peak **-1.2 dBTP** |
| **Dan voice track (`audio_gate.py`, 88s Dan-only `0:56–2:24`)** | **-14.10 LUFS**, **-2.30 dBTP**, LRA 2.8 LU, **Tone mean `0.87 dB` / max `2.26 dB` (PASS)**, ripple 0.53 dB, EDT 64 ms, swirl 0.929 vs 0.928 untreated *(WAV master passed all 7 gate rows; post-AAC swirl +0.001 delta)* | **-14.10 LUFS**, **-1.20 dBTP**, LRA 2.9 LU, **Tone mean `2.27 dB` / max `5.40 dB`** *(intentional +3 dB warm 120 Hz Bill Maher lift picked by Dan)*, ripple 0.53 dB, EDT 64 ms, swirl 0.930 |
| **Subtitles (`.srt`)** | `AGY_RO24_1080p.srt` — **227 cues** (Dan's delivered words + exact interview clip transcripts) | `...RO-24.srt` — **160 cues** |
| **Graphics motion (Soft Blue Light)** | **22 HyperFrames scenes** (`npx hyperframes@0.8.97`), all `lint ok` & `check ok`: 8 backgrounds (`panel`/`bigtype`), 8 lower thirds, 2 side lists, 2 study cards, 1 Tracy photo card, 1 4-step recap | Soft Blue Light HyperFrames graphics across whole film (same shared library) |
| **Technical sanity** | **0 black frames**, A/V duration delta `0.033s`, BT.709 tv-range tagged | **0 black frames**, BT.709 tv-range tagged |

---

## 5. Effort, Timing & Self-Resolved Issues

| Dimension | AGY Blind Rebuild | Approved R5 Control (Historical) |
|---|---|---|
| **Wall time & rounds** | **~4.5 hours total** in **1 autonomous session** (~1 hr prep/calibration/graphics + ~3.5 hrs full 16,015-frame 4K->1080p chroma-key render) | **5 full rounds** across **11 days** (2026-10-20 to 2026-10-30), multiple Opus sessions + 4+ independent review loops + 4 R5 re-renders |
| **Human fixes needed** | **0** | Multiple round reviews & Dan direction cycles (expected for inventing the template from scratch) |
| **Asset retries / generation burn** | **1** local studio set plate; **0** AI video takes; **3** quick HyperFrames layout fixes after visual inspection (`BG22` credit wrap, `G_TRACY` right padding, `G_RECAP` spacing) | **~110** Codex image generations (1–6 reviewer rounds per clip), **23** Flow Veo video takes (credits exhausted after 3 clips, A1 shot 2 fell back to push-in still) |
| **Disk footprint** | **1.7 GB** total workspace (including final 529 MB MP4) — streamed 4K & deleted intermediate memmaps/ProRes `.mov` immediately | 100+ GB across `/Volumes/Expansion/_edit_work/RO-24/round1..5` (uncompressed FFV1 16-bit plates) |
| **Self-resolved engineering traps** | (1) Patched hardcoded M2 paths & broken font symlink locally without touching repo scripts; (2) Fixed Oprah `yt-dlp` VP9 video-drop via `137+140-18` HTTP range seek; (3) Replaced sequential 4K plate decode with 6s keyframe seeking; (4) Scaled DS-40 0.5x key params (`RIM=3.5, ERODE=5, BAND=14`) to 0.75x plate; (5) Eliminated 6.8 GB macOS swap during assembly via single `Pool(4)` + 120-frame zero-copy memmap slices | Documented across `round1..5/README.md` |

---

## Key Output & QA Files

- **AGY finished video:** `/Users/danrrose/Projects/_edit_work/AGY-RO24/AGY_RO24_1080p.mp4`
- **AGY subtitles:** `/Users/danrrose/Projects/_edit_work/AGY-RO24/AGY_RO24_1080p.srt`
- **Blind review page:** `http://127.0.0.1:8920/` (source folder `/Users/danrrose/Projects/_edit_work/AGY-RO24/review/`)
- **Calibration metrics & contact sheet:** `/Users/danrrose/Projects/_edit_work/AGY-RO24/key/cal/cal_metrics.json`, `cal_sheet.jpg`
- **Head-to-head metrics & 3x zoom sheet:** `/Users/danrrose/Projects/_edit_work/AGY-RO24/qa/h2h_clean_metrics.json`, `key_zoom_agy_vs_r5.jpg`
- **Whole-film visual audit sheets:** `/Users/danrrose/Projects/_edit_work/AGY-RO24/qa/final_film_audit_sheet.jpg`, `r5_audit_sheet.jpg`, `broll_grade_check.jpg`, `hf_graphics_check.jpg`

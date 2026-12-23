# `_shared/deliver` — the one delivery gate

For an interactive edit append `--xreview JOB --round N --editor MODEL --brief APPROVED_PLAN` to the full gate command. The independent [xreview round](../xreview/README.md) starts only after the technical PASS and release of the render slot. Use `xreview.py check` before showing the file. Queue runners start xreview themselves and use the unchanged technical gate command.

One gate. All six video skills. Run on the **delivered file**, never on the build plan.

```bash
python3 .claude/skills/_shared/deliver/gate.py <file> --format <fmt> --plan plan.json
python3 .claude/skills/_shared/deliver/gate.py --audit        # every format answers for every row
python3 .claude/skills/_shared/deliver/gate.py --plan-keys    # what plan.json may contain
```

Formats: `ad9x16` · `ad16x9` · `ad1x1` · `longform` · `short` · `organic9x16` · `website` · `exercise-demo` · `exercise-demo-real`.

`exercise-demo-real` (2026-11-09) is a NEW format, not a changed bound: real gym B-roll demos with real cuts and the same audio rows as `exercise-demo`. No existing format's check or bound changed, so `GATE_VERSION` is unchanged and no older stamp is invalidated. Unlike `exercise-demo` it requires the watch pass, because its cuts are real boundaries.

---

## Why it exists

Across the six video skills there were **485 Python scripts, 60 of them QC/gate/delivery scripts,
and exactly one shared module** (`_shared/audio`). `_shared/` had **no picture, framing, cut,
caption or compliance module at all**, so a fix landed in one of six pipelines and the other five
kept the bug — which is literally what happened on 2026-09-09, when the spray-tan pipeline kept a
forked `work/dereverb.py` and the same-day shared fix never reached it.

Dan's eleven recorded rejections are **5 audio, 4 framing, 2 wholesale, 1 junk**. They repeat
because ours are *regressions*, not rule misses. A pre-flight checklist fixes a freelance editor's
class of defect. Only shared code fixes ours.

What divergence had already cost, each re-verified 2026-09-09:

* `shorts/reference/full-bleed/qc.js` has **no caption-sync check and no loudness check at all**;
  `scored-source/qc.js` has **no caption-sync check**. Two of four shorts gates could not see a
  desynced caption.
* `ad-edit/reference/modern60/qc_modern.py` contains **exactly one `assert`**. It is a report
  wearing a gate's filename.
* `longform-edit/reference/srt_validate.py` exists and is **invoked by nothing**.
* `ad-edit/reference/rev5/qc5.py` has no banned-screen scan, no caption clearance, no hair gate.

---

## The five non-negotiables

1. **A missing input is `NOT MEASURED`, which FAILS.** Never `[SKIP]`. The ancestor of this gate
   passed 11/11 on a video Dan called *"truly awful"* because every check measured format and none
   ever looked at the moving picture.
2. **No free dials.** Named per-format profiles only. A bound you can pass on the command line is
   not a bound. (`--row` exists for debugging, prints a warning, and never stamps.)
3. **A row a format has not answered for is `UNCONFIGURED`, which FAILS.** Adding a row forces
   every format to decide about it, in writing, in `formats.py`. `gate.py --audit` proves it.
4. **The gate is versioned.** `GATE_VERSION` goes in the stamp; any change to a check or a bound
   bumps it and **every older stamp becomes invalid.** `Docs/VQC_baseline_20260909.md` is why: 20
   delivered files carry a PASS stamp that would fail a re-gate today, and 139 of 166 masters carry
   no stamp at all.
5. **Never raise a threshold to make a build pass.** If a corpus entry fails a bound, that *is* the
   finding. Report it; do not tune it away.

## Evidence contract v2 (2026-09-16)

Composite edits cannot be graded honestly from a flat SRT and a full-frame crop. A delivery plan
that uses any v2 field must include:

```json
"evidence_contract": {"version": 2, "video_sha256": "<delivered file>"}
```

The new fields are `caption_states`, `speech_words`, `graphic_regions`,
`talking_head_windows`, and `label_tracks`; `gate.py --plan-keys` documents their shapes. Renderer
assets may carry their own SHA-256. Missing assets, changed assets, invalid rectangles, and geometry
bound to another render all fail `NOT MEASURED`—stale metadata can never certify new pixels.

`caption_states` are the compositor's real PNG/highlight states, not an SRT approximation. The gate
checks their alpha/ink bounds against graphic regions and verifies the state itself in the delivered
pixels. `speech_words` are timed from delivered-audio ASR, or from source CTC only when this exact
file carries a verbatim audio-gate PASS stamp. The evidence method is explicit in
`speech_words_evidence`, so continuous speech no longer depends on finding silence or trusting an
unverified timing file.

`talking_head_windows` makes the detector work inside full-screen, stacked, and side-by-side
composites. Every state says `motion: tracking` or `motion: fixed-wide`; an intentional fixed-wide
shot still has its hair/face measured but is not falsely failed for not tracking the centre line.

`label_tracks` follow the renderer's source image and transform through the delivered pixels.
Short transition states may be declared `visibility: partial`; they are reported separately, never
counted as an unexplained missing label. A moving three-frame state can provide its exact
`sample_times`; an optional position search is capped at four pixels by the format so codec/frame
rounding is tolerated without allowing a misplaced label to pass. The gate also measures every
full label rectangle against an independent delivered-frame person mask; `label_clearance` can
instead bind an existing equivalent face/abs mask report to the delivered SHA.

Policy scans now have four explicit outcomes: PASS, confirmed FAIL, NEEDS HUMAN REVIEW, and NOT
MEASURED. Every finding must say `disposition: cleared|confirmed_violation|needs_review`; an
unresolved review candidate blocks delivery without being mislabeled as a confirmed violation.

Current automatic v2 exporters are the active `shortad-from-longform/reference/plan_build.py`
vertical path (`ad9x16`) and its square `a11_sq_ad1/plan_sq.py` path (`ad1x1`). The other five
declared formats continue through the legacy plan fields unless their renderer actually uses PNG
states or composite windows; their existing ASS, full-frame and format-specific N/A behavior is
unchanged. In particular, `longform` still requires no burned captions and delivers an SRT. Do not
claim v2 coverage for `ad16x9`, `longform`, `short`, `website`, or `exercise-demo` until that
format's renderer exports these facts.

## AI people must not glitter (gate 2.7.0, 2026-12-19)

`ai:texture_shimmer` measures every beat the plan marks as an AI-generated person against camera footage with `_shared/framecheck/sparkle.py`, on the delivered pixels, and fails above 1.35x, or when any one second runs above 2x. WV-11 R8/R9 passed every row and three reviewers with hair and beard that sparkled, because each still looked sharp.

```json
"ai_people": [{"name": "dinner plate", "beat": [40.0, 44.0]}],
"camera_ref": {"beat": [3.0, 9.0]}
```

- `ai_people` is every beat that shows a generated person, Dan or not. `ai_inserts` are included automatically. `[]` says the AI footage shows nobody.
- `camera_ref` is an on-camera stretch of the same film, or `{"video": "camera.mp4"}`. One AI shot can carry its own.
- The hair and face are found automatically, and with several people in the shot the least steady one counts. Give `rect: [x, y, w, h]` in delivered pixels for the back of a head or any shot without a visible face.
- Give each clip its own beat. The 1.35x reading is the middle value of the beat, so a steady clip can dilute a bad one beside it. Shimmer shorter than a second is left to the reviewers' sheets.
- A `camera_ref` that itself flickers above 10 is refused: camera footage reads 2.5 to 8.5, the bad upscale 16.
- `declare` cannot switch the row off while the plan marks an AI person.
- A plan that marks no AI person is unaffected. A plan whose placeholders or label tracks prove it carries AI footage, with no `ai_people` list, is NOT MEASURED.
- A fail is fixed with the generator's native take and a plain bicubic resize, never by changing the limit or the reference.

## Where a number may live

Gate2.6.3 distinguishes an empty burned-caption ASS layer from the required subtitle
sidecar: runtime validation checks both readable files. An empty ASS cannot hide an
overflowing SRT, and both empty fails. Organic graphic text may declare a hash-bound
`graphic_regions` entry with `caption_role: "instructional_graphic"`, a fingerprinted
`mov`/`mov_sha256`, and optional `source_segments: [{beat:[a,b],source_start:seconds}]`
for edited animation time. Only bright glyph pixels matching that independent source
frame are removed from the caption-ink heuristic. The rectangle itself is never masked;
unrelated subtitles still count. Source matching limits live in `formats.py`; the10%
organic presence limit is unchanged. The corpus includes adversarial source/cue tests.

**`formats.py`, beside the file and the date it was measured on.** Nowhere else. If you are about
to write a constant into `checks/`, you are starting fork number eighteen.

The one exception is a decode setting (`fps=6, 64x36`; `fps=2, 48x27`; `fps=12, 48x27` in
`checks/picture.py`). Those are **part of the calibration**: change one and every bound in
`formats.py` is measuring something else, so the whole corpus has to be re-measured and the
calibration table rewritten.

## Two formats have opposite rules, and that is not a bug

Organic longforms carry **no** burned captions — the `.srt` sidecar is the deliverable (Dan,
2026-08-27). Ads and Shorts carry them. `captions:burned` is therefore a per-format value with two
legal settings, and a format must state which one it is.

Likewise **one pinned reference cannot grade every programme.** A trust video holds on Dan's face on
purpose; grading `website` against the long-form `style:coverage` of 0.40 would block the cut Dan
approved (rev 4 measures 37%). That is per-format config — *not* a widened bound.

## Explicit website subtitle mode

Gate 2.3.1 accepts `"caption_mode": "srt"` in a website build plan when the brief explicitly
requires subtitle sidecars. This requires a valid SRT and prohibits running burned captions.
Only the caption rules and their applicable exemptions change. Every other website bound,
including picture coverage, sound, framing and compliance, remains the website configuration.
A website plan without this field keeps its existing burned-caption behavior. Other formats
cannot request this override. The exact-file stamp records the selected mode.

## Verifying a change

```bash
python3 .claude/skills/_shared/deliver/tests/test_contract_v2.py
python3 .claude/skills/_shared/deliver/tests/test_watch_scan.py
python3 .claude/skills/_shared/deliver/tests/test_placeholder_gate.py
python3 .claude/skills/_shared/deliver/tests/test_click_at_joins.py
python3 .claude/skills/_shared/deliver/tests/test_texture_shimmer.py
python3 .claude/skills/_shared/buildcap.py --selftest           # the two-build wait the gate's Whisper step uses
python3 .claude/skills/_shared/deliver/gate.py --audit          # no format has a hole
python3 .claude/skills/_shared/qc_corpus/run.py                 # must stay green (~15 min)
```

The watch scan and placeholder-flow fixtures run there and as `run.py` step 0b. The placeholder
fixture proves an open packet fails, a complete hash-bound replacement passes, stale input fails,
and a visibly judged placeholder remains non-waivable.
The focused fixtures cover positive and negative PNG collisions, early/late continuous-speech
timing, present/missing/wrong and partial label states, stale hashes, invalid square/vertical
windows, clipped hair inside a declared window, fixed-wide intent, legacy ASS parsing, and the four
policy outcomes.

**`run.py` is the acceptance test for this module.** It re-runs our gates over every file Dan
rejected and every file he approved, with his words recorded, and it must fail every rejected one
and pass every approved one. No gate or setting change ships unless it passes.

## Costs, measured 2026-09-11 on this Mac

| row | cost |
|---|---|
| the picture rows together (three decodes, shared) | ~75 s for a 4-minute 1080p master |
| the five `framing:` rows (one 4 fps native decode, FaceMesh + two segmenters) | ~3–4 min for a 4-minute master on a quiet Mac |
| `compliance:banned_screen` (every frame × 28 layout templates at a 384-wide grid) | ~11 min for 4 minutes of video |
| everything else | seconds |

`compliance:banned_screen` is the expensive one and it is deliberate: a sampling scan cannot see a
single-frame violation. The email-capture form was once exposed for **exactly one frame** at 179.41 s
and a 2 fps scan stepped straight over it.

## Known gaps, stated rather than hidden

- **`audio:click_at_joins` grades PICTURE joins unless the plan declares `audio_joins` (2026-10-13, gate 2.6.0).** A long-form's `joins` are its picture timeline: punch-ins, cutaway edges and cuts inside an insert, most of them over one continuous take. On RO-19 only 44 of 219 were places the voice was actually joined, every one of those 44 sat in a pause (worst 0.06x the bar), and the two joins that failed round 4 were picture cuts 3.6 s from the nearest voice splice. About 1 window in 540 of ordinary speech beats the bar, so a film with 200 picture joins that fell at random would fail this row one time in three with nothing wrong. **A long-form finish script should declare `audio_joins`:** the output time of every segment boundary in the build record where the voice source is not continuous (`roll` changes, or `src0` is not the previous segment's `src0 + (o1 - o0)`). The row prints which list it read.
- **`audio:click_at_joins` sees about half of hard cuts in loud speech (measured 2026-10-13, not changed by 2.6.0).** 600 unfaded 5 to 40 ms cuts made in the loudest 30% of each film: 43 to 48% caught on RO-19, 18 to 45% on four other masters, 87 to 94% of the louder half on RO-19. A cut whose step is smaller than the film's own consonants is invisible to a largest-step measure. The six flagged joins that could be measured again (RO-19 round 4, Fired Them All R6, ad6 vertical; `RO05_r6`'s plan is no longer beside it) were all speech: the largest step was 1.6 to 2.0x the twentieth largest in the same 8 ms, where a splice is one isolated step. A row that measures isolation instead of size would see more; it is not built.
- **The build-slot wait (`_shared/buildcap.py`) counts builds, not processes (2026-10-13).** Before that the gate's Whisper step counted the shell that launched the gate and every ffmpeg process, so a gate typed inline waited for itself (74 minutes on RO-19 round 4, 22 on SL-07) and one render filled both slots. The `rungate.sh` workaround in older recipe notes is no longer needed. A gate at 0 % CPU is waiting: `python3 .claude/skills/_shared/buildcap.py` prints what it is waiting behind, and the gate prints the same list when it starts to wait.

- **Undeclared joins bypass `cut:jump_cut` and `cut:naked_splices` (found 2026-09-16, DS-04 round 1).** The render passed every row and `watch.py` scored 0.00 naked splices/min while a judge found nine visible jump cuts; the joins were not in the plan's `joins`/`punch`. The rows check what the plan declares. A cross-check that finds joins from the picture itself (frame-diff peaks) and fails on any undeclared one is the fix; not built yet, and the corpus would need that rejected render first.

* **Legacy ASS caption clearance still lacks the old website rev 2 build plan.** Future PNG-caption
  builds use evidence contract v2: actual alpha/ink states, renderer graphic geometry, delivered-
  pixel state verification, and regression fixtures. The legacy ASS path remains intact for old
  masters and is still pending against `website-rev2` because its build assets were not preserved.
* **`compliance:banned_screen` is registered in the corpus as of 2026-09-12 (Phase 2 item 0).**
  Stage 3 tests the phone box the chrome located for the screen's own signature: **the band
  between the two chrome strips is a photograph** (white fraction ≤ 0.50, luma sd ≥ 30) — on every
  banned screen it is (0.00–0.30 white, sd 41–68) and on every look-alike it is a white panel
  (rev 4's macro tracker 0.97 / 10, Muhammad's meal screen 0.94 / 19). Each banned time is also
  classified off the source as *paired* (before/after, chrome bound 0.55) or *single* (the
  email-capture form, 0.62). ⚠ Phase 1's proposed L/R pairing test was measured and is **not** the
  discriminator: at the 384 grid a white table reads L/R 0.59 and the real before/after 0.37–0.60.
  It is recorded in the detail. ⚠ Measured on the way: **Muhammad's Ad 2 master shows the
  before/after screen at 3:11 and the email-capture screen at 3:12 and 3:23** — a live ad.
  `/ad-edit`'s and `/website-video`'s own scans are still the blind whole-screen matchers; this row
  is the one that counts.
* **`compliance:placeholder` is a hard gate for every format since 2026-09-18.** No packet means
  the optional approval flow was not used. A present packet must be schema-1 complete and bind the
  exact approved sources, inserted clips, final watch log and delivered SHA. The watch checklist
  also names `placeholder`; a visible chip cannot be waived with `accepted_by_dan`.
* **`watch:pass` is a hard gate for every format since 2026-09-16 (Phase 3)** — see "The watch pass"
  below. `exercise-demo` declares it not applicable with its reason (a generated loop has no boundaries
  to strip; the ghost scan and Dan's batch review are its picture checks).
* **`framing:*` landed 2026-09-12 (Phase 2), composite windows landed 2026-09-16** — five rows on one tracker (`checks/framing.py`):
  mediapipe FaceMesh (plus the full-range detector for a small face) anchors the head band, Apple
  Vision person segmentation (`shorts/reference/recentre/personmask`) gives the hair top, and the
  independent top-rows test from `hairgate.py` now runs on a second segmenter (mediapipe selfie
  segmentation) instead of the 8/28 door panel's luma. Full-frame edits need no plan or set-specific
  reference; composite edits need their renderer window schedule. Evidence contract v2 crops each sample to the declared compositor window before those same
  detectors run and normalizes measurements to that window. Proven on the corpus: fails rev 2, rev 3, `v2-short3-offcentre`, `ad1-vertical-attempt1`; passes
  rev 4/5/6 and Muhammad Ad 2. Known limits: a face on a **photo card** is tracked like Dan on
  camera unless the plan declares the card (the palette filter only drops cutaways whose palette
  differs), and `personmask` is an arm64 binary that must exist on disk — the rows fail NOT MEASURED
  without it, never silently.
* **`style:coverage` for `short` is not measured on approved Shorts.** The five ab-wheel Shorts Dan
  approved are cut from Muhammad's master and have not been re-gated. The bound is borrowed from the
  lowest approved long-form-family reading and says so.

## The watch pass (`watch.py`, Phase 3, 2026-09-16)

Every metric row measures format. `watch.py` is the one module that looks at the **moving picture**, on
the delivered file, for all six skills — it replaced three per-skill scripts that each imported their
own build's `beats.py`, hardcoded an ffmpeg path and wrote 6,000 PNGs per pass.

```bash
python3 .claude/skills/_shared/deliver/watch.py <file> --plan plan.json       # scan + strips + sheets + log
python3 .claude/skills/_shared/deliver/watch.py --judge logs/watch_pass.json --findings findings.json --by "<who>"
python3 .claude/skills/_shared/deliver/watch.py --checklist
```

One streamed pass at native frame rate on a 160×90 grid oriented like the file (never a PNG per
frame, never a sampled rate): frozen runs, black frames, and discontinuities not at a boundary the
plan declares, consecutive hits merged into one event against the file's own noise. **Naked
splices** — the instrument behind the `cut:naked_splices` row — are same-scene, single-frame jumps
where the subject moves and the background does not: a sharp spike in the peak block, the same
palette both sides, most *textured* blocks still (a flat wall reads still under a zoom too), enough
blocks moved to be a person rather than a caption word, measured over the top 70 % of the frame
(captions and lower thirds live below it in every format), then the two frames are grabbed at exact
`-ss -copyts` and tested against a scale-about-centre + phase-correlated shift over the changed
region: a push or a pan aligns, a jump cut does not. ⚠ `cut:uncovered_joins` is NOT this instrument:
it reads the rejected `ad1-vertical-attempt1` at **0.0/min**, because a subject jump is local and a
whole-frame mean at 48×27 dilutes it to nothing.

For every boundary — the plan's (`joins`, `punch`, `graphics`, `ai_inserts`, `real_photos`,
`covered`, `cards`, v2 `graphic_regions` / `talking_head_windows`) plus everything the scan found
on its own — a **strip of the five consecutive frames at −2/−1/0/+1/+2** and the −1|0 pair at half
size. Contact sheets of exact frame indices (1 fps up to 5 minutes, then a wider stride) cover the
checklist items a strip cannot show. Declared graphics are checked for **presence** against their
own MOV's alpha (or a `source_picture` render).

**The judge.** The pass writes `CHECKLIST.md` (ten items, each citing the rejection it comes from)
and `JUDGE_PROMPT.md`. A fresh subagent gives EVERY sheet and strip a verdict — `clean`, `defect`
(item + time) or `expected` (what the plan declares there) — in `findings.json`; `--judge` folds it
into the log and refuses to mark it inspected while any image lacks a verdict. The `watch:pass` row
then passes only when the log names this file's sha256, was written by this module, every image is
judged, and no defect is open (closed by a re-render or by `disposition: accepted_by_dan` with his
words). A log from a retired fork is refused. There is no skip flag.

Its own fixture, `tests/test_watch_scan.py`, injects a frozen run, a black frame, a subject jump, a
scene cut and a push into a synthetic clip and into 12 s of approved real footage and asserts the
three defects are found and the two deliberate changes are not. `qc_corpus/run.py` runs it as step 0b.

## The forks this replaces

`formats.py` and `checks/` carry the union of the rows in: `website-video/reference/recipe/qc.py`
(+ `rev1` `rev2` `rev3`), `shorts/reference/{clean-master,full-bleed,scored-source,zepbound}/qc.js`,
`longform-edit/reference/{qc_style,qc_generic,qc_with_inserts,qc_investhealth,qc_investhealth_v3}.py`,
`shortad-from-longform/reference/{qc,qc_ad2v2}.py`, `ad-edit/reference/{rev5/qc5,modern60/qc_modern}.py`,
plus `caption_sync_check.py`, `gain_flatness.py`, `landing_check.py`, `srt_validate.py`,
`content_flags.py`, `verify_cover.py`, `tailcheck.py`, the three `syncgate.py` and
`shorts/reference/recentre/delivered_gate.py`.

…and the three watch scripts: `shortad-from-longform/reference/a2/watch.py`,
`website-video/reference/recipe/watch.py`, `longform-edit/reference/watch_longform.py`.

**Deleted 2026-09-16 (Phase 3).** They carried deprecation banners from 2026-09-11 while five builds
were in flight against their own SSD copies; those delivered, every SKILL.md step that named one was
re-pointed at the shared gate in the same commit, and the list above stays as the provenance of half
the bounds in `formats.py`. A build that copied a fork into its own directory still has its copy;
nothing new may start from one. **Grep for forks before assuming a shared fix has landed** —
`_shared/audio/README.md` non-negotiable 9.


### Recovering the banned-screen reference after footage offload (2026-11-11, DS-38)

An absent `Media/longform-raw/absbyai-0803-shoot/screen_capture_TAKE2.MP4` alias does not prove the fixture is gone. The existing corpus plan `qc_corpus/plans/spraytan-longform-rev0.json` names the real library recording `/Volumes/Extreme/_asset_library_stage/Abs By AI - Video Asset Library/02 App Screen Recordings and Screenshots/app-flow-generate-future-self.mp4`; it remains readable (12,719,165 bytes, SHA256 `73d6b0f3542848807e05b9ffb6dcb836ed2a90e2c8347127c792bdb1b0150206`). Native frames at 26.5 and 27.5 seconds show the banned before/after layout; 29.5 and 31.0 seconds show the email-capture form. All four were visually verified. The matching library folder also exists on Expansion and `gdrive_backup:`. Copy into the job with checksum verification, retain provenance, use those existing corpus times in its plan, and run the unchanged EVERY-FRAME scan. Do not fabricate a fixture or mark a missing reference PASS.

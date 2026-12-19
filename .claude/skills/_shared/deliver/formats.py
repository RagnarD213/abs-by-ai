#!/usr/bin/env python3
"""THE BOUNDS. Every number in this file names the video it was measured on and the date.

⚠ THIS IS THE ONLY PLACE A BOUND MAY LIVE. The seventeen gates this module replaces each carried
their own copy, so a fix landed in one of six pipelines and the other five kept the bug -- which is
exactly what happened on 2026-09-09, when the spray-tan pipeline kept a forked `work/dereverb.py`
and the same-day shared fix never reached it (memory `shared-fix-may-not-reach-the-pipeline`).

⚠ NEVER RAISE A THRESHOLD TO MAKE A BUILD PASS (memory `audio-never-over-strip`). If a corpus entry
fails a bound, that IS the finding. Report it; do not tune it away.

⚠ NEVER "SIMPLIFY" A BOUND WHILE MERGING. Every constant here traces to a file Dan approved or
rejected. Carry the provenance comment with the number or the number becomes a taste call again.

⚠ A ROW THAT IS NEITHER CONFIGURED NOR DECLARED NOT-APPLICABLE FAILS AS UNCONFIGURED. That is
deliberate: adding a row forces every format to make a decision about it, in writing, here, where a
reader can audit it. Silence is what let `full-bleed/qc.js` ship with no caption-sync and no
loudness check at all.

------------------------------------------------------------------------------------------------
THE CALIBRATION TABLE -- measured 2026-09-11 by re-running the picture rows over the whole regression
corpus. Decode settings are fixed in checks/picture.py; change them and this table is void.

  file                              verdict     cov   static  chg/min  uncov/min
  FINAL_abwheel (the 8/20 cut)      REJECTED     9%    79.2s      2.1       2.2
  FINAL_spraytan_PRE_REBUILD        REJECTED    28%    22.7s     10.8       3.2
  website rev 4                     approved    37%    12.2s     12.0       1.0
  website rev 5                     approved    32%    13.5s     11.7       0.8
  website rev 6 (his final)         approved    31%    10.8s     12.5       1.8
  muhammad ad 1 16x9                reference   44%    16.8s     12.1       0.8
  muhammad ad 2 16x9                reference   38%    19.7s      9.8       1.3
  zeeshan ad 1 16x9                 approved    45%    18.0s      9.6       1.7
  ad 1 | claude | 9x16              approved    45%    17.0s     13.7       0.8
  ad 2 | claude | 9x16              approved    56%    25.7s      8.3       0.2
------------------------------------------------------------------------------------------------
"""

# Every row this module knows how to run. A format must answer for each one.
ALL_ROWS = (
    "container:size", "container:fps", "container:codec", "container:duration", "container:frames",
    "audio:stamp", "audio:stream_integrity", "audio:lipsync", "audio:click_at_joins",
    "style:coverage", "style:static_run", "style:change_rate",
    "framing:hair_top", "framing:headroom", "framing:centering", "framing:no_wide_level",
    "framing:push_coverage",
    "cut:uncovered_joins", "cut:black_frames", "cut:min_segment", "cut:jump_cut",
    "cut:splice_visibility", "cut:naked_splices",
    "captions:graphic_clearance", "captions:card_collision", "captions:burned",
    "captions:within_runtime", "captions:sync",
    "compliance:banned_screen", "compliance:labels", "compliance:drug_names",
    "compliance:negative_events", "compliance:script_fidelity", "compliance:placeholder",
    "watch:pass", "srt:present", "srt:shape",
    "junk:repeated_take", "junk:dead_air",
    "ai:texture_shimmer",
)

# ---------------------------------------------------------------------------- shared fragments
# These are not "defaults" in the sense of a fallback -- a format still has to reference them, so
# the choice stays visible at the format. They exist so one number has one home.

_DRUGS = r"\b(zepbound|tirzepatide|semaglutide|ozempic|mounjaro|wegovy)\b"
# Dan's rule, ad-edit Step 9.3: "weight loss medication" only, never a brand name.

_BLACK = dict(max_luma=6.0, allow_lead_s=0.0, allow_tail_s=0.0)
# 6.0 of 255: a frame this dark is a hole, not a grade. Ported from shorts/*/qc.js, which fails on
# ANY black frame; the lead/tail allowances exist for formats that legitimately fade from or to
# black and each one sets them itself.

_LIPSYNC = dict(tolerance_ms=1.0, checkpoints=5)
# 1.0 ms: the defect this catches is EXACTLY 219 samples = 4.966 ms at 44.1 kHz (alimiter attack=5,
# measured on V4 2026-08-28, correlation 1.0000 at three checkpoints). The fix renders 0.000 ms, so
# 1 ms is five times the noise floor of the measurement and a fifth of the defect.

_NEGEV = dict(min_frames=24)
# 24 frames: one sample every ~10 s of a 4-minute ad. The scan is a person's judgment (see
# checks/compliance.py); this row only enforces that it happened on THIS render and was written down.

_SHIMMER = dict(max_ratio=1.35, max_second=2.0, max_camera=10.0, max_frames=360, min_pairs=3)
# 1.35 times camera: WV-11 R8, measured 2026-12-19 with framecheck/sparkle.py against its own camera footage. The Flow
# 1080p upscale Dan rejected for sparkling hair reads 2.96 (3.31 on the automatic face box), the fridge clip he
# rejected with it 1.96, and the native 720p take of the same clip 1.15 (1.21). Three moving pairs is the shortest
# beat with a middle value. max_second holds the worst single second to camera: that native take peaks at 1.51, the
# upscale at 4.1, and the worst second of steady camera stretches from nine films ran 1.12 to 1.38 times their own
# middle. Under a second, a hand passing the face reads like shimmer, so shorter bursts are the reviewers' to catch.
# max_camera: the same stretches read 2.5 to 8.5, the upscale 16, so a reference above 10 is not camera footage.

_LABELS = dict(min_corr=0.85, min_track_corr=0.60, wrong_margin=0.03, max_search_px=4,
               clearance_px=8)
# 0.85 preserves the legacy still-label bound from website-video/recipe/qc_frame.ai_tags.
# For moving v2 tracks, approved Ad 3 R2.1's 158 full label states bottom out at 0.890 while the
# synthetic absent-label regression is below 0.30; 0.60 leaves margin for delivery compression
# without accepting a missing chip. Its compositor-to-video rounding needs at most 3 px, so the
# search is hard-capped at 4 px rather than letting the checker find a nearby unrelated shape.
# 8 px body clearance is the delivered-file bound in the approved square pipeline's
# `sqlabelplace.py --verify`; it catches a chip touching Dan without turning nearby negative space
# into an obstruction.

_CAPTION_BAND_16x9 = (0.156, 0.861, 0.688, 0.102)
# 2026-10-29: RO-23 source-verified HyperFrames glyphs, also proven by the native
# synthetic exclusion fixture. These describe reference-pixel matching, never
# a rectangular exclusion or a change to the organic10% caption-presence bound.
CAPTION_GRAPHIC_INK = dict(alpha_min=204, source_white=200, max_luma_delta=25)
# x, y, w, h as fractions of the frame = crop=1320:110:300:930 at 1920x1080, the band
# longform-edit/qc_style.py has sampled since 2026-08. Keep it in fractions so 4K and 1080p agree.
_CAPTION_BAND_9x16 = (0.10, 0.70, 0.80, 0.14)
# the vertical caption safe area from the /make-ad 1080x1920 spec.

_BANNED = dict(
    grid_w=384,
    scales=(1.00, 0.92, 0.85, 0.78, 0.70, 0.62, 0.50),
    # ⚠ 0.85 IS IN THIS LIST BECAUSE THE ROW MISSED WITHOUT IT. The spray-tan longform carries the
    # banned screen as a phone PiP filling 85% of the frame height, and the previous grid stepped
    # 0.92 -> 0.80 straight over it.
    chrome_top=(0.00, 0.26),
    chrome_bottom=(0.55, 1.00),
    # the generation-INVARIANT thirds of the app's screens, read off the recording 2026-09-11: nav
    # bar + headline + BEFORE/AFTER labels above, body-fat row + "Lock in this goal" + the Safari
    # bar below. Between them sit the photographs, which are different in every generation --
    # which is why matching the whole screen matched only the one recording.
    prescreen_ncc=0.45,
    # stage 1: the cheap top strip. Below this the frame cannot be the screen, so the bottom strip
    # is never computed. Measured: the true frame reads 0.657-0.683 here.
    position_slop_px=8,
    # stage 2: the bottom strip must agree about WHERE -- same column, and the layout's own
    # vertical offset apart. Measured on the true frame: 1 px of column disagreement, 98 px apart
    # against a predicted 101.
    # ------------------------------------------------------------------ stage 3 (2026-09-12)
    # THE SCREEN'S OWN SIGNATURE, INSIDE THE BOX THE CHROME LOCATED. Chrome alone could not
    # separate: the paired chrome read 0.626 on the real violation and 0.577 on approved rev 4's
    # macro-tracker screen, because the app's chrome is shared with every other app screen. Each
    # banned time is classified off the SOURCE as `paired` (a before/after: the photo band's left
    # and right halves are the same person in the same pose, L/R correlation +0.81 on the recording)
    # or `single` (the email-capture screen, one photograph, -0.26), and each kind has its own test.
    photo_band=(0.26, 0.51),
    photo_cols=((0.06, 0.48), (0.52, 0.94)),
    # the rows and the two columns of the before/after photographs, as fractions of the phone,
    # read off the recording 2026-09-12.
    pair_self_min=0.50,
    min_strip_ncc_paired=0.55,
    min_strip_ncc_single=0.62,
    # the chrome bound per kind, position-consistent frames only. Measured 2026-09-12:
    #     spray-tan longform 18:04, the real before/after     0.613-0.661 / 0.572-0.626  (paired)
    #     Zeeshan Ad 1 16x9 at 3:09, the email-capture screen  0.705-0.742 / 0.704-0.730  (single)
    #     Muhammad Ad 2 16x9 at 3:12 and 3:23, the same screen 0.767-0.785 / 0.770-0.774  (single)
    #     website rev 4's macro-tracker screen (approved)      0.590 / 0.553               (a look-alike)
    #     Muhammad Ad 2's meal-analysis screen (reference)     0.485 / 0.407               (a look-alike)
    # So chrome alone still has a 0.02 margin against rev 4 on the paired kind. What separates is
    # stage 3 below; the chrome bounds stay where the real screens were measured.
    photo_white_max=0.50,
    photo_sd_min=30.0,
    # STAGE 3, THE SCREEN'S OWN SIGNATURE: the band between the two chrome strips is a PHOTOGRAPH
    # on every banned screen and a white panel on every look-alike. Fraction of the band over
    # luma 215, and the band's luma sd, at the 384 grid, measured 2026-09-12 in the located box:
    #     the recording itself (both screens)                 white 0.13 / 0.27,  sd 66.6 / 68.3
    #     spray-tan 18:04                                     white 0.00-0.16,    sd 41-63
    #     Zeeshan 3:09                                        white 0.20,         sd 65
    #     Muhammad Ad 2 3:12                                  white 0.25-0.30,    sd 44-68
    #     rev 4's macro screen (approved)                     white 0.97,         sd 10.4
    #     Muhammad Ad 2's meal screen                         white 0.94,         sd 18.9
    # 0.50 / 30 sit roughly midway on both axes. ⚠ The L/R pairing Phase 1 proposed was measured
    # and is NOT the test: at the coarse grid a white table reads L/R 0.59 and the real before/after
    # 0.37-0.60. It is recorded in the row's detail for the reader.
)


def _common(drop=(), **over):
    """The rows whose bound genuinely does not vary by format.

    `drop` names the ones this format declares NOT APPLICABLE instead -- the audit refuses a format
    that both configures a row and declares it inapplicable, so the two lists cannot drift apart.
    """
    d = {
        "cut:black_frames": dict(_BLACK),
        "audio:lipsync": dict(_LIPSYNC),
        "compliance:drug_names": dict(pattern=_DRUGS),
        "compliance:negative_events": dict(_NEGEV),
        "compliance:script_fidelity": dict(min_ratio=0.95),
        "compliance:placeholder": dict(required=True),
        "ai:texture_shimmer": dict(_SHIMMER),
        "junk:repeated_take": dict(model="small", verify_model="medium.en"),
        # the detectors' proven settings (repeat_scan.py / orphan_scan.py, 2026-08/09) are inside
        # _shared/cut/junk.py; the bound here is ZERO confirmed restarts, and "confirmed" means the
        # 4 s isolated medium.en re-transcription heard it too. Measured 2026-09-24 on the rev-0
        # spray-tan reconstruction: Dan's 4:00 junk take reads RESTART high (hesitation 1.6 s +
        # 1.46 s inside the second copy); his eleven rhetorical repeats in the same file read
        # ANAPHORA and do not count.
        "junk:dead_air": dict(max_gap_s=1.0),
        # 1.0 s: the longest silence inside the speech of any APPROVED ad-shaped file, measured
        # 2026-09-24 on the delivered mixes (threshold min(-30 dBFS, speech - 13)): Codex Ad 14 R4
        # 0.94, Zeeshan Ad 1 0.84, website rev 6 0.72, rev 4 0.68, RA-01 0.60; Muhammad's masters
        # and the approved verticals never exceed 0.56. Dan flagged 1.21 s ("slight pause here,
        # cut this", spray-tan rev 0) and the shorts pause-capper's own 1.3 s missed it.
        # 0.95: website-video/recipe/qc.py and ad-edit/rev5/qc5.py both landed here independently;
        # below it a dropped half-sentence at a join stops being visible.
        "captions:graphic_clearance": dict(min_px=20, min_state_corr=0.60),
        # 20 px: website rev 2 inked at y 727-806 over lower thirds at y 757-905 -- 49 px of
        # OVERLAP. 20 px is the clearance rev 4 was built to and Dan approved on 2026-09-08.
        # Approved Ad 3 R2.1's 397 PNG caption states bottom out at correlation 0.987; the
        # synthetic missing-state regression is below 0.30. 0.60 separates those measured cases
        # while retaining room for normal H.264 compression.
        "captions:within_runtime": dict(tolerance_s=0.10),
        "cut:uncovered_joins": dict(max_per_min=2.5),
        # 2.5/min: the rejected spray-tan longform reads 3.2; the highest APPROVED reading in the
        # corpus is website rev 6 at 1.8, then Zeeshan's approved ad 1 at 1.7. Measured 2026-09-11.
        "cut:min_segment": dict(min_seconds=0.20),
        # 0.20 s: website-video/recipe/qc.py check 2 and ad-edit/rev5/qc5.py, unchanged since rev 1.
        "cut:jump_cut": dict(),
        # no bound of its own: two adjacent VISIBLE segments at one framing is a jump cut, full
        # stop (website-video/recipe/qc.py check 2, hardened on rev 4 to ignore covered segments).
        "cut:splice_visibility": dict(ceiling_mult=1.0),
        "audio:click_at_joins": dict(ceiling_mult=1.25, control_quantile=0.9954),
        # 1.25x the file's OWN natural ceiling: longform-edit/qc_style.check_splices. UNCHANGED.
        # control_quantile (2026-10-13, gate 2.6.0) is where that ceiling is read: the 99.54th percentile of
        # every 8 ms window in the file. It replaces "the largest of 150 random points", and 0.9954 is that
        # draw's own middle (0.5 ** (1/150) = 0.99539), so the bar is not moved, only held still. Measured on
        # 54 delivered files against 400 seeds of the old draw: this bar / the median draw = 0.95 to 1.04
        # (median 1.00), where the draws themselves spanned 1.6x to 8.2x on one file. Verdicts, old seed 7 to
        # fixed: 51 PASS stay PASS; ad6_vertical_9x16 FAIL stays FAIL (3 joins to 1); RO-19 round 4 and Fired
        # Them All R6 go FAIL to PASS, both on a draw in the lowest tenth of their own lottery (0.180 and 0.202
        # against medians 0.266 and 0.317). 600 hard splices cut into loud speech per file: caught 43-48% on
        # RO-19, where the old rule caught 2% to 66% depending on the seed. ⚠ Do not move 0.9954 to pass a file.
    }
    for k in drop:
        d.pop(k, None)
    d.update(over)
    return d


# ---------------------------------------------------------------------------- the formats
FORMATS = {

    # ------------------------------------------------------------------ 9:16 vertical ad
    "ad9x16": dict(
        note="A vertical ad cut from a finished long-form master. The approved examples are the "
             "Ad 1 and Ad 2 verticals cut from Muhammad's masters (2026-09-10).",
        rows=_common(
            **{
                "container:size": dict(size="1080x1920"),
                "container:fps": dict(fps="30000/1001"),
                "container:codec": dict(vcodec="h264", acodec="aac", asr=48000, achannels=2),
                "container:duration": dict(tolerance_s=0.10),
                "container:frames": dict(),
                "audio:stamp": dict(),
                "audio:stream_integrity": dict(length_tolerance_s=0.15, silent_second_dbfs=-50.0),
                "style:coverage": dict(min=0.38),
                # lowest APPROVED vertical is Ad 1 at 45%, Ad 2 at 56%. 0.38 keeps 7 points of
                # margin under the tighter of the two. shortad's own qc.json used his cut's 39%.
                "style:static_run": dict(max=31.6),
                # 31.6 s is Muhammad's own longest talking stretch (shortad-from-longform qc.json).
                # Our approved verticals read 17.0 and 25.7.
                "style:change_rate": dict(min_per_min=7.0),
                "cut:naked_splices": dict(max_per_min=12.0),
                # THE WATCH INSTRUMENT (_shared/deliver/watch.py), measured 2026-09-16 with no plan:
                #   ad1-vertical-attempt1  REJECTED ("truly awful")   12 in 50.8 s = 14.2/min
                #   ad 1 | claude | 9x16   approved                    7.0/min
                #   ad 2 | claude | 9x16   approved                    2.6/min
                #   ad 3 | claude | 9x16   approved (r12)              0.45/min
                #   ad 1 | claude | 1x1    approved (the same cut)    10.3/min  <- the highest approved
                #   muhammad ad 1 / ad 2 16x9 (references)             9.5 / 7.6/min
                # 12.0 sits between the highest approved reading and the rejected one, x1.16 / x1.18.
                # ⚠ THIN, AND WHY: at this instrument's resolution one of attempt 1's jumps is NOT
                # distinguishable from one of Muhammad's pose-matched same-scene cuts (his masters carry
                # 7.6-9.5/min of them); what separates the rejected cut is the RATE, and the missing
                # discriminator is the audio splice (his picture cuts sit 1-15 frames off it -- VQC-C
                # phase 4, cut:pose_matched_offset). A plan's declared punches are subtracted, so a real
                # build reads lower than these no-plan calibration numbers.
                # approved verticals read 13.7 and 8.3; his 16x9 masters 12.1 and 9.8.
                "framing:hair_top": dict(min_px=20, edge_frac=0.20),
                "framing:headroom": dict(seg_min_px=20, seg_max_px=70, median_max_px=75),
                # scaled by H/1080 (-> 36 / 124 / 133 px at 1920). The per-hold floor is the
                # hair_top floor, as for ad16x9: a vertical ad is a re-crop of the editor's 16:9,
                # which anchors tighter than the website standard. Measured 2026-09-12 on the
                # APPROVED verticals: Ad 1 per-hold min 52-101, median 84; Ad 2 42-70, median 76.
                "framing:centering": dict(max_off_frac=0.06),
                # a hold's median head centre within 6 % of the width of the centre line (65 px at
                # 1080). v2-short3 (rejected, "one of my arms is cut off and there's space on the
                # other side") reads -145 / -104 / -103 px = 13 %. Measured 2026-09-12.
                "framing:push_coverage": dict(min_spread=1.10, push_ratio=(0.75, 1.40),
                                              level_step=0.02),
                # ad1-vertical-attempt1 ("truly awful"): 100 % of talk at one crop, spread x1.005;
                # the approved Ad 1 / Ad 2 verticals read x1.22 / x1.25. See checks/framing.py.
                "captions:burned": dict(present=True, min_frac=0.45, band=_CAPTION_BAND_9x16),
                "captions:card_collision": dict(),
                "captions:sync": dict(tolerance_ms=120, silence_before_s=0.30, min_samples=5,
                                      min_state_corr=0.60, min_word_match_frac=0.97),
                # Dan, 2026-09-08: the highlighted word must be the word being said. Approved Ad 3
                # R2.1 matches 397/397 captioned words; 97% preserves the established caption gate.
                "compliance:banned_screen": dict(**_BANNED),
                # 0.72 is shortad-from-longform/reference/qc.py check 10's bound, unchanged.
                "compliance:labels": dict(_LABELS),
                # 0.85: website-video/recipe/qc_frame.ai_tags, measured over its AI inserts.
                "watch:pass": dict(required=True),
                # the one format where the watch pass is already a hard gate (qc.py check 15).
            }),
        not_applicable={
            "framing:no_wide_level": "Dan sits in a full-width WINDOW above the text (Step 5 rule 1 "
                                     "of /shortad-from-longform), so his head is ~22 % of the frame by "
                                     "layout, not by a wide crop: the approved Ad 1 vertical reads 427-"
                                     "436 px of 1920 on its window beats (2026-09-12). The window's "
                                     "own crop is graded by headroom and hair_top",
            "srt:present": "a vertical ad burns its captions; there is no sidecar deliverable",
            "srt:shape": "no sidecar -- see srt:present",
        },
    ),

    # ------------------------------------------------------------------ 16:9 ad master
    "ad16x9": dict(
        note="A filmed ad in landscape. References: Muhammad's Ad 1 and Ad 2 masters and Zeeshan's "
             "approved Ad 1.",
        rows=_common(
            **{
                "container:size": dict(size="1920x1080"),
                "container:fps": dict(fps="30000/1001"),
                "container:codec": dict(vcodec="h264", acodec="aac", asr=48000, achannels=2),
                "container:duration": dict(tolerance_s=0.10),
                "container:frames": dict(),
                "audio:stamp": dict(),
                "audio:stream_integrity": dict(length_tolerance_s=0.15, silent_second_dbfs=-50.0),
                "style:coverage": dict(min=0.35),
                # lowest reading among the three 16:9 references is Muhammad's Ad 2 at 38%.
                "style:static_run": dict(max=25.0),
                # ad-edit/rev5/qc5.py's own bound; the three references read 16.8, 19.7 and 18.0.
                "style:change_rate": dict(min_per_min=8.0),
                "cut:naked_splices": dict(max_per_min=12.0),
                # measured 2026-09-16, no plan: Muhammad ad 1 / ad 2 masters 9.5 / 7.6/min (his pose-
                # matched cuts), Zeeshan's approved ad 1 2.2/min. No rejected 16:9 ad is in the corpus;
                # the bound is the vertical's (see ad9x16), which the same cuts re-layout.
                # the three references read 12.1, 9.8 and 9.6.
                "framing:hair_top": dict(min_px=20, edge_frac=0.20),
                "framing:headroom": dict(seg_min_px=20, seg_max_px=70, median_max_px=75),
                # an editor's 16:9 anchors TIGHTER than the website standard: Muhammad Ad 2 (the
                # reference, 21 holds) reads per-hold min 25-38, median 42 -- so the per-hold floor
                # here is the hair_top floor itself, not 30. Measured 2026-09-12.
                "framing:no_wide_level": dict(min_head_frac=0.27),
                # the website number; Muhammad Ad 2's smallest talking hold reads 379 px = 35 %.
                "framing:push_coverage": dict(min_spread=1.10, push_ratio=(0.75, 1.40),
                                              level_step=0.02),
                # Muhammad Ad 2 reads x1.18 (his own count: 14 pushes, 39 % of talk);
                # ad1-vertical-attempt1 x1.005. See checks/framing.py.
                "captions:burned": dict(present=True, min_frac=0.45, band=_CAPTION_BAND_16x9),
                "captions:card_collision": dict(),
                "captions:sync": dict(tolerance_ms=120, silence_before_s=0.30, min_samples=5,
                                      min_state_corr=0.60, min_word_match_frac=0.97),
                "compliance:banned_screen": dict(**_BANNED),
                "compliance:labels": dict(_LABELS),
                "watch:pass": dict(required=True),
                # a hard gate since 2026-09-16 (Phase 3): _shared/deliver/watch.py writes the log,
                # a judge scores every sheet and strip, and no defect may be left open.
            }),
        not_applicable={
            "framing:centering": "the editor's layout puts bullets left and Dan right (Muhammad "
                                 "Ad 2 holds read +482..+495 px); centring is the layout's call",
            "srt:present": "a 16:9 ad burns its captions; there is no sidecar deliverable",
            "srt:shape": "no sidecar -- see srt:present",
        },
    ),

    # ------------------------------------------------------------------ 1:1 square ad
    "ad1x1": dict(
        note="The square re-layout of an approved vertical, for Demand Gen in-feed / Discover / "
             "Gmail. Same EDL, same grade, same beats, same audio bit for bit.",
        rows=_common(
            **{
                "container:size": dict(size="1080x1080"),
                "container:fps": dict(fps="30000/1001"),
                "container:codec": dict(vcodec="h264", acodec="aac", asr=48000, achannels=2),
                "container:duration": dict(tolerance_s=0.10),
                "container:frames": dict(),
                "audio:stamp": dict(),
                "audio:stream_integrity": dict(length_tolerance_s=0.15, silent_second_dbfs=-50.0),
                "style:coverage": dict(min=0.38),
                "style:static_run": dict(max=31.6),
                "style:change_rate": dict(min_per_min=7.0),
                "cut:naked_splices": dict(max_per_min=12.0),
                # measured 2026-09-16, no plan: the approved Ad 1 square reads 10.3/min (its 0:59 6.0),
                # the highest approved reading anywhere -- the same cut reads 7.0 as a vertical, so the
                # square layout (more of the frame is Dan) raises the count. See ad9x16.
                # a square build is a re-layout of an approved vertical, so it inherits the
                # vertical's bounds: the EDL, the beats and the coverage are the same cut.
                "framing:hair_top": dict(min_px=20, edge_frac=0.20),
                "framing:headroom": dict(seg_min_px=20, seg_max_px=70, median_max_px=75),
                # scaled by H/1080 (-> 36 / 124 / 133 px at 1920). The per-hold floor is the
                # hair_top floor, as for ad16x9: a vertical ad is a re-crop of the editor's 16:9,
                # which anchors tighter than the website standard. Measured 2026-09-12 on the
                # APPROVED verticals: Ad 1 per-hold min 52-101, median 84; Ad 2 42-70, median 76.
                "framing:centering": dict(max_off_frac=0.06),
                # a hold's median head centre within 6 % of the width of the centre line (65 px at
                # 1080). v2-short3 (rejected, "one of my arms is cut off and there's space on the
                # other side") reads -145 / -104 / -103 px = 13 %. Measured 2026-09-12.
                "framing:push_coverage": dict(min_spread=1.10, push_ratio=(0.75, 1.40),
                                              level_step=0.02),
                # ad1-vertical-attempt1 ("truly awful"): 100 % of talk at one crop, spread x1.005;
                # the approved Ad 1 / Ad 2 verticals read x1.22 / x1.25. See checks/framing.py.
                "captions:burned": dict(present=True, min_frac=0.45, band=(0.08, 0.72, 0.84, 0.16)),
                "captions:card_collision": dict(),
                "captions:sync": dict(tolerance_ms=120, silence_before_s=0.30, min_samples=5,
                                      min_state_corr=0.60, min_word_match_frac=0.97),
                "compliance:banned_screen": dict(**_BANNED),
                "compliance:labels": dict(_LABELS),
                "watch:pass": dict(required=True),
                # a square build is delivered to an ad platform; it gets the vertical's hard gate.
            }),
        not_applicable={
            "framing:no_wide_level": "Dan sits in a full-width WINDOW above the text (Step 5 rule 1 "
                                     "of /shortad-from-longform), so his head is ~22 % of the frame by "
                                     "layout, not by a wide crop: the approved Ad 1 vertical reads 427-"
                                     "436 px of 1920 on its window beats (2026-09-12). The window's "
                                     "own crop is graded by headroom and hair_top",
            "srt:present": "a square ad burns its captions; there is no sidecar deliverable",
            "srt:shape": "no sidecar -- see srt:present",
        },
    ),

    # ------------------------------------------------------------------ organic YouTube long-form
    "longform": dict(
        note="An organic YouTube video. ⚠ ITS CAPTION RULE IS THE OPPOSITE OF EVERY AD FORMAT'S: "
             "Dan, 2026-08-27 -- organic longforms carry NO burned captions and no watermark; the "
             ".srt sidecar is the deliverable.",
        rows=_common(
            drop=("captions:graphic_clearance", "compliance:drug_names"),
            **{
                "container:size": dict(size="1920x1080"),
                "container:fps": dict(fps="30000/1001"),
                "container:codec": dict(vcodec="h264", acodec="aac", asr=48000, achannels=2),
                "container:duration": dict(tolerance_s=1.50),
                # 1.5 s: longform-edit/qc_generic.py and qc_with_inserts.py. A longform's target is
                # the plan's total, which floats by a frame per beat over a 20-minute programme.
                "container:frames": dict(),
                "audio:stamp": dict(),
                "audio:stream_integrity": dict(length_tolerance_s=0.15, silent_second_dbfs=-50.0),
                "junk:dead_air": dict(max_gap_s=2.0),
                # 2.0 s, NOT the ad formats' 1.0: the approved organic longform C1652 R4 (Codex,
                # approved-with-notes 2026-09-17) carries 1.7 / 1.1 / 1.1 s silences inside its
                # speech -- under cutaways -- and a 1.0 s bound would block it. The rejected 8/20
                # ab-wheel cut reads 6.46 s (45 silences over 1.0). ⚠ Dan's 1.21 s spray-tan pause
                # sits BELOW this bound: on a longform the pre-render junk report (PAUSE rows, high
                # at ≥ 1.0 s) is where that is caught, not this row. Re-measure when an organic
                # longform of ours is approved without notes.
                "style:coverage": dict(min=0.40),
                # longform-edit/qc_style.MIN_COVERAGE, unchanged. Its provenance: the outside
                # editor's 6:58 ab-wheel cut 64.6%, our rebuild 58.2%, the 8/20 cut Dan rejected
                # 8.7% -- and re-measured 2026-09-11 at 9%.
                "style:static_run": dict(max=30.0),
                # Dan's own written rule, 2026-08-21 (spray-tan rev 1). The rejected ab-wheel cut
                # sits still for 79.2 s.
                "style:change_rate": dict(min_per_min=4.0),
                "cut:naked_splices": dict(max_per_min=12.0),
                # measured 2026-09-16, no plan: the two REJECTED longforms read 1.2 (ab-wheel 8/20) and
                # 0.9/min (spray-tan rev 0) -- neither was rejected for splices. ⚠ No approved organic
                # longform of ours is in the corpus (as for the framing rows); the ad bound is carried
                # and stated. Re-measure when one is approved.
                # qc_style.MIN_SCENES_PER_MIN. The reference cut runs 7.7/min; the rejected ab-wheel
                # cut 2.1.
                "framing:hair_top": dict(min_px=20, edge_frac=0.20),
                "framing:headroom": dict(seg_min_px=20, seg_max_px=70, median_max_px=75),
                "framing:no_wide_level": dict(min_head_frac=0.27),
                "framing:push_coverage": dict(min_spread=1.10, push_ratio=(0.75, 1.40),
                                              level_step=0.02),
                # the ad16x9 numbers. ⚠ Not yet measured on an approved organic longform -- the
                # corpus holds no approved longform of ours (Dan, 2026-09-11 on Zeeshan's follow-
                # along: "Crop in closer by 20-30%"). Re-measure when one is approved.
                "captions:burned": dict(present=False, max_frac=0.10, band=_CAPTION_BAND_16x9,
                                        graphic_ink=dict(CAPTION_GRAPHIC_INK)),
                # the INVERTED rule. See the note above.
                "captions:card_collision": dict(),
                "compliance:banned_screen": dict(**_BANNED),
                # the row that was missing here: the app's before/after screen reached the delivered
                # spray-tan longform for 5.6 s at 18:04 because only /ad-edit template-scanned.
                "compliance:labels": dict(_LABELS),
                "watch:pass": dict(required=True),
                # a hard gate since 2026-09-16 (Phase 3): _shared/deliver/watch.py writes the log,
                # a judge scores every sheet and strip, and no defect may be left open.
                "srt:present": dict(required=True),
                "srt:shape": dict(max_line_chars=48, max_lines=2,
                                  banned_spellings=["GOP"]),
                # 48 chars / 2 lines: longform-edit/cutdown_final_gate.py. "GOP" is Whisper's
                # mis-hearing of "GLP"; it has come back three times. "Zepbound"/"Ozempic" left
                # this list 2026-09-30: organic videos may name the drug (Dan, RO-12 round 2).
            }),
        not_applicable={
            "framing:centering": "a 16:9 content video's layout may put Dan beside a graphic or a "
                                 "screen recording; centring is the layout's call, as for ad16x9",
            "captions:sync": "an organic longform burns no captions, so there is no on-screen "
                             "highlight to synchronise; srt:shape covers the sidecar",
            "captions:graphic_clearance": "no burned captions -- nothing to clear a graphic by",
            "compliance:drug_names": "Dan 2026-09-30: organic videos may name the drug; the "
                                     "brand-name ban is an ad rule",
        },
    ),

    # ------------------------------------------------------------------ vertical Short / Reel
    "short": dict(
        note="A vertical Short cut out of a video we ourselves rendered.",
        rows=_common(
            drop=("compliance:drug_names",),
            **{
                "container:size": dict(size="1080x1920"),
                "container:fps": dict(fps="30000/1001"),
                "container:codec": dict(vcodec="h264", acodec="aac", asr=48000, achannels=2),
                "container:duration": dict(tolerance_s=0.25),
                # 0.25 s: all four shorts/qc.js forks. A Short's target is its own beat sheet.
                "container:frames": dict(),
                "audio:stamp": dict(),
                "audio:stream_integrity": dict(length_tolerance_s=0.15, silent_second_dbfs=-50.0),
                # shorts/*/qc.js already failed on any second under -50 dBFS; kept exactly.
                "style:coverage": dict(min=0.30),
                # a Short is one continuous passage of a longer cut, so it inherits less coverage
                # than a built ad. 0.30 is the lowest APPROVED longform-family reading (website
                # rev 6, 31%) rounded down one point. ⚠ Not measured on the approved Shorts
                # themselves -- the five ab-wheel Shorts Dan approved are cut from Muhammad's
                # master and have not been re-gated. Re-measure when they are.
                "style:static_run": dict(max=30.0),
                "style:change_rate": dict(min_per_min=4.0),
                "cut:naked_splices": dict(max_per_min=12.0),
                # measured 2026-09-16, no plan: v2-short3-offcentre (REJECTED, on centering) reads
                # 14.8/min -- it is cut from a rendered longform whose 6 % alternating punch-ins Dan
                # himself called jump cuts (longform-edit junk pass 5), and the instrument counts them
                # as such. The approved 0:59 cutdowns read 1.0 (Ad 3) and 6.0 (Ad 1 square). ⚠ Not
                # measured on an approved Short of ours; the ad bound is carried and stated.
                "framing:hair_top": dict(min_px=20, edge_frac=0.20),
                "framing:headroom": dict(seg_min_px=30, seg_max_px=70, median_max_px=75),
                # the locked standard, scaled by H/1080 (4 % of a 1920-tall frame = 77 px).
                "framing:centering": dict(max_off_frac=0.06),
                # a hold's median head centre within 6 % of the width of the centre line (65 px at
                # 1080). v2-short3 (rejected, "one of my arms is cut off and there's space on the
                # other side") reads -145 / -104 / -103 px = 13 %. Measured 2026-09-12.
                "framing:no_wide_level": dict(min_head_frac=0.27),
                # the website number scaled to the frame: v2-short3's full-bleed talk reads 566-585
                # px of 1920 = 29.5-30.5 %; ad1-vertical-attempt1's locked-off wide talk (knees in
                # frame) 434-436 = 22.6 %.
                "framing:push_coverage": dict(min_spread=1.10, push_ratio=(0.75, 1.40),
                                              level_step=0.02),
                # ad1-vertical-attempt1 ("truly awful"): 100 % of talk at one crop, spread x1.005;
                # the approved Ad 1 / Ad 2 verticals read x1.22 / x1.25. See checks/framing.py.
                "captions:burned": dict(present=True, min_frac=0.45, band=_CAPTION_BAND_9x16),
                "captions:card_collision": dict(),
                "captions:sync": dict(tolerance_ms=120, silence_before_s=0.30, min_samples=4,
                                      min_state_corr=0.60, min_word_match_frac=0.97),
                # the row two of the four shorts gates did not have at all: full-bleed/qc.js and
                # scored-source/qc.js cannot see a desynced caption.
                "compliance:banned_screen": dict(**_BANNED),
                "compliance:labels": dict(_LABELS),
                "watch:pass": dict(required=True),
                # a hard gate since 2026-09-16 (Phase 3): _shared/deliver/watch.py writes the log,
                # a judge scores every sheet and strip, and no defect may be left open.
            }),
        not_applicable={
            "srt:present": "a Short burns its captions; there is no sidecar deliverable",
            "srt:shape": "no sidecar -- see srt:present",
            "compliance:drug_names": "Dan 2026-09-30: organic videos may name the drug; the "
                                     "brand-name ban is an ad rule",
        },
    ),

    # ------------------------------------------------------------------ full-length organic vertical
    "organic9x16": dict(
        note="The full-length 9:16 vertical of an ORGANIC long-form film we made ourselves, built by "
             "kit9x16 from the 16:9's edit sheet (first one: RO-10, 2026-10-03). Same cut, same "
             "grade, same beats, the 16:9's delivered mix bit for bit; re-laid for a phone with "
             "burned captions. ⚠ NO NUMBER HERE IS NEW. Pacing and speech rows are the PARENT "
             "format's (`longform`: it is the same cut and the same audio); framing, caption and "
             "label rows are the organic vertical's (`short`). Dan, 2026-10-03: an organic film is "
             "not graded on ad pacing (the kit's five ad-pacing design rows are declared not "
             "applicable in build_kit.py for the same reason).",
        rows=_common(
            drop=("compliance:drug_names",),
            **{
                "container:size": dict(size="1080x1920"),
                "container:fps": dict(fps="30000/1001"),
                "container:codec": dict(vcodec="h264", acodec="aac", asr=48000, achannels=2),
                "container:duration": dict(tolerance_s=0.10),
                # the kit renders the sheet's exact frame count (ad9x16's bound), not a floating plan.
                "container:frames": dict(),
                "audio:stamp": dict(),
                "audio:stream_integrity": dict(length_tolerance_s=0.15, silent_second_dbfs=-50.0),
                "junk:dead_air": dict(max_gap_s=2.0),
                # `longform`'s bound, carried with its provenance: the audio IS the approved 16:9's
                # delivered mix, stream-copied, so the speech rows take the bound that mix was
                # approved under. RO-10's mix reads 0.94 s (its 16:9 stamp, 2026-10-01).
                "style:coverage": dict(min=0.40),
                "style:static_run": dict(max=30.0),
                "style:change_rate": dict(min_per_min=4.0),
                # `longform`'s three pacing bounds, unchanged (0.40: qc_style.MIN_COVERAGE; 30 s:
                # Dan's written rule 2026-08-21; 4.0/min: qc_style.MIN_SCENES_PER_MIN). The vertical
                # is the same cut. RO-10's 16:9 reads 68 % / 18.7 s / 10.9 per min. ⚠ NOT `short`'s
                # 0.30: that allowance is for one continuous passage of a longer cut.
                # ⚠ CARRIED, NOT CALIBRATED. Measured 2026-10-03 on RO-10's vertical (built, not
                # yet ruled on by Dan): 35 % / 36.0 s at 1:59 / 7.5 per min. The same cut reads
                # differently in the two layouts: the 16:9 alternates two crops (2608 and 3552 px
                # wide), which shifts its palette and trips change events; the vertical's 1.2x
                # level steps, ramped pushes and glass lower thirds do neither (that 36 s stretch
                # holds two hard punch-ins, three pushes and two lower thirds). So RO-10's
                # vertical FAILS coverage and static_run here and is reported that way. When Dan
                # approves or rejects it, it becomes the corpus entry these two numbers are set
                # from. Do not move them before that, and never to make a build pass.
                "cut:naked_splices": dict(max_per_min=12.0),
                # the bound every format carries (see ad9x16); not measured on an approved organic
                # vertical yet. Re-measure when RO-10's is approved.
                "framing:hair_top": dict(min_px=20, edge_frac=0.20),
                "framing:headroom": dict(seg_min_px=30, seg_max_px=70, median_max_px=75),
                # the locked standard, as `short` (our own footage, hair-anchored; NOT ad9x16's 20,
                # which is the allowance for a re-crop of an outside editor's tighter 16:9).
                "framing:centering": dict(max_off_frac=0.06),
                # as `short` and ad9x16. The kit's standard camera (kit_track --tolerance 20,
                # Dan 2026-10-03) holds him 17 px off centre at the median on RO-10, 92 px at most
                # on a sample; this row grades a hold's MEDIAN (36 source px = 6 %).
                "framing:no_wide_level": dict(min_head_frac=0.27),
                # as `short`: a sheet build has no Dan-window plates; he is always full frame.
                "framing:push_coverage": dict(min_spread=1.10, push_ratio=(0.75, 1.40),
                                              level_step=0.02),
                "captions:burned": dict(present=True, min_frac=0.45, band=_CAPTION_BAND_9x16),
                "captions:card_collision": dict(),
                "captions:sync": dict(tolerance_ms=120, silence_before_s=0.30, min_samples=5,
                                      min_state_corr=0.60, min_word_match_frac=0.97),
                "compliance:banned_screen": dict(**_BANNED),
                "compliance:labels": dict(_LABELS),
                "watch:pass": dict(required=True),
            }),
        not_applicable={
            "srt:present": "the vertical burns its captions; the sidecar belongs to the 16:9",
            "srt:shape": "no sidecar -- see srt:present",
            "compliance:drug_names": "Dan 2026-09-30: organic videos may name the drug; the "
                                     "brand-name ban is an ad rule",
        },
    ),

    # ------------------------------------------------------------------ absbyai.com conversion video
    "website": dict(
        note="The trust video on the analysis page / /start. Six rounds over seven days; rev 4 is "
             "where Dan locked the framing and rev 6 is his final.",
        rows=_common(
            **{
                "container:size": dict(size="1920x1080"),
                "container:fps": dict(fps="30000/1001"),
                "container:codec": dict(vcodec="h264", acodec="aac", asr=48000, achannels=2),
                "container:duration": dict(tolerance_s=0.50),
                "container:frames": dict(),
                "audio:stamp": dict(),
                "audio:stream_integrity": dict(length_tolerance_s=0.15, silent_second_dbfs=-50.0),
                "style:coverage": dict(min=0.28),
                # the three APPROVED revs read 37%, 32% and 31%. 0.28 sits three points under the
                # lowest one Dan accepted. ⚠ This is NOT the longform 0.40: a trust video holds on
                # Dan's face on purpose, and grading it against the ab-wheel number would block the
                # cut he approved. Per-format config is the answer, not a widened bound.
                "style:static_run": dict(max=25.0),
                # website-video/recipe/qc.py check 3, unchanged. The approved revs read 12.2, 13.5
                # and 10.8.
                "style:change_rate": dict(min_per_min=8.0),
                "cut:naked_splices": dict(max_per_min=12.0),
                # measured 2026-09-16, no plan: rev 1 / 2 / 3 (rejected on audio and framing) 0.8 / 2.3 /
                # 3.1, rev 4 / 5 / 6 (APPROVED) 4.4 / 5.0 / 5.2/min -- the approved revs read higher
                # because they carry more pushes and no plan subtracts them here. No website rejection
                # was ever about splices; the ad bound is carried and stated.
                # the approved revs read 12.0, 11.7 and 12.5.
                "framing:hair_top": dict(min_px=20, edge_frac=0.20),
                "framing:headroom": dict(seg_min_px=30, seg_max_px=70, median_max_px=75),
                # THE LOCKED STANDARD (Dan, 2026-09-08; hairgate.py HAIR_MIN/SEG_MIN/SEG_MAX/
                # MEDIAN_MAX/DARK_MAX unchanged). Re-measured with the portable tracker 2026-09-12:
                #   rev 3 (rejected, "hair cut off")   hair top 0 on 661 samples; edge test 661/661
                #   rev 2 (rejected, "excessive space") per-hold min 101-146, median 139
                #   rev 4 (approved)                    per-hold min 43-60, median 56
                #   rev 5 (approved)                    per-hold min 46-59, median 57
                #   rev 6 (approved, his final)         per-hold min 43-70, median 57
                # ⚠ rev 6's opening hold reads EXACTLY 70 -- the approved final passes the
                # per-hold ceiling with zero margin. Not tuned; recorded.
                "framing:no_wide_level": dict(min_head_frac=0.27),
                # hair->chin per talking hold >= 27 % of the frame height. Measured 2026-09-12:
                # rev 1's banned wide shot ("don't ever use this super wide crop") reads 216-262 px
                # = 20.0-24.3 %; rev 4's FAR level (approved) 328-345 = 30.4-32 %; rev 2's loosest
                # 295 = 27.3 %. 0.27 is the midpoint of the rejected wide and the approved FAR.
                "framing:push_coverage": dict(min_spread=1.10, push_ratio=(0.75, 1.40),
                                              level_step=0.02),
                # per-hold median head height spread across the talk: rev 4 reads x1.26 (NEAR and
                # FAR alternate); ad1-vertical-attempt1 x1.005. See checks/framing.py.
                "captions:burned": dict(present=True, min_frac=0.45, band=_CAPTION_BAND_16x9),
                "captions:card_collision": dict(),
                "captions:sync": dict(tolerance_ms=120, silence_before_s=0.30, min_samples=5,
                                      min_state_corr=0.60, min_word_match_frac=0.97),
                "compliance:banned_screen": dict(**_BANNED),
                # measured on rev 4 2026-09-11: best NCC 0.484 over 6,900 frames, nothing over 0.72.
                "compliance:labels": dict(_LABELS),
                "watch:pass": dict(required=True),
                # a hard gate since 2026-09-16 (Phase 3): _shared/deliver/watch.py writes the log,
                # a judge scores every sheet and strip, and no defect may be left open.
            }),
        not_applicable={
            "framing:centering": "the PIP level pushes Dan right by design so a phone sits beside "
                                 "him (rev 4 holds read +278..+355 px); centring is plan-driven here",
            "srt:present": "the website player carries no sidecar; captions are burned",
            "srt:shape": "no sidecar -- see srt:present",
        },
    ),

    # ------------------------------------------------------------------ AI exercise demo
    "exercise-demo": dict(
        note="An AI-Dan exercise demo for the Trainer: a narrated form cue over a seamless looping "
             "rep. ⚠ ITS SHAPE IS NOT A DEFECT. The narration ends and the rep keeps looping, so "
             "the picture legitimately outruns the audio -- which is why 88 of these failed the "
             "`silence` and `length` rows in Docs/VQC_baseline_20260909.md. The allowance below is "
             "MEASURED off the files Dan approved, not widened until they passed.",
        rows=_common(
            drop=("audio:lipsync", "audio:click_at_joins", "cut:min_segment", "cut:jump_cut",
                  "cut:splice_visibility", "captions:graphic_clearance", "captions:within_runtime",
                  "compliance:drug_names", "compliance:negative_events",
                  "compliance:script_fidelity", "junk:repeated_take", "junk:dead_air"),
            **{
                "container:size": dict(size="960x540"),
                "container:fps": dict(fps="24/1"),
                "container:codec": dict(vcodec="h264", acodec="aac", asr=32000, achannels=1),
                # measured 2026-09-11 over the 33 shipped demos in public/exercise-demos: every one
                # is 960x540 @ 24 fps with mono 32 kHz aac. ⚠ EXCEPT plank.mp4, which is 960x536 --
                # a real finding this gate would have caught, reported rather than accommodated.
                "container:duration": dict(tolerance_s=0.25),
                "container:frames": dict(),
                "audio:stamp": dict(synthetic_ok=True),
                # 2026-09-28: every exercise demo is narrated by Dan's cloned MiniMax voice, and
                # exercisegeneration/SKILL.md gates it with `audio_gate.py --synthetic --profile
                # in-app-demo`, the only correct mode for it. A synthetic stamp is therefore the
                # expected stamp here, not a weakened one; without this key the row failed all four
                # batch-5 app encodes that passed the other 38 rows. Scoped to this format only.
                "audio:stream_integrity": dict(length_tolerance_s=0.15, max_audio_short_s=6.5,
                                               silent_second_dbfs=-50.0, allow_silent_lead_s=1),
                # Measured 2026-09-11 across the 33 shipped demos in public/exercise-demos:
                #   picture minus narration   +0.49 s .. +5.59 s  (max: pike-pushup)  -> 6.5 s
                #   leading silent seconds    exactly 1 on 32 of 33, never 2          -> 1
                #   trailing silent seconds   0 on all 33                             -> unchanged
                # The lead allowance is the measurement, with no margin added: a demo that opens
                # with two silent seconds is not like the ones Dan approved and should fail.
                "cut:uncovered_joins": dict(max_per_min=99.0),
                # a seamless loop is one continuous rep repeated: the loop point is a picture
                # discontinuity by construction and there is nothing to cover it with. Effectively
                # off, and stated rather than silently absent.
            }),
        not_applicable={
            "junk:repeated_take": "the narration is Dan's cloned voice reading a form cue: there are "
                                  "no takes, so there is no restart to catch",
            "junk:dead_air": "the narration ends and the rep keeps looping on purpose; the "
                             "silence after the cue is the format, not dead air",
            "style:coverage": "there is nothing to cut away TO: the deliverable is one looping rep "
                              "of one movement, by design (exercisegeneration/SKILL.md)",
            "style:static_run": "same: the shot is the demo, and it is 15-28 s long",
            "style:change_rate": "same",
            "cut:min_segment": "a single generated loop has no framing segments",
            "cut:jump_cut": "a single generated loop has no framing segments",
            "cut:splice_visibility": "a single generated loop has no joins",
            "audio:click_at_joins": "a single generated loop has no joins",
            "audio:lipsync": "the narration is a cloned-voice read laid over a generated loop; it "
                             "was never cut against a source mix, so there is no alignment to hold",
            "captions:burned": "an exercise demo plays muted-first inside the app with no captions",
            "captions:graphic_clearance": "no captions and no graphics",
            "captions:card_collision": "no captions and no cards",
            "captions:within_runtime": "no captions",
            "captions:sync": "no captions",
            "framing:hair_top": "AI-Dan performing a movement is not a talking head; the loop's "
                                "framing is the generated clip's own (exercisegeneration/SKILL.md)",
            "framing:headroom": "no talking head -- see framing:hair_top",
            "framing:centering": "no talking head -- see framing:hair_top",
            "framing:no_wide_level": "a full-body movement IS the wide shot, by design",
            "framing:push_coverage": "one generated loop has no push schedule",
            "compliance:banned_screen": "no app UI appears in a generated exercise demo",
            "compliance:labels": "AI-Dan is not a picture of Dan's physique making a before/after "
                                 "claim; the demos carry the app's own AI disclosure in the UI",
            "compliance:drug_names": "the narration is the movement's form cues only",
            "compliance:script_fidelity": "the form cues are generated with the clip, not cut to a "
                                          "script",
            "compliance:negative_events": "a demo of a movement shows no body-shame imagery",
            "srt:present": "the demos play inside the app with no sidecar",
            "srt:shape": "no sidecar -- see srt:present",
            "watch:pass": "a 15-28 s generated loop with no cuts, no graphics and no captions: the "
                          "boundary strips would have no boundaries to show. Its picture is covered "
                          "by the ghost scan (exercisegeneration/SKILL.md) and by Dan reviewing each "
                          "batch of 9-15 before install. Decided 2026-09-16 (Phase 3)",
            "cut:naked_splices": "a seamless loop is one continuous generated rep; its loop point is "
                                 "a same-scene discontinuity by construction (see cut:uncovered_joins)",
        },
    ),

    # ------------------------------------------------------------------ real B-roll exercise demo
    "exercise-demo-real": dict(
        note="A Trainer exercise demo cut from Dan's REAL gym B-roll (Real Exercise Demos plan, "
             "Handoffs/handoff-20261109-real-broll-exercise-demos.md, 2026-11-09): the main wide take "
             "plus one or two close detail angles of the same movement, cut between reps, with the same "
             "cloned-voice narration over room tone as `exercise-demo`. Sibling of `exercise-demo`, NOT a "
             "relaxation of it: the audio rows are the same rows with the same measured bounds; what "
             "changes is the source (29.97 fps camera footage, real cuts) so the picture rows that a "
             "generated loop could not run now DO run (cut rows, watch pass).",
        rows=_common(
            drop=("audio:lipsync", "audio:click_at_joins", "captions:graphic_clearance",
                  "captions:within_runtime", "compliance:drug_names", "compliance:negative_events",
                  "compliance:script_fidelity", "junk:repeated_take", "junk:dead_air"),
            **{
                "container:size": dict(size="960x540"),
                # the app's demo player size, same as `exercise-demo` (public/exercise-demos).
                "container:fps": dict(fps="30000/1001"),
                # the October 23 library masters are 29.97 fps; the plan keeps the source rate
                # ("do not convert to 24"), so this is the source's rate, not a measured allowance.
                "container:codec": dict(vcodec="h264", acodec="aac", asr=44100, achannels=1),
                # 44.1 kHz: the room-tone bed is generated at 44.1 kHz and the narration resampled to it
                # (the _batch5/mux.py recipe); the older AI demos read 32 kHz only because their mux
                # stream-copied MiniMax's 32 kHz output. Mono AAC as for every shipped demo.
                "container:duration": dict(tolerance_s=0.25),
                "container:frames": dict(),
                "audio:stamp": dict(synthetic_ok=True),
                # cloned-voice narration gated with `audio_gate.py --synthetic --profile in-app-demo`,
                # exactly as `exercise-demo` (see its note).
                "audio:stream_integrity": dict(length_tolerance_s=0.15, max_audio_short_s=6.5,
                                               silent_second_dbfs=-50.0, allow_silent_lead_s=1),
                # the `exercise-demo` bounds unchanged: 1.0 s silent lead (narration starts at 1.0 s
                # over room tone), picture may outrun the narration by the measured 6.5 s.
                "watch:pass": dict(required=True),
                # unlike a generated loop, a real demo HAS boundaries: every cut between the wide take
                # and a detail angle is stripped and judged on the delivered file.
                "cut:naked_splices": dict(max_per_min=12.0),
                # the ad bound (see ad9x16). A demo's cuts change camera angle, so a naked same-scene
                # splice here is a real defect, not a format feature.
            }),
        not_applicable={
            "junk:repeated_take": "the narration is Dan's cloned voice reading the form cues: there are "
                                  "no takes, so there is no restart to catch",
            "junk:dead_air": "the narration ends and the reps keep going to the rest position on purpose "
                             "(about 1 s tail, as `exercise-demo`); that silence is the format",
            "audio:click_at_joins": "the audio is one continuous narration-over-room-tone bed laid AFTER "
                                    "the picture was cut; the picture joins are not audio joins",
            "audio:lipsync": "nobody speaks on camera; the narration is a cloned-voice read laid over "
                             "silent B-roll (the library masters carry no audio)",
            "style:coverage": "a 15-25 s single-exercise demo: the bounds are calibrated on talking-head "
                              "edits (cutaway share of a presenter); here every frame is the exercise",
            "style:static_run": "same: the main wide take IS the demo and runs several reps by design",
            "style:change_rate": "same: two to five shots of one movement, cut between reps",
            "framing:hair_top": "Dan performing a movement is not a talking head; the framing is the "
                                "library master's own, chosen so the whole movement is visible",
            "framing:headroom": "no talking head -- see framing:hair_top",
            "framing:centering": "no talking head -- see framing:hair_top",
            "framing:no_wide_level": "a full-body movement IS the wide shot, by design",
            "framing:push_coverage": "no presenter push schedule; detail angles are separate camera takes",
            "captions:burned": "an exercise demo plays inside the app with no captions (the text lives on "
                               "the exercise sheet)",
            "captions:graphic_clearance": "no captions and no graphics",
            "captions:card_collision": "no captions and no cards",
            "captions:within_runtime": "no captions",
            "captions:sync": "no captions",
            "compliance:banned_screen": "no app UI appears in gym B-roll",
            "compliance:labels": "real footage of Dan exercising, not a before/after or a physique claim; "
                                 "the app shows no AI chip for real demos (plan default 2)",
            "compliance:drug_names": "the narration is the movement's form cues only",
            "compliance:script_fidelity": "the narration is generated from the approved script, not cut "
                                          "from a recording, so there is no edit to drift from it",
            "compliance:negative_events": "a demo of a movement shows no body-shame imagery",
            "srt:present": "the demos play inside the app with no sidecar",
            "srt:shape": "no sidecar -- see srt:present",
        },
    ),
}


# ------------------------------------------------------------------ real B-roll exercise demo, ONE continuous take
# 2026-11-13 (Real Exercise Demos Batch 1, cable-tricep-pushdown). A NEW format, not a changed bound: every row of
# `exercise-demo-real` is kept with the same measured bound, except the two rows that measure CUTS, which a film with no
# cut cannot answer (the gate's own message: "declare this row not applicable (a single continuous take has none)").
# Use it ONLY for a demo that is one unbroken camera take because no detail angle of that exercise is clean (each
# rejected angle is named on the review page). A demo with any cut must use `exercise-demo-real`.
import copy as _copy
_onetake = _copy.deepcopy(FORMATS["exercise-demo-real"])
_onetake["note"] = ("A Trainer exercise demo cut from Dan's REAL gym B-roll as ONE continuous camera take, no cut and no "
                    "detail angle (Real Exercise Demos Batch 1, 2026-11-13). Sibling of `exercise-demo-real` with the same "
                    "audio, container, colour-independent picture and compliance rows and bounds; only the two cut rows "
                    "are declared not applicable, with reasons.")
for _k in ("cut:splice_visibility", "watch:pass"):
    _onetake["rows"].pop(_k, None)
_onetake["not_applicable"].update({
    "cut:splice_visibility": "one continuous camera take: the plan declares no joins because the film has none "
                             "(`edit.json` lists a single shot); `cut:naked_splices` still scans every frame for an "
                             "undeclared same-scene jump",
    "watch:pass": "one continuous camera take has no boundary to strip, and the shared row cannot pass a log with zero "
                  "boundaries. The watch pass is still RUN on the delivered file (frozen runs, black frames, unexplained "
                  "jumps, naked splices: its `watch_pass.json` sits beside the file) and its contact sheet is judged by "
                  "the independent reviewer (`watch/findings.json`); the reviewer's full review of the film is the "
                  "batch's ROUND review file",
})
FORMATS["exercise-demo-real-onetake"] = _onetake
del _onetake, _k


def config_for(fmt, caption_mode=None):
    if fmt not in FORMATS:
        raise SystemExit(f"unknown format {fmt!r}; known: {', '.join(sorted(FORMATS))}")
    if caption_mode is None:
        return FORMATS[fmt]
    if fmt != "website" or caption_mode != "srt":
        raise ValueError(f"unsupported caption_mode {caption_mode!r} for {fmt!r}")
    # WV-01 plan, 2026-09-24: website VSL using the explicitly requested organic
    # adapter's SRT-only delivery. Preserve EVERY non-caption website bound.
    # The source values below are the existing longform caption requirements,
    # not relaxed values fitted to a new render.
    import copy
    config = copy.deepcopy(FORMATS[fmt])
    organic = FORMATS["longform"]
    for key in ("captions:burned", "captions:sync", "captions:graphic_clearance",
                "srt:present", "srt:shape"):
        config["rows"].pop(key, None)
        config["not_applicable"].pop(key, None)
        if key in organic["rows"]:
            config["rows"][key] = copy.deepcopy(organic["rows"][key])
        else:
            config["not_applicable"][key] = (
                "Website SRT mode, WV-01 plan 2026-09-24: "
                + organic["not_applicable"][key])
    config["rows"].pop("captions:card_collision", None)
    config["not_applicable"]["captions:card_collision"] = (
        "Website SRT mode, 2026-10-09: captions are a player-controlled sidecar, "
        "not rendered text over full-screen cards. The SRT shape and runtime remain checked.")
    config["note"] += " Explicit SRT mode: sidecar required; running burned captions prohibited."
    return config


def audit():
    """Every format answers for every row, or this returns what is missing."""
    holes = {}
    for name, f in FORMATS.items():
        missing = [r for r in ALL_ROWS
                   if r not in f["rows"] and r not in f.get("not_applicable", {})]
        both = [r for r in ALL_ROWS
                if r in f["rows"] and r in f.get("not_applicable", {})]
        if missing or both:
            holes[name] = dict(unconfigured=missing, contradictory=both)
    return holes

# Handoff: edit Ads 3, 2 and 4 (trainer / nutritionist / supplements) to the rev-5 standard

**Date:** 2026-08-27
**Project:** Abs By AI — paid ad creative
**Why this exists:** Dan, 2026-08-27 morning planning — *"do you think we should edit some more ads as well?"*
**Business goal:** put the three unadvertised product features into paid creative. The
2026-08-26 paid-spend audit found **AI Trainer, AI Nutritionist and Supplement Audit appear
in ZERO ads and ZERO keywords** on either platform, while `LISTING_COPY.md` was rewritten on
2026-08-21 to lead with exactly those features. These three ads are the fix, and they are
already filmed.

## The finding that makes this worth doing

**Twelve ads were filmed on 2026-08-14 and exactly one has ever been edited.** The roll map
already exists at `/Volumes/Extreme/_edit_work/ad1-8-14/tx/probes.json` (built by
`probe_identify.py`, Whisper `base` over 100 s probes — do not rebuild it):

| roll | ad | subject | status |
|---|---|---|---|
| C1591 | Ad 1 | How AI got me abs | **edited** — rev5 16:9, vertical attempt 3 rev 1 |
| **C1593** | **Ad 3** | **Stop wasting money on personal trainers** | unedited |
| **C1592** | **Ad 2** | **Stop paying human nutritionists** | unedited |
| **C1594** | **Ad 4** | **Stop wasting money on supplements** | unedited |
| C1595 | Ad 5 | Every diet you've tried failed for the same reason | unedited |
| C1597 | Ad 6 | You're not too old to get abs | unedited |
| C1598 | Ad 7 | In 2010 I photoshopped my face on a fitness model | unedited |
| C1599 | Ad 8 | AI showed me my two futures | unedited |
| C1600 | Ad 9 | I tried to get abs with ChatGPT | unedited |
| C1601 | Ad 10 | My dad bod at 38, my abs at 40 | unedited |
| C1602 | Ad 13 | What getting abs was supposed to cost | unedited |
| C1603 | Ad 14 | I watched 400 workout videos and gained weight | unedited |
| C1604 | Ad 15 | I was a dad who swam in a t-shirt | unedited |

**This handoff covers three of them, in this order: C1593 (trainer), C1592 (nutritionist),
C1594 (supplements).** They are chosen because they map one-to-one onto the three product
features the ad audit found completely unadvertised. Each is independently deliverable —
stop after any one.

## Scope — read this before starting

- **16:9 ONLY. Do not build a 9:16 version of any of these.** The vertical treatment is
  still in revision on Ad 1 (attempt 3 rev 1, awaiting Dan's verdict) and would multiply an
  unsettled style decision by three. The 16:9 style system IS settled — `motionlib.J2AD`,
  the `lower_third_bar` form, the rev-5 grade fit and voice chain all shipped and were not
  among Dan's complaints.
- **Build to the rev-5 spec, not to rev-1..rev-4.** `reference/rev5/` is the reproducible
  build of the last approved-standard ad. Reuse `gfx5.py`, `layout5.py`, `captions5.py`,
  `audio5.py`, `qc5.py` rather than re-deriving anything.
- **Do not re-open Ad 1.** It is owned by the vertical revision thread.

## The one thing that could make this a mistake, stated plainly

Ad 1 took five 16:9 revisions before Dan stopped sending notes, and its vertical is on
attempt 3. **Editing three more ads before Ad 1 is signed off risks reproducing a style Dan
has not actually blessed.** Two things make it an acceptable risk anyway: his rev-5 notes
were about *content* choices (which clip on which line, the opening beat) rather than the
style system, and the three ads here are structurally near-identical to each other, so a
correction applies to all three cheaply. **If Dan rejects Ad 1's 16:9 look while this is
running, stop and re-plan rather than finishing the batch.**

## Per-ad procedure

Invoke `/ad-edit`. Full detail is in the skill; this is the order and the traps.

0. **Mount `/Volumes/Extreme/` first** and `export PATH=/Volumes/Extreme/_edit_work/bin:$PATH`
   in every background command — Whisper shells out to a bare `ffmpeg`.
1. **Step 0.4 — check the microphones BEFORE anything else.** Every roll from this shoot
   carries two hard-panned mics ~7.5–8.2 ms apart, and the 8/14 ad roll additionally has the
   **left channel polarity-inverted and clipped in 24,368 samples**. Use
   `pan=mono|c0=c1` (right channel only) at the first audio stage. Run
   `chan_analyse.py` per roll and confirm — do not assume C1592/C1593/C1594 match C1591.
2. **Step 1 — script-driven rough cut.** The finalized teleprompter scripts are the source
   of truth for what should be in the ad; the roll contains slates, resets and "roll it back"
   director talk that must not survive. Word-align against the script, do not eyeball.
3. **Step 2 — take selection.** Each of these rolls contains multiple takes of the hook. Ad 1
   taught that **the slated take is not always the one to use** — Muhammad picked take 1 over
   the slated take 2. Pick on delivery, and log the divergence in the skill's learning log.
4. **Step 3 — zoom cuts, never jump cuts.** Every trim hides under a framing change or an
   insert. 100% of attempt 1's talk at one fixed crop is what made it read as a webcam.
5. **Step 4 — product-demo inserts. This is the paramount part for these three ads**, because
   the whole point is showing the feature. Trainer → the AI Trainer workout screens and the
   exercise demo videos; nutritionist → the meal-plan and macro screens; supplements → the
   Supplement Audit photo flow. ⚠ **The app screen recording hits the banned in-app
   BEFORE/AFTER at 26 s and the email-capture form at 29 s — usable window is 0–25.0 s.**
   QC template-matches against those four banned screens; it will catch you, but late.
6. **Step 5 — graphics.** `motionlib.J2AD` palette, `lower_third_bar`, per `reference/rev5/gfx5.py`.
   Do not re-interpret the style.
7. **Step 6 — burned captions.** Dan's standing request. Use `captions5.py` —
   `anchor="ls"` at `CAP_Y + font.getmetrics()[0]`, advance with `font.getlength()`. The
   `"lt"` anchor bug has now been fixed twice in two files; do not reintroduce it.
8. **Step 7 — pace.** Muhammad's measured 203 wpm is the target; Ad 1 rev-5 hit 198 wpm
   purely through pause removal, with **no script cut and no speed-up**. Measure pace per
   beat, not as a whole-video average.
9. **Step 9 — compliance scan. Non-negotiable.** No side-by-side before/after anywhere
   (sequential only), no email-capture form on screen, `AI GENERATED` label upper-left and
   oversized on every full-frame AI clip, no drug names in any graphic.
10. **Step 10 — QC then the watch pass.** `qc5.py`, then `watch.py` on the exact delivered
    file. **The gate has passed a rejected video before**; the watch pass is what caught the
    invisible overlays, the black opening frames and the frozen cards.

## Deliver to

`/Volumes/Extreme/abs by ai 8:14 shoot | .../EDITED ADS 8-20-26/ad3-fire-your-trainer/`
(and `ad2-…`, `ad4-…`), matching the `ad1-how-ai-got-me-abs/` layout: the master, a 720p
review copy, and a `notes.md` recording every deviation with its reason.

## Budget

**$0.00 AI generation expected** — these are talking-head ads cut from footage that exists,
with Pexels b-roll and PIL graphics. If a beat genuinely needs a generated clip, it falls
under the $25/session standing authorization; state the cost first.

## Exact next action

**Start with C1593, Ad 3, the personal-trainer ad.** It is the strongest of the three
commercially (the AI Trainer is the deepest feature and the one with exercise demo video
already installed), and its script is the tightest.

### Starter prompt

> Execute `Handoffs/handoff-20260827-ads-2-3-4-trainer-nutritionist-supplements.md`.
> Invoke /ad-edit. Build 16:9 only. Work in the order C1593 (Ad 3, trainers) → C1592
> (Ad 2, nutritionists) → C1594 (Ad 4, supplements) and stop when I run out of limit —
> each ad is independently deliverable. Run the mic check per roll before anything else,
> and run the watch pass on the exact delivered file before calling any ad done.

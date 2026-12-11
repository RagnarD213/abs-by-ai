---
name: youtube-packaging
description: "Prepare organic YouTube packaging with title options, description, tracked link, chapters, tags, pinned comment and thumbnails. Use for “package this video,” “get it ready for YouTube” or “make thumbnails.” Scheduling, paid ad setup and cutting Shorts have separate skills."
---
For Abs By AI, first read `Docs/rules/ai-generation.md`, `Docs/rules/thumbnails-covers.md`, `Docs/rules/publishing.md`, `Docs/rules/ads.md` from the project root.

## When to use

Package an Abs By AI YouTube video for upload — SEO title options, description with UTM link + chapters, tags, pinned comment, thumbnails, and Shorts cutdowns. Use whenever Dan asks to get a video ready for YouTube, make thumbnails, or cut Shorts.


> **Shared writing rules (2026-10-06):** before writing, read `.claude/skills/_shared/WRITING-RULES.md`. It holds the rules every writing skill follows and the list of memory entries (`Docs/memory/`) to read. Where it and this skill disagree, the newer dated line wins.

> **Image generation: Codex only (Dan, 2026-10-01).** Every still image this skill generates (backgrounds, plates, AI frames, thumbnails, covers, posts, retouch passes) is made with `.claude/skills/_shared/codex-image.sh` on the ChatGPT subscription. Where the steps below name Nano Banana Pro, Gemini, Seedream, FLUX, `gemini-image.js`, `rep-t2i.js` or `replicate-edit.js` for a still image, use the helper instead. Read `.claude/skills/_shared/IMAGE-GENERATION.md` first. Video generation is unchanged.

Read `_shared/VIDEO-RULES.md` first.

# YouTube video packaging (Abs By AI channel)

Established with Dan on 2026-08-04 while packaging the channel-intro video (V1).
Working example output: `YouTube Content/channel-intro/` (PACKAGING.md, thumbnails, shorts/).

## Permanent visibility gate (Dan, 2026-09-16)

- Never upload any video as Public and never use YouTube native scheduling or `publishAt`.
- Ad video → upload **Unlisted**, always. Never make a separate Public YouTube copy.
- Organic video → never uploaded by us at all (Dan, 2026-10-01): Blotato creates the public YouTube video at release time. No Private holding copy.
- Read the saved visibility back before calling an ad upload complete: `unlisted`. Missing or wrong visibility fails the workflow and must be corrected. If classification is unclear, upload nothing until it is resolved; never Public.

## sixpackabs.com article (2026-10-10)

When this skill is what finishes an organic video's setup (no `/video-setup` run follows), the article step still
applies: follow `/video-setup` Step 6b (long-form: write and commit `sixpackabs/articles/TBD-<slug>.md` with its
`title:` line, and put the article row in the receipt; Shorts: the daily routine `sixpackabs-article-gap-daily`
handles them after release). Ads never get an article.

## Workflow

> **Voice method changed 2026-10-10 (Dan Voice P2B; `_shared/DAN-VOICE.md`).** This skill decides WHAT the piece
> says: build the content plan here (points, facts, numbers, order, the ask, length, Dan's own outline wording word
> for word). The sentences are then drafted by the **`dan-voice-writer`** agent, in a clean call that sees only real
> passages of his. Do not draft the words in this session from the voice rules below, and do not polish what the
> writer returns: on the blind bench, rules in the writer's context made Claude easier to catch (92% against 82%).
> The voice rules below remain as background for the content plan and for the final read. Format, length, cue and
> offer rules in this skill still apply in full.

1. **Transcribe** the video with word timestamps: reuse the delivered build's own word map when it exists, else the shared local Whisper (`_shared/cut/speech.py`, queued by the render queue); the Replicate path in `ad-factory/the-upload/assembly/transcribe.js` is the fallback. The transcript drives titles,
   chapters, and Shorts.
2. **Titles:** give Dan 5 options targeting real search queries (the "get abs with
   AI / ChatGPT fitness / abs at 40" families), with a recommendation.
3. **Description:** written in Dan's voice (`.claude/skills/_shared/DAN-VOICE.md`; no em dashes). Hook line, absbyai.com link with
   `utm_source=youtube&utm_medium=video&utm_campaign=longform&utm_content=<slug>` (the same convention as `/video-setup` Step 3), chapters built
   from the real transcript timestamps, AI-imagery disclosure line, subscribe CTA.
4. **Tags + pinned comment.** Since 2026-10-11 the pinned comment is a question that gets viewers to reply, with no link
   (rules and the post-and-pin procedure: `Docs/PINNED_COMMENTS.md`; `/video-setup` Step 6c).
5. **Thumbnails** — see rules below.
6. **Shorts** — see rules below.
7. **Upload checklist:** Not made for kids; **altered/synthetic content disclosure
   box = YES only when the video has realistic AI-generated footage** (a labeled AI goal still does not
   qualify; rule in `_shared/VIDEO-RULES.md` "AI label on uploads"); custom thumbnail; pinned
   question comment posted + pinned after release (`Docs/PINNED_COMMENTS.md`); end screens once a second video exists.

## Thumbnail rules

**Capitalization (Dan, 2026-10-28): every new or revised YouTube thumbnail capitalizes the first letter of every word, including At, In, To, Me and And. Preserve proper names and acronyms. Example: "This Boring Daily Routine Got Me Abs At 41." This replaces older automatic ALL CAPS thumbnail recipes; preserve existing approved thumbnails unless Dan requests a revision. Full rule: `_shared/VIDEO-RULES.md`, "YouTube thumbnail text".

### Reaction videos (Dan, 2026-11-16)

At least half of the distinct covers actually presented must look like a simulated reaction screenshot, with the reacted-to big-name person in the background and Dan reacting in the foreground. Vary his reactions. Include comparison choices in the count and round up; platform variants count once. See [the shared reaction-cover rule](../_shared/VIDEO-RULES.md#reaction-covers-at-least-half-resemble-the-reaction-dan-2026-11-16), which takes priority over generic topic/physique concepts for that half of a reaction set.

### Required five-choice review (Dan, 2026-10-25)

Follow `_shared/VIDEO-RULES.md`, "Thumbnails: the five, each its own design, always made by Codex": two distinct AI images of Dan acting out the topic, one real pool OR studio photograph, and two concepts chosen by Codex from Dan's actual approved-cover history. Additional AI Dan choices are allowed; do not force object-only alternatives. Read the current pick history and selected images before planning, including the five Calories Shorts C picks. Keep five unique designs and consistent copy, use the Codex subscription with the newest supported stable GPT at high effort, show the five and stop for Dan's picks. Handoffs state this mix. It replaces the 2026-10-13 mix. An A/B test uses Dan's chosen contenders from those five.

### Source-photo variety (Dan, 2026-09-16)

**Screenshot selection (Dan, 2026-09-16):** prioritize authentic frames where Dan’s abs look as clearly defined and ripped as possible. Compare torso definition at thumbnail size, keep face and equipment sharp, and prefer strong light and an extended or contracted torso over an arbitrary timestamp. Hunt the standing introduction as well as exercise reps when requested. Never fabricate definition or substitute a generic physique photo for a requested exercise frame.

Do not reuse the same or near-identical photo across different videos or thumbnail alternatives. Check the thumbnails being kept as well as the new batch before selecting sources. Different crops or backgrounds do not make the same photograph a new choice. Prioritize the exercise shown in the video: kettlebell means kettlebell; ab wheel means ab wheel, not another ab exercise. A specifically requested similar exercise shot is allowed, but must be a different frame. Record each source photo or video timecode in the delivery manifest. Frowning photos are appropriate when Dan requests them for a failure/negative topic. Installation waits when Dan explicitly reserves it for a later task.

**SUPERSEDED 2026-08-07 — read this first.** Dan **rejected** the old
Arial-Black-white-text-with-heavy-black-stroke look and directed that thumbnails
match the **channel banner** instead. The style below is current; the Arial Black
recipe that used to live here is dead. V2's Aug-7 finals
(`thumb-poolstand-*`, `thumb-redshorts-*`) are the reference, NOT its Aug-4/5 ones.

**Review count updated 2026-09-30:** every video gets the five visual choices above. When Dan requests a YouTube A/B test, use his chosen contenders; the review mix does not authorize installation.

**REVISED 2026-08-08 — the big black slab is out.** Dan's note on the first V4 pass:
*"too much black, and I'm shoved over too much to the side… I want my image more
centered in the frame, as centered as possible given the text, and less black."*
The type treatment stays; the **layout** changed:

- **Fill the frame with the photograph, not a black rectangle.** Two working layouts,
  both in `YouTube Long Form Video Content/V4 + V5 - The Ultimate 1 Minute Ab Workout - UPLOADED/working files/build-thumbs-v4.py`:
  - **`scene`** (portrait source): subject cut out at full height and placed at
    ~0.63 of the width, with a **darkened, scenery-only crop of the same photo**
    behind it. Take the background strip from a part of the frame Dan is NOT in
    (e.g. `x 0.00–0.26`) — using a centre crop puts a ghost duplicate of his torso
    behind the text, which looks like an artifact.
  - **`plank`/full-bleed** (landscape source): cover-crop straight to 16:9, no
    background layer needed at all. The 6720×4480 shoot frames lose only ~15%
    vertically, so this is genuinely edge-to-edge photo.
- **Legibility comes from a gradient scrim, not a solid panel** — a horizontal ramp
  for side text, a soft top-left corner ramp for top text. Still not a blur.
- **Text must sit on empty background, never on Dan.** For a horizontal pose (plank),
  the only clear region is the **top band** — put a 2-line headline there and bias the
  16:9 cover crop upward (`ybias≈0.12`) to buy headroom. Cap the font (~84) and check
  the measured text bottom against where his body starts.
- Type unchanged: white caps **Manrope ExtraBold** (`~/Library/Fonts/Manrope.ttf` —
  variable file defaults to ExtraLight, you MUST call
  `set_variation_by_name("ExtraBold")`), red `rgb(201,48,45)` accent bar left of the
  text, logo `logos/03-symbol-left-text.png` **recolored white keeping alpha**,
  `rgb(5,7,11)` as the scrim/darkening colour.
- **When the video is a workout, one of the two variations should show Dan actually
  DOING an exercise**, not a posed physique shot. The 7-31-26 shoot's exercise frames
  are raw **39–66**: 39/40 seated, **41–48 toe touches with the medicine ball**,
  49–59 standing med-ball and bar, 60–66 Spider-Man planks.
- **The exercise has to READ as an ab exercise to someone scrolling.** Dan rejected a
  Spider-Man plank outright — *"I don't like that exercise because it's a push-up,
  which is not an ab exercise."* A plank/push-up shape is out no matter how good the
  frame is. **Toe touches (lying on the mat pressing the medicine ball up) are the
  approved look** — frame **44** is the pick: landscape 6720×4480, face turned up and
  well clear of a top-left text block, abs and ball both prominent, clean grass in the
  upper left. 43 and 45 are the same setup if you need alternates.
- **Exercise frames are raw and unretouched** — the finalized folder has 98 images and
  **zero exercise shots**. Retouch the chosen frame with `/photo-edit` BEFORE building
  the thumbnail (Dan's explicit instruction, 2026-08-08); the finished file goes into
  `photos/finalized social media photos/` as `photo-<frame>_FINAL_PRIMARY.jpg`.
- **Use a radial (elliptical) scrim, not a rectangular one.** A rect scrim with
  separate x/y falloffs leaves a faint visible box edge mid-frame. Anchor an elliptical
  falloff at the corner so it reaches zero smoothly: `d=hypot(x/rw, y/rh)`,
  `alpha = strength*(1-d)**1.35`, skip `d>=1`.
- **Working build script to copy:** `YouTube Long Form Video Content/V4 + V5 - The Ultimate 1 Minute Ab Workout - UPLOADED/working files/build-thumbs.py`
  (adapted from `six-ways-ai-abs/build-thumbs.py`). Takes an output dir + `yes|no` for
  the logo; per-photo crop boxes are fractions of the source, head-top → just below
  waistband.
- **Source photos: `photos/finalized social media photos/`.** (The path this file
  used to give, `photos/finalized photos/`, **does not exist** — corrected 2026-08-08.)
  (Since 2026-10-13 one of the five options is an AI-enhanced or AI-generated image of Dan and two more are AI images of Codex's choice; the pool and studio options stay real photos.)
- **Never AI-repaint Dan's real photos** for the pool and studio options. Composite programmatically
  over the untouched photo. Option 3 is the only place a picture of him may be AI-made (VIDEO-RULES, "Thumbnails: the five").
- **Five review choices per video use distinct images or designs and the SAME text, unless Dan requests copy alternatives.**
- **Dan's hard rule: abs visible in every variation, and text must NEVER overlap them.**
- **The 7-31-26 pool shoot is 2747×4096 portrait, so a straight 16:9 crop cannot hold
  face and abs at once** (needs ~3900px width). Thumbnails from it must be composites —
  which the panel layout above already is.
- **Prefer a photo that previews the video's content over a generic physique shot.**
  For V4 (1-minute ab workout) `photo-49` won because Dan is holding a medicine ball
  on a mat — the actual equipment in that workout.
- Canvas 1280×720 JPG under 2 MB.
- Finals go in `social media graphics/youtube/thumbnails/<Video Name>/` (own subfolder
  per video, never loose files). Keep `-nologo` variants alongside the `-FINAL`s.
- Installing fonts needs no permission.
- **Save location (Dan's standing instruction, 2026-08-04):** finalized thumbnails
  go in `social media graphics/youtube/thumbnails/<Video Name>/` — always create
  a subfolder named for the video and save all of that video's thumbnail
  variations inside it. Never dump loose files into `thumbnails/` itself.
- Working command pattern: see the `thumb-towel-v1` / `thumb-flag-v1` recipe in
  the channel-intro session — crop/scale to 1280×720, then one drawtext per line.

### Approved look: real workout shot, block headline upper left (Dan, 2026-10-11)

Dan picked this over a pool photo, a studio photo and two AI images for RO-07 "Why You MUST Work Out Every Day": a real
frame of him exercising (fast jump rope, face and abs visible, graded and sharpened only), full bleed, with the headline
as two stacked blocks (black on yellow, white on black) in the upper left, horizontal, as large as fits with 30 px
clear of him and a small margin from the left and top edges. He asked for it to be moved there from a small tilted
sticker at the bottom left. Offer it for workout videos. Build: `thumbnails/Why You MUST Work Out Every Day/_build-2026-10-11/r2/build2.py`.
A tall photo gets room for the text with a Codex extension of the background to the LEFT only (seed: the real crop at
the right, a blurred stretch of its own edge at the left, the composition lock paragraph), then the whole real crop is
pasted back over its side with a 70 px feathered seam. Both tries held position on the first take.

### Approved look: AI picture of Dan on the left, tall stacked words on the right, navy (Dan, 2026-10-13)

Dan picked this for RO-19 "My First Spray Tan" over a pool photo, a studio photo and two other AI images: a Codex picture of
him in the video's subject (in a tanning tent, being sprayed) on the left half, and three words stacked on the right in tall
condensed caps (Impact), every line set to the same width, white on navy with a gold bar under the stack and a soft shadow.
Codex first made it pale pink on plum; he asked for "more masculine color variations" and chose navy from navy, black, steel,
dark red and forest green. **Brief Codex without pink, plum, purple or pastel palettes** (memory `thumbnail-masculine-colours`).
To change the colour of a picture he already likes, do not regenerate it: re-colour only the background's hue range in code and
leave his skin alone (`thumbnails/My First Spray Tan/_build-2026-10-13/build_v3.py`, `recolour()`). He also changed the words
from the title (MY FIRST SPRAY TAN) to SPRAY TANNING GUIDE.
**Letting Codex choose options 3 to 5:** one text call to Codex (`codex exec -m gpt-6.1-sol`, high) returned the three concepts,
their image prompts and a layout each as JSON, told what options 1 and 2 already look like; its prompts then went to
`codex-image.sh` unchanged. All three came back usable on the first take (`_build-2026-10-13/assets/plan_prompt.txt`).

### Widening a portrait photo to 16:9 with generative fill (added 2026-08-30)

Dan's brief on the 3-minute-total-body thumbnail: *"reduce the blur effect and use a
generative fill to fill in the background area… so the whole frame is filled with
something that looks like a real image, like the Top 10 Ab Tips thumbnail."* The
`scene` layout above fakes this with a darkened crop of the same photo; this replaces
it with a real photographic extension. Working build in
`social media graphics/youtube/thumbnails/3 Minute Total Body Home Workout/_build-2026-08-30/`
(`mkseed.py` → `comp.py` → `build-thumbs.py`, plus the exact prompts).

**The pipeline, and every step earns its place:**
1. **Seed canvas.** Place the portrait at full canvas height on a 16:9 canvas, subject
   torso-centre at ~0.66 of the width, and fill the empty sides with a **horizontally
   stretched, heavily blurred copy of the photo's own edge strip** (take ~32% of the
   width, resize to the gap, `GaussianBlur(gap/22)`). Do NOT leave the gap flat white
   and do NOT mirror: a blurred stretch carries the correct vertical banding (sky,
   tree line, fence, grass) with no recognisable structure for the model to duplicate.
   Real photo ends up 43–52% of the frame; the model paints the rest.
2. **Generate** the background with `_shared/codex-image.sh` (Codex only since 2026-10-01; the 2026-08-30 build used `gemini-3-pro-image`, $0.134, now locked behind `ALLOW_API_IMAGE=1`). Upscale locally if the deliverable needs it.
3. **Composite the REAL subject back** over the generated background (below).
4. Cover-crop to 1280×720, scrim, type.

⚠ **THE MODEL SILENTLY RE-CENTRES THE SUBJECT, AND THAT ALONE WOULD PUT THE HEADLINE
ON TOP OF HIM.** First take moved his torso centre from **0.660 → 0.508** — while
preserving his size and vertical position *exactly* (torso width 0.1519 → 0.1500, head
top 0.062 → 0.062). It is a pure horizontal translation, i.e. the model "improving" the
composition. **A COMPOSITION LOCK paragraph fixes it completely** (verbatim in
`po-place.txt`): state that the picture is *deliberately* off-centre, that the empty
left half is negative space for a designer's headline, that he must land at exactly the
same horizontal position as the input, and that **moving him toward the centre is a
complete failure even if it would be a better-balanced photograph**. Re-measured after:
centre **0.660**, torso width **0.1519** — exact. Locking pixels does not work; locking
*intent* does.

⚠ **ASK FOR REDUCED BLUR ACROSS THE WHOLE WIDTH, NOT JUST IN THE FILL.** These shoot
frames are shot wide open and the background is unreadable mush. Instructing the model
to re-render the background "with MODERATELY REDUCED blur, so a viewer can read the
fence rails, the tree trunks and the texture of the grass — but still a real photograph
with real depth of field, the man still the sharpest thing in frame" is what turns the
bokeh into a legible real place. Say explicitly that edge-to-edge sharpness would look
artificial, or it flattens the depth entirely.

**The subject must be composited back — the model re-renders his face and body.** The
standing "never AI-repaint Dan's real photos" rule still holds; only the *background*
is generated. Recipe (`comp.py`):
- Vision person mask (`personmask.swift`, in `.claude/skills/shorts/reference/recentre/`)
  on both the real strip and the generated frame.
- Register by maximising mask IoU over dx∈±40, dy∈±26. Measured on all three:
  **dx=0, dy 0/−2, IoU 0.94–0.99** — the composition lock makes registration trivial.
- Erode the mask (`MinFilter(7)`) then feather (`GaussianBlur(2.2)`) so you never take
  the original's blurry background rim; that is what prevents a halo. Verified at 4×:
  no cut-out edge, no colour fringe.
- Tone-match the real subject to the generated one with per-channel gains on the mask
  core, clipped to [0.88, 1.14] — landed 0.99–1.03 on all three.

⚠ **THE BOTTOM OF A KETTLEBELL/DEADLIFT REP FAILS DAN'S OWN ABS-VISIBLE RULE.** He asked
for a mid-lift action shot; every bottom-position frame (26/27/30/31/34/37) has him
hinged forward with the abs compressed into folds that vanish at grid size. Use the
**top** of the lift instead — standing tall holding the bell still reads as the exercise
and the abs are extended and crisp. Check the torso at 1:1 before committing to an
"action" frame.

**Assert text clearance on the finished file, not the plan.** Person-mask the rendered
1280×720 thumbnail, take the band between the headline's top and bottom y, find the
subject's leftmost column, and require ≥25 px of clearance from the measured text right
edge. This batch: 62 / 103 / 111 px.

⚠ **`logos/03-symbol-left-text.png` NO LONGER EXISTS** — that folder was reorganised and
now holds only banner drafts. The same white wordmark with alpha is at
**`Media/video_edit/work/logo_white.png`** (360×111, identical to `public/img/logo.png`).
It is already white, so the recolour step in the old scripts is now a no-op.


### Ad thumbnails, two styles per video (added 2026-09-10)

Built for the five finished ads (`Docs/AD_VIDEO_IDS.md`): per video, **A = studio cutout on a Brandon
Carter ground, B = pool-shoot photo widened by gen-fill in the house style**, same copy on both (Dan edits
copy). Working build + delivery notes: `social media graphics/youtube/thumbnails/_finished-ads-build-2026-09-10/`
(`DELIVERY.md` has the picks, cost and traps). The BC device library (Anton grunge/stroke type, red wash,
embers, rim glow, zigzag/curved arrows, brush, red ring) lives in
`…/The 17 Dollar Ab Wheel Beats Every Crunch/_build-2026-09-01/build.py|build2.py` — import it, don't rewrite it.
- ⚠ **The composition lock can still fail: check `comp.py`'s IoU.** One of six fills slid Dan 0.11 W to the
  right while keeping his size; the registration hit its ±40 px search limit at IoU 0.29 and a widened search
  still left the generated head peeking out above the real one. **IoU < 0.9 or a search-limit hit = regenerate
  (with Codex), never widen the search and ship.** Frames where he touches the strip edge are the ones at risk.
- ⚠ **`personmask` is `personmask OUTDIR IN...`** — the `mask IN` form in the 3-min `comp.py` exits 0 and writes
  nothing.
- **Fit type to the mask with a 45 px margin, assert 25 px on the finished file** — the mask re-measured after
  scrim + text reads 5–15 px tighter than on the bare photo.
- A prop can be the ad's own subject: Ad 1's phone shows the AI goal picture (labelled). Dan's REAL photo is
  still never repainted.


### Compliance and format rules for AD thumbnails (Dan, 2026-09-10)

- **No claims in thumbnail copy.** Thumbnails on ad videos are rarely seen but ARE scrutinised by Google Ads
  compliance. "THIS PICTURE GOT ME ABS" was rejected for that reason and became "HOW TO USE AI TO GET IN SHAPE".
  Write the headline as a how-to, a topic or a command — never a result, a before/after promise or a number.
- **A vertical (9:16) video gets a 9:16 thumbnail** (1080x1920): headline in the top band above him, subject in
  the lower ~60 %, vertical scrim. Never hand a 16:9 file to a vertical ad.
- **Crop the pool-shoot photos AT THE WAISTLINE** (measured per photo on a ruler sheet: 247 → 0.675, 172 → 0.605,
  221 → 0.70, 138 → 0.72 of source height) so the swim brief never reads — "make it look like regular shorts".
  A sliver of waistband is fine; a visible brief is not.
- **Studio cutouts need their own measured `waist_frac` too — never reuse 0.60.** blue-89 (a head-to-hip frame)
  was 0.60; the head-to-knee hands-on-hips frames sit much lower: blue-247 waistband top 0.61 → use **0.645**,
  white-23 0.665 → **0.695**. At 0.60 both cut through the abs (Ad 5, 2026-09-10). Ruler sheet first, every photo.
  Ad 5 build: `thumbnails/Ad 5 Every Diet You've Tried Failed For The Same Reason/_build-2026-09-10/build.py`.
- **"Clean / trustable / modern" = the O1 dark-studio recipe, not the Brandon Carter devices.** Dan asked for it on
  Ad 1 and again on Ad 5 (both 09-10) after seeing the grunge/ember/red-wash version: Manrope ExtraBold caps, red
  accent bar, wordmark top-left, cutout on a charcoal ground with a soft white spot (O1), or his own seamless extruded
  (O2). Parametrised per photo in `…/Ad 5 …/_build-2026-09-10/build_clean.py` (from `r3/build_ad1clean.py`). For an ad
  thumbnail, default to this look first and show BOTH grounds — Dan picked O1 dark for Ad 1 but **O2 light (white
  backdrop) for Ad 5** ("That looks better to me"), so neither is a settled default.
- Gen-fill seeds that carry his elbow at the strip edge, and cutouts on a flat placeholder, both invite the model to
  slide/shrink him — `comp2.py` / `env/comp_env.py` refuse at IoU < 0.9; regenerate, and for cutout-on-placeholder
  seeds say explicitly that the frame cuts him at mid-thigh and no legs/feet are to be added.
- Environment composites (real cutout over a generated scene: yacht deck, rooftop pool) live in
  `_finished-ads-build-2026-09-10/r2/env/`; the clean full-res photos are in `photos/ai-environment composites 9-10-26/`.

## Shorts

**Use `/shorts` — it supersedes this section.** Every short's audio goes through
`.claude/skills/_shared/audio` and must carry `audio_gate.py`'s PASS stamp before it is uploaded
(`/shorts` `qc.js` and `deliver.js` refuse an unstamped file). That skill carries the full pipeline
(silence-snapped cuts, per-shot classification, the graphics band, captions, QC) plus
working code in `.claude/skills/shorts/reference/`. The rules below are the summary only.

- **Dan picks the segments, not Claude.** Give him a shortlist with the verbatim spoken
  text and timecodes; he picks by letter.
- A Short must **stand alone with its own reason to watch** — "random clips from the
  video" was explicitly rejected.
- **Never crop through a graphic.** Anything with text, numbers or UI gets the whole
  16:9 frame scaled into the vertical frame, never a centre crop.
- **If the subject fills the frame, give graphics their own band** rather than hunting
  for a gap — measure region clearance first. See `/shorts` Step 6.
- Captions: ONLY from Whisper word timestamps; placement and type per the Soft Blue shorts standard in `GRAPHICS-STANDARDS.md` (the older Arial/MarginV 690 spec is the J2 layout). Source frame rate.
- Post cadence: the Shorts calendar, `Docs/SHORTS_RELEASE_CALENDAR.md` (Dan, 2026-10-17: Mon, Tue, Fri, Sat for Shorts cut from long-forms, Thursday for dedicated Shorts, never before the parent is public).

## Configuring YouTube Studio directly (learned 2026-08-08 — do not re-derive)

Dan's expectation is that Claude **applies** the packaging in Studio, not just writes
a document. All of it is drivable through the Chrome MCP except pushing the video
file itself.

**SUPERSEDED 2026-09-09/10 — Claude uploads and sets thumbnails by API now.**
`scripts/youtube/upload.js` does a resumable Data API upload of any size. As of 2026-09-16 it deliberately rejects
`--privacy public` and `--publish-at`; organic release timing belongs to Blotato. It takes
`--thumbnail <jpg|png ≤2 MB>` (thumbnails.set after the upload) and
`--synthetic true|false` (the altered-content disclosure). First scheduled long-form
through the retired native-scheduling path was "The $17 Ab Wheel Beats Every Crunch", 1.05 GB master, plus its 5 Shorts.
**Swapping the thumbnail on a video already up:** `node scripts/youtube/set-thumbnail.js
--video <id> --file <jpg> --out readback.jpg` (thumbnails.set, then waits for the new image
to serve and saves it; compare a downscaled grey diff, not bytes). First used 2026-09-10
on the five finished-ad videos. Traps: (1) every size 404s for a minute or two right after
a set; (2) the BARE `maxresdefault.jpg` can keep serving the old image from a CDN edge while
`?cb=<n>` and every smaller size are already new — that is lag, not a failed set; (3) a 9:16
thumbnail on a long (non-Short) video is served 1280×720 with a blurred zoomed copy of itself
filling the sides, so compare only the centre strip.
**Still Studio-only (the token has `youtube.upload` + `youtube.readonly`, not
`youtube.force-ssl`):** pinned comment (done on the watch page in Chrome, `Docs/PINNED_COMMENTS.md`), playlists, end screens, captions upload, and
the thumbnail A/B "Test & Compare". The browser tricks below are for those.
Old note, for history: long-form files are 0.4–3 GB and a 3 GB blob crashes the tab,
which is why the file drag used to be Dan's.

**Getting the THUMBNAIL file in — three methods, only the third works on Studio:**
1. ❌ **localhost `fetch` → DataTransfer** (the technique that works on Play Console):
   **blocked by studio.youtube.com's CSP.** The request never leaves Chrome; the fetch
   just hangs until aborted and the local server logs nothing.
2. ✅ **`file_upload` MCP tool** works now (`/video-setup` Step 6 and `/coverimage` Step 8 use it; the 2026-08-08 "paths" validation error is gone). Prefer it over the clipboard method below.
3. ✅ **Clipboard image + a `paste` event.** Put the JPEG on the macOS clipboard
   (`osascript -e 'set the clipboard to (read (POSIX file "…") as «class JPEG»)'`),
   register a capture-phase `document` `paste` listener that takes
   `ev.clipboardData.files[0]`, `preventDefault()`s, wraps it in a `File`, assigns it
   to `input#file-loader` via `DataTransfer`, and dispatches `change`. Then click a
   neutral spot and send `cmd+v`. **No clipboard permission is needed** this way —
   `navigator.clipboard.read()` DOES need one and just freezes the renderer (45s CDP
   timeout) with no visible prompt.
   **After the change event, `input.files.length` reads 0. That is Studio consuming
   and clearing the input — success, not failure. Verify in the Thumbnail section, not
   the input.** Remember the listener dies on navigation; if it wouldn't, remove it.

**Pasting the DESCRIPTION:** `pbcopy` under the default locale mangles UTF-8 —
em-dashes arrive as `,Äî`. Export `LANG=en_US.UTF-8 LC_ALL=en_US.UTF-8` before
`pbcopy`, and round-trip `pbpaste | grep "—"` to confirm before pasting.

**Other Studio quirks:**
- The upload stepper **refuses to advance while any required field is unanswered** —
  in practice "Is this video made for kids?". Answer it first or nothing else is reachable.
- `Escape` closes the **whole** dialog, not just a sub-editor. Fields already showing
  "Saved as private" are safe, but reload and re-verify rather than assuming.
- The content-list row caches the old title/thumbnail after saving. **Reload before
  concluding a write failed.**
- Ref-based clicks fail on the "Edit draft" button; use screenshot coordinates.
- Scrolling with the cursor over the description box scrolls the textarea, not the
  dialog. Put the cursor over the right-hand preview column instead.
- The schedule **time** field is a combobox: typing "5:00 PM" fills the box but may not
  commit. Scroll the list and click the real option.
- Tags are inherited from the previous upload via "Reuse details" — **add** the
  video-specific ones rather than replacing Dan's channel tags.
- Timezone "Local Time" is GMT-05:00 (Dan is Central).

## Hygiene

- `YouTube Content/` and `photos/` are git-ignored — keep all media out of the
  public repo.
- Zero AI generations against the production app; images only through Codex on the subscription (`IMAGE-GENERATION.md`), transcription local.

---
name: make-ad
description: "AI-generated ad production and revisions, including MadMuscles-style vertical ads with generated characters, voiceover and clips. Matches “make an AI video ad” or “ad variant.” Check the Abs By AI production pause first. Filmed ads and organic edits use other skills."
---

For every video edit, run the [smudge check](../_shared/smudge/README.md) on new and reused layers before compositing. Inspect the actual export in motion in every framing and record coverage in the existing review.

**Round 1.** If anything sits on a virtual counter, [compare many realistic setups first](../../../Docs/rules/video-editing.md#first-round-realism-for-virtual-counters). After required intake and admission, make this the first creative task. Give every option maximum effort on the actual footage. Preserve approved setups unless a change is requested.

For Abs By AI, first read `Docs/rules/video-editing.md`, `Docs/rules/ads.md`, `Docs/rules/copy-and-scripts.md` from the project root.

Choose the next review milestone using [daytime and overnight review pacing](../_shared/PRE-RENDER-APPROVAL.md#daytime-and-overnight-review-pacing). Apply it when starting or resuming an edit. Finish the full review cut once critical decisions such as new backgrounds and counters are settled. This timing takes precedence over older routine approval stops below. Respect explicit holds and required permissions.

## When to use

End-to-end production of an AI-generated video ad for Abs By AI, MadMuscles-style
(9:16 vertical, 60–110s, AI characters + voiceover, stitched from 5–10s clips).
Use this skill whenever Dan asks to make an ad, video ad, ad creative, ad variant,
"MadMuscles-style" content, or to continue ad production at ANY stage (script,
character sheet, voiceover, clips, assembly, variants) — even if he doesn't say
"/make-ad". Also use when reviewing or revising a previously produced ad.


For transformation photos, use the framing, live-camera break and first-person labels in the shared VIDEO-RULES.md section “Transformation photos in every video edit.” Check each subject’s centering, arm room and visible clothing in the rendered card.

For sales-video work, follow the [direct-response editing rule](../_shared/VIDEO-RULES.md#direct-response-video-editing). Preserve the approved delivery, make routine proof decisions in the edit and use Dan’s review time for choices that affect conversion.
When establishing Dan’s Six Pack Shortcuts or SixPackAbs.com channel history, use the [two-shot desktop YouTube credibility standard](../_shared/VIDEO-RULES.md#sixpackabscom-channel-credibility): Dan speaking, then Dan exercising shirtless, with genuine view and subscriber counts visible in both.

For transformation photos, use the framing, live-camera break and first-person labels in the shared VIDEO-RULES.md section “Transformation photos in every video edit.” Check each subject’s centering, arm room and visible clothing in the rendered card.

For moving AI scenes that require disclosure, use **Dramatization - AI Generated Animation** in phone-readable gray type centered at the bottom of the generated picture for its full duration. Follow the [shared scene disclosure standard](../_shared/VIDEO-RULES.md#ai-generated-scene-disclosures), including for clips inside other footage. It supersedes older moving-scene label examples.

Choose the next review milestone using [daytime and overnight review pacing](../_shared/PRE-RENDER-APPROVAL.md#daytime-and-overnight-review-pacing). Apply it when starting or resuming an edit. Finish the full review cut once critical decisions such as new backgrounds and counters are settled. This timing takes precedence over older routine approval stops below. Respect explicit holds and required permissions.


## Edit slot first (Dan, 2026-10-21)

At most 5 edits do production at once. Before this edit's first production step (render-queue job, AI generation,
build) and on every resume, run `python3 .claude/skills/_shared/editcap/editcap.py acquire <JOB> --title "<title>"
--type <LFC|SFC|SFL|AD>`. Exit 3 = waiting: no rendering, generating, building or spending (read-only prep is fine);
run `python3 .claude/skills/_shared/editcap/editcap.py wait <JOB>` with `run_in_background`, tell Dan the place in line
in one line, end the turn, and continue when it exits. Review page up or stopping for Dan: `editcap.py release <JOB>
--review`. Edit finished: `editcap.py release <JOB>` (if it prints `WAKE claude <id>`, send that session the message).
Rule: `_shared/VIDEO-RULES.md`, "Active edit cap"; tool: `_shared/editcap/README.md`.

## Video editing task names (Dan, 2026-12-12)

Use the [shared video editing sidebar naming rule](../_shared/VIDEO-RULES.md#video-editing-task-names-dan-2026-12-12) at the start of an editing or review task. Support work within an existing edit keeps that task's name and round.

> **Image generation: Codex only (Dan, 2026-10-01).** Every still image this skill generates (backgrounds, plates, AI frames, thumbnails, covers, posts, retouch passes) is made with `.claude/skills/_shared/codex-image.sh` on the ChatGPT subscription. Where the steps below name Nano Banana Pro, Gemini, Seedream, FLUX, `gemini-image.js`, `rep-t2i.js` or `replicate-edit.js` for a still image, use the helper instead. Read `.claude/skills/_shared/IMAGE-GENERATION.md` first. Video generation is unchanged.

Read `_shared/VIDEO-RULES.md` first.

## Default jump-cut and junk-footage QC (Dan, 2026-09-29)

Follow [CUT-CONTINUITY-QC.md](../_shared/CUT-CONTINUITY-QC.md) during source selection, before approval previews, and on the exact final candidate. Inspect every actual source/picture join, including reused composites, for a presenter jump without a distinct fixed wide/tight cut or complete approved clip cover. Fix uncovered jumps and recheck every boundary the repair creates. Detect and remove confirmed unscripted noises, empty lead-ins, unnecessary pauses and off-camera resets while protecting complete words, natural breaths and teaching action. Native consecutive frames plus moving/audio context are required; sparse scans and ASR alone cannot clear a join or authorize deletion. Keep the current still/frame, motion and full-render approval boundaries. This dated rule supersedes older suggestions that a pose match or audio fade alone clears a naked cut.

## Approval before the full render (Dan, 2026-09-26)

> **ROUND METHOD, READ FIRST (Dan, 2026-09-28):** follow [PRE-RENDER-APPROVAL.md](../_shared/PRE-RENDER-APPROVAL.md), Codex's stepwise approach. Never one-shot a video. In order, each its own small round with a handoff: (1) look: colour/crop/audio options; (2) EVERY graphic as a still screenshot on its real frame with exact copy, times and the speech around it, Dan edits and approves each, then moving previews; (3) every clip in context, AI clips concept, then start/end frames, then motion; (4) the FIRST MINUTE finished; (5) only then the full video. Record every decision with hashes; show only what changed; 2-3 options max. Graphics are [Soft Blue Light](../_shared/GRAPHICS-STANDARDS.md) ([how](../_shared/SOFTBLUE.md)). This overrides any older "one shot", "full v1 then revise" or "sample then full cut" instruction below.

## Graphics: Soft Blue Light in every video (Dan, 2026-09-26)

Every new or revised graphic uses the approved Soft Blue Light family, and every lower third uses the Motivation format with a topic that fits the narration. Spec: [GRAPHICS-STANDARDS.md](../_shared/GRAPHICS-STANDARDS.md). Build with [`_shared/softblue.py`](../_shared/softblue.py); calls, placement and aspect handling are in [SOFTBLUE.md](../_shared/SOFTBLUE.md). Older palettes and graphic systems described further down (J2/olive, `motionlib` GREEN/J2AD/MIL/PAPER, graphics rebuilt from Muhammad's) are historical: use them only to reproduce or format-convert an approved export whose graphics are not being revised. Cutting, camera colour, audio, captions and transitions keep the rules below.

For AI-generated ads: end cards, CTA and any text card use `softblue` (`scene_cta`, `glass`, `field`) in 9:16. The caption spec and the persistent micro-disclaimer below are unchanged.

**Left-third text/list graphics (Dan, 2026-09-28):** use the approved 3A card exactly in every horizontal video (`softblue.left_third`, fixed presenter via `softblue.shift_presenter`); squares put the full-width card at the bottom; verticals keep the full-frame camera crop with the card over it at the bottom (locked 2026-09-28); never the card mid-frame over Dan. Spec and references: the 3A section of [GRAPHICS-STANDARDS.md](../_shared/GRAPHICS-STANDARDS.md). Adapt only the heading and points, and show one short contextual sample before a full edit.

# Make-Ad: AI Video Ad Production for Abs By AI

## Standing rule — label Dan's REAL pictures (Dan, 2026-09-11)

- **A before and after picture are the SAME PERSON** (Dan, 2026-09-12: *"don't mix before-and-after pictures… That doesn't really make sense if you change the person."*). Never pair one person's before with another's after — in an app recording, a result screen, a card or a thumbnail. If that person's after does not exist, generate it for THEM through the live product (a real generation, never a composite) or change the before so the pair matches. ⚠ The only real app recording in the asset library uploads a man who is NOT Dan, so every phone demo cut from it inherits this.
- **Dan's REAL after pictures carry a burned label: "Real picture of me — not AI-generated"** (Dan, 2026-09-11: viewers were taking his real photos for AI). Every real photo-shoot or studio picture of Dan shown as a result gets it for its full duration, in the same chip style as the AI label. AI images of Dan keep "AI-GENERATED". The two labels are mutually exclusive: every picture of Dan's physique carries exactly one of them.
- ⚠ **LABEL PLACEMENT — NEVER OVER HIS FACE AND NEVER OVER HIS ABS** (Dan, 2026-09-12, on the Ad 2 square: *"the label will not block my face or my abs… put it above my head, to the side, or somewhere that it doesn't block my face and my abs in all of these after pictures"*). This REPLACES the old "low on the frame, at the shorts/waistline" rule, which is what put the chip across his lower abs. Put it **above his head, off to one side, or anywhere in the frame his body does not occupy** — still inside the safe area, still large enough to read, still clear of the caption band. **The picture exists to show the physique; a label over the abs defeats the picture.** Choose the position by MEASURING him on the RENDERED frame (person mask → the bounding box of head + torso, then place the chip in the largest clear band), never at a fixed y — every photo frames him differently. If nothing is clear enough, shrink the chip or move it to a corner before you put it on him. Applies to BOTH labels on any picture of Dan.
  This applies in every aspect ratio and in every skill that puts a picture of Dan on screen (ads, longforms, shorts, website video, verticals). First applied on the Ad 5 vertical revisions (`Handoffs/handoff-20260911-ad5-vertical-revisions.md`).

**STATUS: v2 — updated 2026-07-30 after the completed "The Upload" pilot** (two
finished ads: narrator cut + first-person cut, total spend ~$40, both in
`ad-factory/the-upload/final/`). Every ⚠️ assumption was tested; the answers live in
the Lessons section at the bottom — READ IT BEFORE GENERATING ANYTHING. Keep updating
Lessons after every ad — this skill is supposed to get smarter each time.

## The one-paragraph mental model

Nobody generates a 90-second ad in one shot. An ad is ~10 short clips (5–10s each)
stitched in an editor with ONE continuous voiceover carrying the story across cuts —
the unbroken voice is what makes separate clips feel like one film. Characters stay
consistent because every clip is generated from the same written "character bible"
plus the same 3–4 reference photos. Dan approves at fixed gates; everything between
gates is Claude's to execute autonomously.

## Ground rules

- **Dan is non-technical.** Explain each step's result in plain language.
- **Every generation batch costs real money.** Before any batch (images, VO, clips),
  state the estimated cost and get Dan's OK if it exceeds ~$20. Check the Replicate
  balance is comfortably above $20 first — below that, Replicate throttles to
  6 requests/min (bit us during the FLUX work).
- **All models run on Replicate** via `REPLICATE_API_TOKEN` (in Railway env; read it
  the way the bake-off harnesses did). One account, one bill.
- **Work files live in `ad-factory/<ad-slug>/`** in the project root, which must be
  git-ignored (the repo is public; also keeps video files out of git). Layout:
  `script.md`, `character/`, `vo/`, `clips/`, `assembly/`, `final/`.
- **Approval gates are hard stops.** Never proceed past a gate on an old approval —
  a script change after clips exist means regenerating clips.

## Model routing (verified in production during the pilot, 2026-07-30)

| Job | Model (slug) | Notes | Verified cost |
|---|---|---|---|
| Character stills + B-roll start frames | `google/nano-banana-pro` | Face consistency = pass the close-up still as `image_input` on every call | ~$0.13/image |
| Dialogue clips (character speaks on camera) | `google/veo-3.1` | The ONLY way to do talking scenes (lip-sync repaint is banned — see Lessons). Output geometry unpredictable: ALWAYS cropdetect | $0.40/s with audio ($3.20 per 8s take) |
| B-roll clips | `kwaivgi/kling-v3-video`, mode `standard` (720p) | **NO reference-image input — consistency comes ENTIRELY from `start_image`** (a nano-banana frame). Flexible integer durations incl. 3s | ~$0.17/s no-audio (49s of pilot B-roll ≈ $8.35) |
| Voiceover | `minimax/speech-02-hd` (slug confirmed) | `<#seconds#>` pause markers work; `subtitle_enable` returned nothing — get timing from Whisper instead | cents |
| Voice clone (narrator == on-camera voice) | `minimax/voice-cloning` | Sample as **data URI** (Replicate file URLs fail "invalid file ext"); needs 10s–5min of audio; set `model: speech-02-hd` | ~$3 per clone |
| Caption timing | `vaibhavs10/incredibly-fast-whisper` with `timestamp: word` | Community model → use generic `/v1/predictions` with a version id, not the models endpoint | ~1¢ |

Pull each model's live OpenAPI schema from Replicate before first use instead of
guessing input fields — this caught real issues again in the pilot (Kling's missing
reference input, Veo's duration enum, the voice-clone file-ext check).

## The 11-step workflow

Steps marked **[GATE]** stop and wait for Dan.

Before generating any clip, search the clip library (`_shared/cliplib/clip_library.py find`) and reuse a fitting
clip; after the ad is approved, register every new clip with `clip_library.py add` (`_shared/cliplib/README.md`).

1. **Brainstorm.** Source concepts from memory `ai-ad-creation-research` (10 pitched
   concepts + MadMuscles theme data). Proven themes: military/respect, tai chi
   master, calisthenics elder, podcast story. Our unique angle: the product's own
   before/after output IS the ad's proof — no competitor can copy that.
2. **Script.** Deliverable is `script.md` containing: (a) the hook (first 5s — this
   is what variants will swap); (b) ~12 numbered narration lines; (c) a shot list of
   8–12 shots, each with: duration, dialogue-or-B-roll, which model, and the full
   generation prompt including the character bible verbatim; (d) end card copy
   ("absbyai.com — see your future self free").
3. **[GATE] Dan edits the script.** Lock narration TIMING here too — narration length
   dictates every shot duration.
4. **Character sheet.** Write the character bible: one paragraph, exact face/age/
   build/outfit/setting. THE OUTFIT NEVER CHANGES between shots — costume drift is
   where AI characters fall apart. Generate 3–4 stills (front, profile, close-up)
   with the image models. For "The Upload"-style ads where the character's fit
   version appears: generate the after-body through the LIVE product pipeline
   (per memory `proof-banner-image-gen-process` — Dan's results beat ad-hoc
   prompting).
5. **[GATE] Dan approves the character sheet.**
6. **Voiceover.** One continuous MP3 of all narration lines. Note the duration — it
   is the ad's skeleton.
7. **[GATE] Dan approves the voiceover** (send the MP3 with SendUserFile).
8. **Clips.** **Draft in the Gemini app first (free), then generate approved shots
   through the API** — see "Free drafting on Dan's Gemini subscription" below.
   Generate per the shot list: Veo for dialogue shots (pass the character
   stills as reference images + the bible in the prompt), Kling/Seedance for B-roll.
   QC each clip by extracting 3–4 frames (ffmpeg) and inspecting them: anatomy,
   outfit match, setting match, no text artifacts. Auto-retry duds (pilot measured 10/10
   first-try passes when every clip animates from a face-locked start frame).
   **[GATE, round method 2026-09-28] Before any motion, Dan approves each clip's START and END frames with the action,
   duration and cost; after generation he approves each finished clip in context.** Never generate motion from unapproved frames.
9. **Assembly (ffmpeg, NOT CapCut).** Build `assembly/build.sh` per ad: concat clips
   in shot order, trim cuts to narration beats, lay the VO, duck a royalty-free
   music bed under it, burn bold captions (ASS subtitles, MadMuscles style: large,
   centered-low, word-emphasis), append end card. The script IS the timeline —
   any tweak is a one-line change + re-render, which is what makes variants cheap.
   Caption spec + word-timestamp method: see Lessons (canonical). If a cut feels flat,
   the clips + VO folder can go to a human editor (Romeysa) for polish instead.
10. **[GATE] Dan approves the first 30 seconds, then the assembled ad** (send the MP4; every graphic was approved as a screenshot first). He judges motion, lip
    sync, and pacing — frame QC can't catch those.
11. **Variants.** Swap ONLY the hook (new 5s opening clip and/or first narration
    line), re-render via the assembly script. Name `<slug>_v1..vN` like MadMuscles.
    **[GATE] Dan approves variants.** Deliver finals from `final/`.

## Free drafting on Dan's Gemini subscription (measured 2026-08-10)

Video is the single biggest line item in ad production — the pilot spent $16 on five
Veo takes and ~$33 on Kling in one month, and **most of those takes were iteration,
not the finished shot.** Dan pays for **Google AI Pro** ($19.99/mo), which includes
Veo generation in the Gemini app at zero marginal cost. Use it for the deciding pass.

**Superseded for Veo motion (2026-10-17):** frames-to-video now runs in Google Flow, 1080p, no visible watermark, through `_shared/veo/README.md` (the default for every clip). The Gemini-app notes below are history.

**How:** drive `gemini.google.com/app` with the claude-in-chrome tools (Dan is already
signed in; no OAuth grant is needed, unlike `labs.google` Flow which prompts for one).
`+` → **Create video** → type the shot prompt → Enter. Poll with screenshots; the tab
title flips to "…Ready" when done. Download with the download button, which needs Dan's
one-time OK because it writes to his Downloads folder.

**What you get, measured on a real generation:**

| | Gemini app (subscription) | API (Replicate/Google) |
|---|---|---|
| Cost | **$0** | ~$3.20 per Veo take |
| Wall time | ~7 min | ~2 min |
| Output | 1280×720 landscape, 24fps, h264 + real AAC audio | full-res, native vertical |
| Watermark | **yes** — persistent Gemini sparkle | none |

**The watermark is real but does not block drafting.** It is a translucent
four-point sparkle roughly 45×45 px in a 1280×720 frame, inset about 10% from the
right edge and 80% down, present on **every** frame. It landed on the subject's
shoulder in the test, not in a safe corner. Two consequences:
- A **9:16 centre crop excludes it entirely** (the crop spans x 437–842; the mark
  sits at x≈1105–1155), so a vertical draft comes out clean with no retouching.
- **It is still not usable for finals — but resolution is the real reason, not the
  watermark.** A 9:16 crop of 720p is only 405 px wide, a 2.7× upscale to reach
  1080×1920. Visibly soft, and the whole pitch of these ads is that they look real.

**So: draft in the app, finish through the API.** Use it to answer "does this shot
idea work, is the motion right, does the composition read" — then spend the $3.20
only on shots that survived. On the pilot's numbers that is roughly 30 of 40 takes.

**The binding constraint is a daily cap, not the monthly credit pool.** Pro is ~1,000
Flow credits/month but is reported to allow only ~3 quality videos/day. **Not yet
measured** — find out on the first real batch and record the number here. If it
bites, that caps drafting throughput regardless of budget.

## THE DELIVERY GATE — `_shared/deliver/gate.py` **(REQUIRED on the delivered file, 2026-09-11)**

```bash
python3 .claude/skills/_shared/deliver/gate.py <delivered file> --format ad9x16 --plan plan.json
```

**One gate, all six video skills, run on the file that is actually going out.** It carries the
union of the rows that used to live in seventeen per-video QC forks, with every bound in
`_shared/deliver/formats.py` beside the file and the date it was measured on. It writes
`<file>.deliver_gate.json`; `gate.require_stamp(<file>)` refuses anything without a PASS stamp at
the current `GATE_VERSION`.

- **A missing input is `NOT MEASURED`, which FAILS** — never a silent skip. `--plan-keys` lists what
  `plan.json` may carry; a row whose key is absent says so and fails.
- **A row this format has not answered for FAILS as `UNCONFIGURED`.** If a check genuinely does not
  apply here, add it to that format's `not_applicable` in `formats.py` with a written reason.
- **Never raise a bound to make a build pass.** `python3 .claude/skills/_shared/qc_corpus/run.py`
  must stay green, and it is what proves a bound change did not resurrect a rejected cut.

⚠ The older per-video QC script in `reference/` still runs and still has rows this gate has not
absorbed yet (framing is Phase 2, the watch pass is Phase 3 of
`Handoffs/handoff-20260911-video-quality-engine.md`). **Run both until those land.**

## MadMuscles reference patterns (why these choices)

Their $488M/yr machine (VidTao, July 2026): all ads 9:16, 60–110s, AI character +
AI VO, themes rotated by performance (tai chi → military), 5–10 hook variants per
script, losers killed at ~$5k spend, winners scaled to $200k+/30d. Reference winners
to study: youtu.be/lfa71t4RAyw ($224.8k/30d military street-interview),
youtu.be/HZLYJPGi8gI, youtu.be/3-dC0_qRXd0 (male tai chi). Full data in memory
`ai-ad-creation-research`.

## Lessons learned (append after every ad)

### From "The Upload" pilot (2026-07-29/30 — two finished ads, ~$40 all-in incl. every retake; a clean rerun of both would be ~$20-25)

**The five rules that were paid for in retakes — do not relearn these:**

1. **NEVER use lip-sync repaint models (`kwaivgi/kling-lip-sync`, latentsync, etc.) for talking scenes.** Dan rejected the result on sight ("obviously AI... not really getting it"). Mouth-repainting decouples lips from jaw/cheeks/head and the eye catches it instantly. Talking scenes = **Veo 3.1 native dialogue only** — it generates voice + face together with real speech physics. That's what "looks like a guy talking."
2. **Narrator voice == character voice via voice cloning, not the other way around.** Flow: generate the Veo talking takes first → extract their audio → clone it (`minimax/voice-cloning`, data-URI sample, ~$3) → synthesize ALL narration with the clone (`voice_id` saved in `vo/clone-voice-id.txt`). First-person ads (character narrates own story) are Dan's preferred format over third-person narrator.
3. **Captions are ALWAYS generated from Whisper word-level timestamps of the FINAL mixed audio** (`assembly/captions-from-words.js`) — never from estimated line windows. Estimates drift the moment the voice changes; Dan caught it immediately. The transcript's sentence map is also the cut sheet: realign scene boundaries so lines land on matching visuals ("lock screen" line over the phone shot, etc.).
4. **The after-photo is the product being sold — be pickiest there, and the target is the KINO BODY**: lean, sharp abs, deliberately NOT bulky ("a 40-year-old on the Kinobody plan"). Winning recipe through the LIVE pipeline: dream-physique description "lean and athletic, sharp defined abs, slim waist, not bulky — not a bodybuilder" + the app's real "Fix my result" pass ("not enough change" chip + "sharpen abs, add ZERO muscle size"). The plain male Ripped tier reads too muscular for ad use.
5. **Veo's output geometry is a lottery — cropdetect every take.** `aspect_ratio: 9:16` is IGNORED in reference-images mode (true 16:9 out). Image-to-video mode returns 9:16 content PILLARBOXED inside 1920x1080 with varying bars (602 or 608 wide, once ~square 1036) — crop with the measured values, never assumed ones.
6. **Export the finished ad at 1.2x speed, not the raw assembled pace.** Both v1 and v2 of the pilot were produced at normal (1.0x) pacing; Dan asked for both to be sped up afterward and confirmed he prefers the 1.2x cut — that faster pacing is now the target, not a post-hoc tweak. Build the ad normally start to finish, THEN apply a final speed pass: `setpts=PTS/1.2` on video + `atempo=1.2` on audio in the same ffmpeg call (pitch-corrected, no chipmunk voice, stays lip-synced). Use the bundled `ffmpeg-static` binary at `ad-factory/the-upload/node_modules/ffmpeg-static/ffmpeg` (no Homebrew needed). This is the very last step, after captions are burned in — captions are timed off the final mixed audio (rule 3) and setpts/atempo scale them proportionally, so speeding up post-caption-burn keeps everything in sync; do not try to build at 1.2x from the start.

**Costs & reliability actually measured:**
- Kling B-roll first-try success: **10/10** (the skill predicted 1-in-3 retries). The consistency workflow is what does it: every clip animates from a nano-banana start frame built from the character stills; Kling prompts describe MOTION only. Kling ≈ 133s/clip wall time; Veo ≈ 80-130s.
- Character sheet: still 1 from text, stills 2-4 with still 1 as `image_input` — zero drift, zero retries. Same trick for every start frame (face-locked close-up as first ref).
- MiniMax voices: the three "storyteller" voices didn't match a solid 40s everyman; deeper set fit. **ManWithDeepVoice** chosen for the pilot's character. PatientMan reads ~30% slower (80s vs 58s for the same script) — voice choice changes ad length; re-transcribe + re-time after ANY voice change.
- Full pilot spend ≈ $40: nano images ×~22 ≈ $2.90, Kling 49s+16s regen ≈ $11, Veo ×5 takes $16, MiniMax TTS ~$0.40, clone $3, product generations ~$0.35, lip-sync experiments $0.25 (dead end), Whisper ~2¢.

**Caption spec (defined from MadMuscles' $224.8k ad, now canonical):** Arial Bold 86px at 1080x1920, white, black outline 7, shadow 3, bottom-center with MarginV 690 (~62% height), 2-4 word chunks broken at punctuation and >0.6s audio gaps, uppercase for punch words (ABS, YOU, FREE, WEIGHTS/WALKS/PROTEIN). Apply the shared bottom-center disclosure to generated actors. Retain “Results are not guaranteed.” as a separate results disclaimer where required. ASS gotcha: the Events Format line MUST include the `Effect` field or every caption gains a leading comma. Fonts: copy Arial Bold/Black from /System/Library/Fonts/Supplemental into assembly/fonts and pass `fontsdir` (no Homebrew on this Mac — ffmpeg comes from `npm i ffmpeg-static`, has libass).
- No captions over the end card (the card text collides) and keep captions clear of the bottom-center scene disclosure.

**Audio gate on the final mux (2026-09-02):** run `python3 .claude/skills/_shared/audio/audio_gate.py FINAL.mp4 --synthetic` on the delivered file (and on the 1.2x export) — an AI voice has no camera room to match, so `--synthetic` keeps the loudness (−14 ±1 LUFS), true peak (≤ −1.0 dBTP), centred-image, no-silent-second and audio-length rows. It writes the stamp beside the file; a FAIL is not deliverable.

**Assembly architecture that made 6+ re-renders cheap:** per-segment intermediate MP4s (uniform 1080x1920@30 h264+aac) → concat → burn ASS → single audio bed. Mute ALL segment audio except Veo talking scenes; lay the VO MP3s at exact offsets. Every revision (new voice, new scene timing, caption fix) = edit `build*.js` + 2-min re-render, zero regeneration. Timelines in `timeline*.json`; silencedetect (`-35dB:d=0.3`) maps VO pauses; Whisper maps words/sentences.

**Product-capture recipe (S5 app-demo segment):** run the REAL flow in the iOS Simulator — `xcrun simctl addmedia` the character's photo, drive the actual photo picker, real generation, `simctl io screenshot` at retina (1206x2622), Ken-Burns the stills with zoompan. 100% genuine UI. **MANDATORY cleanup: the generation saves into the logged-in demo account (danroseconsulting+applereview@gmail.com — the Apple-review account!) and STEALS ITS HOME-SCREEN HERO. Delete the stray transformation from My Transformations and verify the curated beach-man hero is restored** (bit us twice; the app was Waiting for Review both times).

**Misc that will bite again if forgotten:** Replicate community models need `POST /v1/predictions` + `version` (models endpoint 404s). The Replicate files API loses filename extensions — pass media as data URIs. Balance has no API — check replicate.com/account/billing via Dan's Chrome (was $22.97 pre-pilot, card on file). The AI-reveal effect (scan flash + AI-GENERATED drawtext) is pure ffmpeg on the hook — free, reusable. MadMuscles reference pacing: long 5-10s conversational shots, 2 settings intercut, direct-to-camera close. Wispr voice-dictation: "abs" transcribes as "ads", "Kino body" as "keno body".

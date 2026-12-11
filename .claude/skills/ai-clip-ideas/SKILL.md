---
name: ai-clip-ideas
description: "Illustrate a specific video line with AI concept clips. Use for “AI clip ideas,” “how can we show this?” or “generate that pick.” Present START and END frames for each idea before producing the chosen clip. Excludes existing footage searches, exercise demos and whole ads."
---
For Abs By AI, first read `Docs/rules/video-editing.md`, `Docs/rules/ai-generation.md` from the project root.

## When to use

Brainstorm AI-generated concept-clip ideas to illustrate a specific line or moment in one of Dan's videos, generate START and END keyframes for EVERY idea up front, then — after Dan picks — generate the keyframe-locked video clip. Use whenever Dan asks for "AI clip ideas", "an AI-generated clip for this line", a visual gag to open a video, or to illustrate a concept in an ad or content video — even if he doesn't say "/ai-clip-ideas". For exercise demos use /exercisegeneration; for full AI-generated ads use /make-ad; for finding EXISTING footage use /findassets.


> **Image generation: Codex only (Dan, 2026-10-01).** Every still image this skill generates (backgrounds, plates, AI frames, thumbnails, covers, posts, retouch passes) is made with `.claude/skills/_shared/codex-image.sh` on the ChatGPT subscription. Where the steps below name Nano Banana Pro, Gemini, Seedream, FLUX, `gemini-image.js`, `rep-t2i.js` or `replicate-edit.js` for a still image, use the helper instead. Read `.claude/skills/_shared/IMAGE-GENERATION.md` first. Video generation is unchanged.
# /ai-clip-ideas — concept clips for a line in a video


## Video editing task names (Dan, 2026-10-16)

At the start of a video editing/review task, name the chat `<Recognizable Video Title> <Type> R<round>` under the [shared naming rule](../_shared/VIDEO-RULES.md#video-editing-task-names-dan-2026-10-16). Use LFC for long-form, SFC for dedicated shorts, and SFL for shorts extracted from long-form; retain existing paid-ad type labels. Put the recognizable video title first, omit internal job codes and generic action prefixes, and use the same name in handoff prompts. Asset/brief work supporting an existing editing task keeps that task's name and round.

Proven end-to-end on 2026-08-31 (Ad 2 "nutritionists obsolete" museum-exhibit opener — Dan: "This
process worked well, and I like the result"). Follow the flow exactly; every step below earned its
place in that session.

## The flow

0. **Check the clip library first** (`python3 .claude/skills/_shared/cliplib/clip_library.py find "<the joke>"`).
   If an existing clip already lands the line, offer it as idea #1 with its ID and preview; it costs nothing.
1. **Ideas** — deliver ~5 ideas. Each idea is **one visual joke, not a scene with a story**:
   it must land in a single ~8-second clip, readable in one frame if possible.
2. **Frames for ALL ideas, immediately, without being asked** — Dan's standing instruction:
   on the FIRST response, generate a start frame and an end frame for **every** idea. Do not
   deliver a text-only idea list and wait; do not ask whether to generate frames. Ideas and
   frame pairs arrive together.
3. Dan picks an idea (and any frame tweaks — a tweak is one cheap re-roll).
4. **Video** — generate the clip keyframe-locked from the approved pair, QC it, save it
   durably next to the target video, send it in chat.
5. On his approval, splicing it into the video is an /ad-edit or /longform-edit revision job,
   not part of this skill.
6. Once the clip is approved, register it: `clip_library.py add CLIP --kind ai ...` (see `_shared/cliplib/README.md`).

## Step 1 — ideas

- Ground in the exact spoken line: quote it, time it (Dan speaks ~198–222 wpm), and note that
  the clip will be trimmed to the line at edit time — an 8s generation covers a 5–6s line with
  editing room.
- Idea shapes that worked: the **museum exhibit** (obsolete thing in a display case with a
  dated brass plaque), the **sad packing-up**, the **yard-sale table of obsolete tech**, the
  **hologram replacing the person mid-consultation**, the **speed mismatch** (human toiling,
  phone finishing instantly). Ranked recommendation, with one line of reasoning each.
- Compliance is designed in at the idea stage: **no side-by-side before/after**, no email-capture
  screens, nothing from the banned-screens list, no celebrity likeness (Veo's safety filter also
  rejects real-person faces). Humor register: deadpan, one-gag, same family as the fat-trainer /
  robot-trainer / supplements-in-the-bin gags.
- On-scene text (plaques, price tags, signs) is an asset, not a risk — Nano Banana Pro renders
  short quoted strings exactly. Put the punchline in the set dressing where it survives with the
  sound off. Keep each string short and QUOTE it exactly in the prompt.

## Step 2 — frames (all ideas, one pass)

**Aspect matches the target video** (16:9 for the ads; 9:16 if the clip is for a vertical).
Draft tier 2K. Cost: ~$0.14/image ⇒ ~$1.50 for five pairs.

1. **Start frames: text-to-image**, one per idea, in parallel.
   - Primary route: `_shared/gemini-image.js generate --tier draft --aspect 16:9` (the
     `--aspect` flag was added 2026-08-31).
   - ⚠ **Google-direct 503s under load ("high demand") and retries don't help. The Replicate
     route to the SAME model works when it does** — `reference/rep-t2i.js` (text-to-image) and
     `photo-edit/scripts/replicate-edit.js` (edits). Try Replicate before concluding anything
     was refused. This has now saved two sessions in two days.
   - Prompt form: "Photorealistic cinematic still, 16:9 widescreen." + full scene, camera
     position, lighting, every on-screen text string quoted exactly, "No watermark".
2. **End frames: an EDIT of that idea's own start frame — never a fresh generation.** This is
   what makes the pair Veo-interpolable: scene, camera and characters are identical by
   construction. Prompt skeleton (lock INTENT, not pixels — same lesson as the photo skills):
   - Open: *"This image is the FIRST frame of a locked-off video shot. Produce the LAST frame
     of the same shot. The camera does not move: [enumerate everything that must stay] must
     remain PIXEL-FOR-PIXEL identical. Changing any of those is a complete failure."*
   - Then: *"The ONLY change[s]: ..."* — describe the changed elements limb-by-limb /
     object-by-object, including where each moved person now is relative to the frame edge.
   - Close: *"Nothing else changes."*
   - Model: `google/nano-banana-pro`, `--resolution 2K`, aspect `match_input_image`.
3. **Inspect every frame before sending.** Check the quoted text rendered, the end frame didn't
   invent objects (one end frame added phantom "MEAL PLANS" binders on a cabinet — flag such
   deviations to Dan and offer a re-roll BEFORE video, they will survive into the clip).
4. Build START|END pair sheets with `reference/pairsheet.py` and send ALL pairs in one
   SendUserFile with the idea list.

## Step 4 — video

- `reference/gen-veo-keyframes.js --start s.jpg --end e.jpg --prompt-file motion.txt --out clip.mp4`
  — Replicate `google/veo-3.1-fast`, 8s, 1080p, `generate_audio:false` (the ad carries its own
  mix; audio also costs extra). ~$1.20/clip. Step up to `google/veo-3.1` only if fast
  disappoints on a chosen idea.
- ⚠ **The Gemini-direct API has NO last_frame support** — keyframe pairs go through Replicate,
  full stop. (Gemini-direct is only for start-frame-only generation, e.g. the reverse-generation
  trick in /exercisegeneration.)
- Motion prompt: restate the locked-off camera ("camera does not move at all"), declare what is
  static ("it is a wax statue and must never move, blink or breathe"), quote on-scene text that
  must stay legible, then describe the ONE motion from start pose to end pose. Deadpan tone words
  help ("Quiet, deadpan, cinematic").
- **QC on the delivered file, not the plan:**
  - probe duration/resolution/fps;
  - frame tile across the runtime (`select='not(mod(n\,24))'` at 24fps = 1/s) — check the
    motion path and that text stayed legible;
  - **static-subject stability strip**: crop the region that must not move, tile it 1/s, and
    look — pose drift, blinks, or re-rendering of a "statue" fails the clip;
  - last frame vs the approved end keyframe.
- **Save durably before sending** — the scratchpad dies with the session. Copy clip + both
  keyframes + all three prompts + the gen script into the target video's folder under `aigen/`
  (ads live on the Extreme drive: `EDITED ADS 8-20-26/<ad>/aigen/`). md5-verify the copy.
  If the destination is inside the repo, confirm gitignore (public repo).
- Send the mp4 in chat with: what was checked, the cost tally, and the reminder that the
  **AI-GENERATED label is burned in at edit time** per the standing rule — the raw clip is
  correctly clean.

## Cost + spend rules

Frames ~$0.14 ea (2K), video ~$1.20 (veo-3.1-fast 8s no-audio) / ~$3.20 (veo-3.1). A full run
(5 pairs + 1 clip) is ~$2.70. State the estimate before the batch; all well inside the $25
session cap.

## Lessons

1. **(2026-08-31)** Generating frames for all ideas up front is the standing default — Dan made
   it explicit: never make him ask for the frames after the idea list.
2. **(2026-08-31)** End-frame-as-edit + "The ONLY change" scene lock held on 5/5 pairs with zero
   re-rolls; the one blemish (phantom binders) was an invented OBJECT, not a broken scene —
   inspect for additions, not just changes.
3. **(2026-08-31)** Veo kept a "wax statue" human perfectly frozen for 8s when the prompt said
   it "must never move, blink or breathe" — declaring what is static matters as much as
   describing the motion.
4. **(2026-08-31)** Brass-plaque text ("HUMAN NUTRITIONIST 1985–2025") survived t2i, the edit,
   AND the video legibly — put the joke in set-dressing text with the string quoted in every
   prompt of the chain.
5. **(2026-10-29, RO-38)** Ideas whose whole point is a subtle look (a barista's eyes dropping to a man's arm) failed the
   fresh frame reviewer three times on GPT-6.1 Sol image edits: eyes rendered shut, then level at his face. A small
   background walker also moved one or two steps (a 3-4 s clip needs about 650-850 px at 1672 wide), and a beach START
   carried a carved, maze-like sand texture. A full-scene drop (a duvet over a trophy) re-composed the room on all three
   END tries. Prefer ideas carried by a big, unmistakable action or prop (a coat hanger in a t-shirt, cobwebs on a
   barbell); budget at most three tries per pair, then drop it and leave the presenter on screen.
6. **(2026-11-07, Flow-credits batch 1, 20 gym/sleep gags, 9:16, blind Codex+Google)** 40 pairs, 15 passed first review; after one
   redraw each, 17 of 20 ideas had at least one passing pair. Codex END edits re-texture fabric (robes, sofas, shirts turn "swirly"),
   redraw machines and sometimes the face; say "same fabric, same face, machine does not move" in every END prompt. Google tends to
   skip the change (END = START) or grin with teeth; state the change and "lips closed" plainly. Ideas whose change is a head turn or
   eyes closing pass most; turning a body toward something, pressing a machine, and mirror reflections failed on both models.
   Never edit a spec after `gate.py` ran: `--verify` refuses until re-gated (then re-record the review). A Google Flow project left on
   16:9 rotates 9:16 prompts sideways with a fake "REC" overlay: check the aspect chip before every submit. `blind.py build` needs
   two sources (or Codex plus evidence); a Google-only survivor is shown as a plain X1, not a comparison.
7. **(2026-11-13, Flow-credits batch 2 video + batch 3 frames, 21 ideas, 49 frame reviews, 9 motion reviews)** 14 of 21 ideas passed after
   one redraw. What failed at the reviewer but looked fine on a contact sheet: Codex END edits changing hair (waves to curls), face, build
   (a skinny man turned muscular) and background people's hair colour; machines drawn backwards (a stair climber faced down its steps,
   treadmill consoles behind the walkers: say "the console is at the end nearest the camera with its back to the camera"); a cinema with the
   screen behind the audience; a reaching arm 18 to 34% longer (write "he reaches it by bending his knees and leaning, not by a longer arm").
   Ideas that needed two things to change at once (a rushed curl plus a flag drop) or a readable "stuck" object failed twice; head turns,
   eyes closing and one arm moving passed. Zoom on heads and shirts at 2x before sending a pair to a reviewer. Motion: every Omni 1.1 Flash
   6 s take re-rendered at frame 128 (about 5.3 s), so plan Omni windows inside the first 5 s; two of three takes flipped a thermostat's
   "63" to "62" (check on-screen numbers on every frame); a roll in bed made the duvet reshape by itself, so sleep clips get a start-frame-only
   take with "never rolls over". zsh does not split `$VAR` lists in `for` loops: write the ids out.
8. **(2026-11-14, exercise-form clips: a cheated curl and a strict curl, 27 takes)** What cost rounds, so plan for it: (a) a man standing free and lifting dips his head 15-23 px on every rep in Veo Fast and Omni whatever the prompt says; only a physical anchor in the START and END frames (back and head against a wall, a pad, a bench) stops it, so stage any "strict" or "does not move" exercise that way from the first frame pair. (b) Measure rocking with `~/Projects/_edit_work/FLOWCLIPS/vid-b3d/sway2.py TAKE:A-B` before paying for a reviewer. (c) A lean BACK reads only from the side; from the front it looks like a normal rep. (d) A motion that must come back down (reps) needs the START frame only; an END frame at the top forces a slow hold. (e) Nano Banana Pro does not keep a plate-loaded dumbbell identical between two frames when the pose changes a lot (three routes failed); Codex did. Veo Fast turned plate dumbbells into hex dumbbells in fast reps; Omni kept them. (f) Give each image source its own man for every clip of a set, and count plates in both frames. (g) Dan judges exercise clips as a trainer: weights must look right for the point ("ridiculously light" was rejected), cheat reps are quick and jerky both ways, strict reps have no rocking. Detail: `Docs/FLOW_CREDITS_CLIPS_RECEIPT_20261128.md`.

# Handoff: Replace stick-figure exercise animations with photorealistic AI demo videos

**Written:** 2026-08-19 · **Author:** Claude Code (research + proof-of-concept session)
**Status:** PLAN APPROVED-PENDING — proof-of-concept generated and sent to Dan; full production not started.

## REVISED SAME DAY — Dan's direction after seeing the proofs (2026-08-19). This section OVERRIDES the plan below where they conflict.

1. **Motion transfer is REJECTED.** Dan saw the Wan jump-rope output and called it terrible, and the deeper
   objection is structural: modifying existing footage misses the point, and if he has to film reference
   clips he'd just ship the real footage — **the entire value is footage that never had to be filmed.**
   Do not re-propose motion transfer, reference filming, or Wan/Kling-Motion-Control for this project.
2. **The character does NOT need to be Dan.** A generic photorealistic trainer is what he wants. Drop the
   likeness/character-sheet layer entirely (the tank-top wardrobe idea can survive on a generic trainer).
3. **PURE GENERATION is the approach, and the feasibility test PASSED on the hardest case.** One Veo 3.1
   take ($3.20, 8s, 1080p, native audio, first try — `exvid-pilot/legpress-veo.mp4`): generic trainer
   seated in a 45° leg press, correct machine geometry, plates on the sled, controlled rep, spoken
   lip-synced form cues. Machine geometry held across all sampled frames. One nit: he gestures while
   coaching instead of holding the side handles — prompt-fixable ("hands grip the side handles throughout").
4. **Cost math under pure generation:** ~97 × $3.20 (Veo 8s w/ dialogue) ≈ $310 one-take; with ~40%
   retries ≈ $430. Cheaper mix worth a small bake-off before committing: Veo w/ dialogue only where a
   spoken cue earns it, Kling v3 i2v silent loops (~$1/5s) + on-screen text cues for the rest — that mix
   lands nearer $150–200 all-in. Kling 2.6's native audio is an untested cheaper dialogue option.
5. **THE VALIDATED PRODUCTION RECIPE (2026-08-19 evening, after two more tests) — "keyframe-locked
   generation":** Dan approved v1's realism + voice but caught the machine physics (he pushed INTO the
   machine). A plain start-image i2v retry (v2, $3.20) still broke physics mid-rep — the trainer's feet
   DETACHED from the platform while the sled stayed put; Veo animates the human but does not couple him
   to the machine. **The fix that worked (v3): generate BOTH endpoint stills and let Veo only
   interpolate.** (a) gemini-3-pro-image text-to-image of the start position — TWO candidates, pick the
   mechanically correct one by eye ($0.134 ea; one of two was correct first round); (b) EDIT that
   approved still with gemini-3-pro-image ("same scene, sled slid down the rails, knees at 90°, feet
   still flat") to get the bottom-of-rep frame ($0.134) — the edit held the machine perfectly;
   (c) Veo 3.1 with `image` + `last_frame` (both 1280x720) and a motion prompt — the sled rode the
   rails, feet stayed planted, machine frame static, verified frame-by-frame ($2.40 for 6s). Full rep =
   A→B clip + B→A clip concatenated (endpoints match, so it also loops seamlessly).
6. **Voice architecture change:** Veo invents a DIFFERENT voice per clip, so per-clip native dialogue
   cannot give the library one consistent trainer voice. Production shape: silent keyframe-locked demo
   loops + ONE narrator voice overlaid in post (MiniMax — Dan's clone `R8_OIYNERQ3` or a stock voice,
   Dan's call), reading the library's existing execution/mistake cues. Pennies per clip, consistent
   across all 97, and the captions/VO can be revised without regenerating any video.
7. Revised per-exercise cost under the validated recipe: ~2 stills ($0.27) + 2×6s interpolations
   (~$4.80) + VO (~$0.01) ≈ **$5.10/exercise one-take, ~$7 with retries → ~$500–700 for all 97.**
   Simple bodyweight moves may not need the keyframe lock (Kling i2v ~$1 still fine) — bake off on
   batch 1. Session 2026-08-19 total spend: ~$10.80.

## Goal

Replace the 97 SVG stick figures in the AI Trainer with short, photorealistic, looping AI videos of
**Dan himself, in an "ABS BY AI" tank top, in one consistent gym setting**, demonstrating each exercise
with correct form, paired with the concise coaching copy the exercise library already carries.

## What the proof-of-concept proved (2026-08-19, ~$1.60 total, assets in the session scratchpad `exvid-pilot/`)

1. **The likeness works.** `gemini-3-pro-image` (Google-direct runner `.claude/skills/_shared/gemini-image.js`)
   with two of Dan's pool-shoot photos composited side-by-side as ONE reference image (the runner takes a
   single `--image`) produced, first try, a full-body AI-Dan in a black tank top with clean legible
   "ABS BY AI" chest print, standing in a bright modern gym. $0.134, 24s. Prompt is in the scratchpad
   (`still-prompt.txt`) — reuse its structure.
2. **Pure-generative video works but approximates form.** `kwaivgi/kling-v3-video` (standard, 5s, ~$1)
   animated the still into bodyweight squats — identity held, tank-top text stable, but squat depth was
   noticeably shallow. Fine for warm-ups; not trustworthy for form-critical moves.
3. **Motion transfer nails form by construction.** `wan-video/wan-2.2-animate-replace` took a 6s slice of
   Dan's REAL jump-rope footage (`Media/B roll/jump rope 30 sec<NBSP>- 9X16 - EXPORT 2.mov` — note the
   filename contains a NON-BREAKING SPACE, \xa0, after "sec") and swapped in the tank-top character.
   Output copies the real motion frame-for-frame. ~$0.40. **This is the recommended engine for every
   form-critical exercise.**

### Traps hit, so they are not re-derived
- Replicate's `google/nano-banana-pro` was hard rate-limited (`E003 ModelRateLimitError`) for 5 straight
  retries over ~5 minutes. **The Google-direct runner is the reliable door to the same model.**
- Wan `resolution` enum is `"720"`/`"480"`, NOT `"720p"`.
- Wan's backend runs ffmpeg audio extraction on the driving video and **fails if the video has no audio
  stream** — keep or add an audio track when trimming.
- The B-roll .mov exports carry an mjpeg cover-art stream; `-map 0:v` grabs it and breaks encoding.
  Map explicit stream indices (`-map 0:1 -map 0:0`).
- Most of `Media/B roll/` ("deadlift", "3 min ab workout", "interview", "m-100s") is **screen recordings
  of old SixPackAbs YouTube videos in a browser** — NOT clean driving footage. Only the jump-rope 9x16
  exports are real modern footage of Dan. Do not plan on the rest as reference video.

## Recommended architecture (three layers)

### 1. Character + scene system (consistency)
One canonical AI-Dan character: reference = the two pool-shoot photos
(`photos/finalized social media photos/dan-pool-shoot-towel-smile-retouched-final.jpg` + `photo-103_FINAL_PRIMARY.jpg`).
Per exercise, generate a **start-pose still** with gemini-3-pro-image: "same man, same gym, same tank top,
now in the start position of X" — feed the approved master still (`exvid-pilot/char-tank-gym.jpg`, regenerate
if lost) as the reference so wardrobe/gym/lighting never drift. ~$0.134/still, 2K draft tier is enough.

### 2. Video engine, chosen per exercise class
- **Tier A — motion transfer (default for anything form-critical, and MANDATORY for the 12 machine/cable
  moves** — leg-press, lat-pulldown, cable-crunch etc., where pure generation mangles machine geometry):
  drive with a real reference video. Model options, both verified live on Replicate:
  - `kwaivgi/kling-v2.6-motion-control` (std ~$0.07/s, pro ~$0.11/s; ref video 3–30s; **re-renders the
    scene from the character image**, so every clip gets the SAME gym — best for library uniformity).
  - `wan-video/wan-2.2-animate-replace` (~$0.04–0.08/s; keeps the source video's scene, swaps the person —
    proven in the pilot; use when the real scene should stay, e.g. outdoor cardio).
- **Tier B — pure generative Kling v3 i2v** (~$1/5s clip) for trivial/low-risk moves only: marches,
  arm circles, jumping jacks, stretches (~15–20 of the 97).

**Where reference video comes from (Dan's call — see Open decisions):** the honest answer is Dan films it.
It does NOT need to look good — phone on a tripod, any gym, any clothes, ~10 seconds of 2–3 clean reps per
exercise. One or two gym sessions covers all 97. The AI replaces everything except the motion, and the
motion is then exactly how Dan actually coaches the movement. Fallback for moves he can't/won't film:
Tier B generation with heavy QC, or licensed stock as the driver.

### 3. Explanation layer
- The library already has professional `setup` / `execution` / `mistake` copy per exercise
  (`public/exercises.js`) — that IS the "sophisticated but short explanation"; render it beside the video.
- Optional later: 10–15s voiceover per exercise in **Dan's cloned voice** (MiniMax voice_id `R8_OIYNERQ3`,
  `ad-factory/the-upload/vo/clone-voice-id.txt`) reading a tightened cue script. Pennies per clip. Do NOT
  autoplay audio in cards; play-on-tap only.

## App integration (client work, separate commit)
- Assets: `public/exercise-videos/<id>.mp4` (720p or 480p, h264, muted, 5–8s, CRF ~26, ~0.5–1 MB each;
  ~60–100 MB total) + `<id>.jpg` poster. NOTE: repo is public and `.git` is already ~20 GB (flagged
  separately) — confirm hosting in-repo is acceptable or use a bucket/CDN.
- Render: `<video muted loop playsinline autoplay poster>` lazy-loaded via IntersectionObserver in the
  three call sites of `getExerciseAnim` (`public/index.html` ~8010 card, ~8059 warm-up row, ~8137 library
  modal). **Fall back to the existing stick figure when no video file exists** → incremental rollout,
  nothing breaks mid-migration. Small sizes (68/52px) may keep the poster image only, with video in the
  modal + day view.
- **Native retest trigger:** media elements + layout inside workout cards → verify on iOS (WebView
  autoplay requires muted+playsinline) and Android per the standing rule.
- Label per the house rule on AI imagery: small "AI-generated demonstration" note on the exercise modal.

## QC gate (non-negotiable)
A demo with subtly wrong form is worse than an abstract stick figure. Every clip passes:
1. automated: duration/dims/no-black-frames (reuse the shorts QC patterns);
2. **Dan's eyeball via a batch review gallery** (same blind-gallery tooling as the bake-offs, minus the
   blinding) with approve / regenerate per exercise. Dan is the form authority; nothing ships unapproved.

## Budget (staged; each batch its own session, inside the $25 cap)
- Stills: 97 × $0.134 ≈ $13
- Video: ~80 form-critical × 6s × $0.07 (Kling MC std) ≈ $34 + ~17 simple × $1 (Kling i2v) ≈ $17
- Retries ~40% → **realistic total $85–110**, spread over 3–5 sessions (or Dan green-lights a single
  budget). Batch order: 1) bodyweight `none` tier (38, biggest user base, easiest), 2) `min` kit (7),
  3) full-gym free weights, 4) machines last (hardest, needs reference filming).

## Open decisions for DAN (do not proceed past batch 1 without them)
1. **Film reference clips or go pure-AI?** Recommended: film. One gym session, ugly phone footage is fine.
   This single decision moves the library from "approximated form" to "Dan's actual form."
2. **Budget green-light** for the full library (~$85–110 total) vs. batch-by-batch inside session caps.
3. **AI-generated label** on demos: recommended yes (consistent with the house labeling rule), small note
   in the exercise modal.
4. Voiceover in Dan's cloned voice: later phase, yes/no.

---

# EXECUTION PLAN — FINAL, DAN-APPROVED 2026-08-19 evening. This section is the authoritative spec; earlier sections are context/history.

Dan's verdict on the proofs: **v3 keyframe-locked motion = "exactly what we need"; v1 Veo dialogue = the
talking part is proven.** Green light to produce all 97 exercises in this style. The sections below are
how to do it.

## The per-exercise recipe ("keyframe-locked generation"), proven end to end on the leg press

1. **START-pose still** — `gemini-3-pro-image` via the Google-direct runner
   (`node .claude/skills/_shared/gemini-image.js generate --prompt-file p.txt --image ref.jpg --out o.jpg
   --tier draft --env ~/.absbyai-secrets.env`; do NOT use Replicate's nano-banana-pro, it rate-limits).
   16:9, draft tier (2K, $0.134). Generate **2 candidates**, keep the mechanically correct one.
   **Character + gym consistency:** pass the APPROVED leg-press trainer still
   (session scratchpad `exvid-pilot/lp-start-1.jpg` — COPY IT INTO `Media/exercise-demos/_character/`
   FIRST, scratchpads are ephemeral) as `--image` reference with "the exact same man, same gym" so all 97
   share one trainer and one gym. Prompt must spell out the machine/movement mechanics explicitly (see
   `lp-still-prompt.txt` pattern: name every part, state which parts move and in which direction).
2. **END-pose still** — EDIT the approved start still with the same model: "same scene, same man, change
   ONLY his position to the bottom/end of the rep, [explicit mechanics: what moved where, what stayed
   planted]". The edit holds the scene pixel-consistent — this is what makes the physics lock work.
3. **DAN APPROVES THE STILL PAIR BEFORE ANY VIDEO IS GENERATED.** Stills are 13¢ and instantly judged;
   video is $2.40 a leg. Send pairs in chat (or a review gallery for batches). Regenerate rejects.
4. **Video** — Veo 3.1 on Replicate (`google/veo-3.1`) with `image` = start still + `last_frame` = end
   still (both resized 1280x720), duration 6, 1080p, 16:9, motion prompt stating the coupling explicitly
   ("feet stay planted, moving together with the platform as one unit; the frame/rails never move").
   Generate **A→B** (eccentric) and **B→A** (concentric), concat with ffmpeg = one full looping rep.
   ~$2.40 per leg. QC frame-by-frame (extract 5–6 frames, verify contact points + static frame) before
   showing Dan.
5. **Do NOT use Veo native dialogue for the library** — it invents a different voice per clip. Demos are
   silent (room tone). The narrator VO is a later phase: one MiniMax voice across all 97 (Dan's clone
   `R8_OIYNERQ3` or stock — Dan's call), overlaid in post reading the exercise's existing
   setup/execution/mistake cues. The proven Veo-dialogue capability (v1 clip) is reserved for one-off
   intro/marketing shots where a per-clip voice is fine.

## Costs & batching
~$5.10/exercise one-take (2 stills + 2 video legs), ~$7 with retries → **~$500–700 for all 97.**
Under the standing $25/session cap that is ~4 exercises/session; **Dan should state a session budget in
the starter prompt** (e.g. "authorized up to $75 this session") to run bigger batches — the standing rule
requires an explicit go-ahead with a stated budget for >$25/session.
**Batch order:** 1) `bw-squat` alone (the first-look gate below), 2) rest of bodyweight `none` (38),
3) `min` kit (7), 4) full-gym free weights, 5) machines/cables (12 — hardest stills, leg press already
solved). Simple bodyweight moves MAY not need the keyframe lock — try plain Kling v3 i2v (~$1) on 2–3 of
them in batch 2 as a cost bake-off; keep whichever passes Dan's eye.

### Grok Imagine — researched + live-tested 2026-08-19 at Dan's request; include it in the cheap-tier bake-off
Dan asked whether Grok ("Grokbot") could do this more economically. Findings, all verified:
- **Available on Replicate as `xai/grok-imagine-video` under our existing token — no xAI account needed**
  (no xAI API key exists in our stack; none is required). Inputs: `image` (first frame), `prompt`,
  `duration` 1–15s, `resolution`, `aspect_ratio`, plus a `video` editing mode (max 8.7s input).
- **NO `last_frame`/keyframe support** (schema + xAI docs both confirm) → **it cannot run the
  keyframe-locked recipe. The machine/form-critical tier stays on Veo.**
- **~8× cheaper than Veo:** $0.05/s → a 6s clip ≈ $0.30 vs Veo's $2.40. All-Grok library video would be
  ~$40–90; the quality trade is real, see below.
- **Live test on the approved leg-press start still ($0.30, `exvid-pilot/legpress-grok.mp4` +
  `run-grok-test.js`):** contact physics HELD (feet never left the platform — better than Veo plain-i2v,
  which failed exactly that) **but the rep is SHALLOW — knees never approach 90°**, the same under-range
  failure Dan flagged on the Kling squat. Output 1280×720 (720p) vs Veo 1080p.
- **The $30/mo SuperGrok subscription route is NOT the move:** ~20 videos/day in-app, manual clicking for
  97+ exercises × retries, moderated/failed gens count against the quota, and quality drops to 480p at
  the cap. The API via Replicate is automatable and already dirt cheap.
- **Verdict: hybrid.** Batch 2's cheap-tier bake-off is now Grok i2v ($0.30) vs Kling v3 i2v ($1) on the
  simple bodyweight moves; keyframe-locked Veo stays the tier for machines and anything where the cheap
  tier under-ranges. If Grok passes on most simple moves, total library cost drops toward ~$200–300.

## FIRST SESSION SCOPE (Dan's explicit instruction)
ONE exercise only — recommend `bw-squat` (Bodyweight Squat, the most-programmed move). Generate the
start + end stills, **send both to Dan and STOP for his review.** Only after his approval generate the
two video legs, concat, QC, and send the finished looping rep. (~$5.40 total, inside the session cap.)
**Assets already preserved (done 2026-08-19, verified gitignored):** the approved trainer/gym character
stills live at `Media/exercise-demos/_character/` (`lp-start-1.jpg` = THE canonical trainer+gym reference,
`lp-bottom-1.jpg`, `char-tank-gym.jpg` = the AI-Dan variant, unused), and the working scripts + prompts +
finished pilot clips at `Media/exercise-demos/_pilot/` (`run-legpress-v3.js` has the exact working Veo
`image`+`last_frame` invocation; the two `lp-*-prompt.txt` files are the still-prompt patterns). Seed the
batch runner from these.

## Later phases (separate sessions, unchanged from the original plan)
- App integration behind the stick-figure fallback (assets, lazy `<video muted loop playsinline>`,
  3 call sites of `getExerciseAnim` in `public/index.html` ~8010/8059/8137) + native iOS/Android retest
  (media in workout cards is a trigger row). Hosting decision pending the 20GB-repo audit.
- "AI-generated demonstration" label per house rule.
- MiniMax narrator VO pass over the approved library.

## Model/effort recommendation
- **Still-approval + video sessions: Claude Fable 5 (or Opus 5), medium effort.** The load-bearing skill
  is visual/mechanical judgment — catching a wrong sled direction or detached feet in a still or QC frame
  before money is spent. Both pilot failures were caught only by frame-level visual QC; a mini-tier model
  rubber-stamping stills would burn $5–7 per miss and, worse, ship wrong form.
- Sonnet 5 standard is acceptable for later bulk bodyweight batches once the per-category prompt patterns
  are established and Dan is approving stills himself anyway.
- Client integration commit: Fable/Opus (careful `index.html` surgery on the workout renderer).

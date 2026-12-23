# Handoff: Build the /longform-edit video pipeline (bake-off → tool adoption → skill → first full video)

**Date:** 2026-08-13
**Project:** Abs By AI (content production tooling — lives in this repo's `.claude/skills/`)
**Business goal this serves:** Marketing performance (and minimizing Dan's hands-on time) — raw shoot footage in, finished YouTube-ready video out, with Claude doing the edit.

## Objective

Build a project skill **`/longform-edit`** that takes a folder of Dan's raw longform footage and produces a finished MP4: junk/dead-air/bad-takes removed (rough cut), color-corrected, audio-corrected, cropped/treated, B-roll slotted from Dan's own library, AI-generated clips where appropriate, full-screen graphics in the locked brand style, motion graphics, and — critically — a **revision loop** where Dan's notes turn into small plan-file edits and a re-render, not a from-scratch job. Execute in four phases, in order, with Dan's eyeball as the gate between phases.

This was researched and decided in a 2026-08-13 session (deep research pass on ButterCut.io, Selects MCP, video-use, DaVinci Resolve MCP, Hyperframes V2, color-grade-ai, audio/reframing tools, and what successful AI-channel creators actually run). The plan below is the settled output of that research — do not re-derive the tool landscape.

## Current State

**Nothing from this plan is built yet.** But roughly half the required "crew" already exists in this repo, battle-tested by the `/shorts` pipeline (16+ delivered Shorts):

- **Transcription:** local Whisper, chunked into 5-minute pieces to avoid CUDA OOM (the V3/V6 fix). Free. No ElevenLabs/AssemblyAI needed.
- **Cut-point ground truth:** ffmpeg `silencedetect` — the skill's hard rule is that Whisper word timestamps LIE across pauses; measured silence decides every cut. See `.claude/skills/shorts/` (incl. `reference/full-bleed/` — the promoted V3 pipeline) for the working segment/plan/render/QC architecture.
- **Captions:** word-timed, chunked with punctuation-token merging, burned via ASS (Format line needs the `Effect` field).
- **Graphics style:** the locked **J2 tactical design system** (see memory `shorts-production-style` and the shorts skill) — this IS the brand look for cards/graphics; do not invent a new one.
- **QC:** programmatic assertion suite — specs, duration vs plan, black frames, caption bounds, splice discontinuity (max sample-to-sample jump at joins vs controls — NOT loudness comparison, which always false-alarms).
- **AI clip generation:** `.claude/skills/_shared/gemini-image.js` (draft/final tiers, batch API at 50% off), plus the `/make-ad` skill's Kling/Veo runners and lessons (face consistency via close-up refs, never lip-sync repaint, Veo pillarbox → cropdetect).
- **B-roll library:** `Media/B roll/` (gitignored — 8+ GB personal media, public repo). Known contents include `interview b roll.mov` (Dan solo @0:18, the good SixPackAbs clip), `youtube ad agency b roll.mov` (@0:04), workout/deadlift/jump-rope/m-100s clips, and V5/V7 (narration-free workout cuts of V4/V6, usable as b-roll). Contact-sheet indexing technique already used in `/imagesandclips`.
- **Cropping:** ffmpeg `cropdetect` + the shorts skill's per-shot zoom/crop treatments (e.g., YouTube-player crop `crop=1990:1180:200:330` on 3840×2160 browser captures).
- **Cost guardrails:** `.claude/skills/_shared/COSTS.md` — $10/session standing cap, state estimates before batches, never use a `deviceId`.

## Key Decisions Already Made (do not relitigate)

- **Architecture: Claude Code as director, specialized tools as the crew.** Every credible 2026 pipeline converged on this split. No single downloadable tool covers Dan's full list.
- **Finished-MP4 model, not timeline-handoff.** Dan wants Claude to deliver the final video. ButterCut's output is a Premiere/FCP/Resolve timeline for a human finisher — wrong model for this goal. ButterCut Pro ($49/yr) is only worth buying if Dan's editor (Romeysa) wants an AI assistant inside her NLE; that's a separate, optional decision for Dan.
- **The edit lives as a plan file** (YAML/JS: segments, treatments, B-roll slots, graphics cues), same as the shorts pipeline's `segments.js`/`plan.js`. Revisions = edit the plan + re-render. This is the whole reason to build in-repo instead of installing a black-box tool.
- **Motion graphics: Hyperframes V2** (HeyGen, Apache 2.0, official Claude plugin/connector). Write HTML+GSAP, render video. Beat Remotion head-to-head with identical Claude prompts: 60s render vs 162s + 4-min build, 4MB vs 14MB, and LLMs write plain HTML more reliably than Remotion React. Remotion is the fallback only if Hyperframes hits a wall.
- **Color: color-grade-ai** (Claude Code skill, github.com/isaacrowntree/color-grade-ai — well-engineered, 9 test suites) generates corrective `.cube` LUTs from analyzed frames (white balance, skin tone, exposure, shot-matching against a reference). Apply via ffmpeg `lut3d` with `interp=tetrahedral` in our render chain. Resolve MCP node grading is the heavy fallback, NOT the default (needs Resolve Studio $295).
- **Audio: free/local first.** ffmpeg `loudnorm` to −14 LUFS (YouTube standard) + DeepFilterNet or resemble-enhance for room-noise/voice cleanup. Auphonic API is the paid escape hatch only if local quality disappoints Dan.
- **Cropping:** existing cropdetect + static crop recipes for longform (locked-camera teleprompter footage doesn't need subject tracking). MediaPipe/AutoFlip-style tracked reframing is a future Shorts upgrade, not in scope here.
- **Full-screen graphics:** J2 system via HTML→PNG or PIL, exactly as `/shorts` does. New habit to adopt from the successful creators: a **brand-kit markdown + reusable component catalog** so assets compound across videos.
- **Rough-cut engine: decided by the Phase 1 bake-off**, not by opinion. Candidates: build-our-own (transcript+silence, extending `/shorts`), video-use (open source), Selects MCP (free API key, 10ms cut precision, preview links Claude can check). This is the one genuinely open architecture question and the bake-off answers it with evidence.
- **Claude can't watch the final render.** QC assertions + contact sheets catch mechanical defects; Dan's eyeball is the taste gate. Plan for a review loop, don't promise unattended perfection.

## Detailed Plan

### Phase 1 — Rough-cut bake-off on one real shoot (~1 session, near-$0)

1. Pick the footage with Dan: ideally the raw files from his most recent shoot (ask which folder; `YouTube Long Form Video Content/` holds prior projects). Need one folder with multiple takes and junk to cut.
2. Install **video-use**: `git clone https://github.com/browser-use/video-use`, symlink into `~/.claude/skills/`, `uv sync`, ffmpeg already present. It wants an ElevenLabs key for transcription — **first try swapping in our local Whisper output** (its transcript format is documented in the repo); only pay ElevenLabs (~$0.01/10min) if the swap is more than ~30 min of work.
3. Install **Selects** (cutback.video/selects — Mac desktop app + MCP, free API key) and register the MCP server with Claude Code.
4. Optionally install **ButterCut free** (github.com/barefootford/buttercut, runs in Claude Desktop) — only if time permits; it's the timeline-handoff model and mostly serves as a quality reference for take-selection.
5. Run the SAME footage through each: judge (a) take detection — does it find the best of repeated takes?, (b) cut cleanliness — words clipped?, (c) how much finishing the output needs, (d) how well revisions work.
6. **Deliverable:** a short written verdict in AI_COORDINATION.md naming the rough-cut engine for Phase 3 (own-pipeline vs wrapping one of these). Dan reviews the candidate rough cuts.

### Phase 2 — Adopt and validate the two new tools independently (~1 session, near-$0)

1. **Hyperframes V2:** install via the official Claude plugin (claude.com/connectors/hyperframes-heygen or github.com/heygen-com/hyperframes). Validate by producing one motion-graphics test card in the J2 style (black/white Manrope/red-bar, AbsByAI.com) and one animated caption sequence from real word timestamps. Confirm render specs (1080p, correct fps, alpha or composite path into ffmpeg).
2. **color-grade-ai:** install (Python3 + Pillow/NumPy/PyYAML, Ruby 2.7+ — both on this Mac). Validate on real frames from Dan's kitchen/teleprompter footage: generate a corrective LUT, apply via `lut3d`, render before/after stills, **Dan eyeballs skin tone** (the thing LUTs most often break; also our judge's top-weighted dimension for a reason).
3. **Audio chain:** on a real voice clip, run DeepFilterNet (or resemble-enhance) → `loudnorm` (two-pass, target −14 LUFS) and A/B against the raw audio for Dan.
4. Write a `brand-kit.md` (colors, fonts, logo paths, caption spec, J2 rules — mostly extraction from the shorts skill) that Hyperframes compositions and graphics generation will read.

### Phase 3 — Build `.claude/skills/longform-edit/SKILL.md` (~1–2 sessions)

Extend the `/shorts` architecture to longform; do NOT start from scratch. Components:

1. **Ingest:** chunked Whisper transcript + silencedetect map + scene detection (`spawnSync`, assert the showinfo log is non-empty — the stderr trap) + midpoint contact sheets per scene.
2. **B-roll index:** one-time pass over `Media/B roll/` producing a searchable index (per-clip 1fps contact sheet + Whisper transcript where narrated + a one-line description). Cache it — the library changes rarely.
3. **Rough-cut stage:** per the Phase 1 verdict. If own-pipeline: Claude reads the transcript, marks junk/false-starts/repeated takes, proposes the keep-list; every cut snapped to measured silence; Dan approves the keep-list before render (same "Dan picks the segments" rule as `/shorts`).
4. **Edit plan file** (`plan.yaml` or `plan.js`): ordered segments with per-segment treatment (crop/zoom), B-roll slots (library clip + timecode or `generate:` directive), graphics cues, SFX/music cues. This file is the revision surface — document that explicitly in the skill.
5. **Finish chain per render:** treatments → `lut3d` (Phase 2 LUT) → audio (cleanup + loudnorm + 30ms fades at every cut — video-use's trick, prevents pops) → burned captions if wanted → Hyperframes overlays composited → concat.
6. **AI-clip hook:** `generate:` slots route to `_shared/gemini-image.js` (stills) or the make-ad Kling runner (motion), with cost stated before any batch (COSTS.md rules).
7. **QC:** port the shorts assertion suite + add duration-vs-plan for the full video, loudness assertion (measured LUFS within ±1 of target), and a final contact sheet for Dan.
8. **Revision loop:** a documented `revise` flow — Dan's notes → plan-file diffs → re-render only affected pieces (per-segment intermediates make this cheap, same as shorts).
9. Write the skill's Lessons section from what Phases 1–2 actually taught (a deliverable, not optional — same rule as make-ad).

### Phase 4 — First full video end-to-end (~1 session + Dan's review)

1. Run `/longform-edit` on the next real shoot's footage start to finish.
2. Dan reviews the rough cut (gate 1) and the finished render (gate 2), gives at least one real revision round — **the revision round is the acceptance test**, not a nice-to-have.
3. Fold new lessons into the skill; check off the dashboard task (Rule 9).

## Things to Avoid / Lessons Learned

- **Whisper timestamps lie across pauses** — measured silencedetect intervals are ground truth for every cut. Widening the snap window clips the first word instead. Some sentences have NO cut point (zero-length gaps); end the segment earlier.
- **Don't judge a shot from one frame** — midpoint contact sheets missed graphics that were only up 4–5s; scan end-to-end when it matters.
- **ffmpeg traps already paid for** (all in the shorts/make-ad skills): `-loop 1` stills are infinite streams (need `-t` + `shortest=1`) and default 25fps (pin `-framerate 24`/`-r`); `overlay` adopts its first input's rate; `sine` emits at −18 dBFS; audio must be pulled once per piece and laid over concatenated video (`-an` per shot) or splices pop; `execFileSync` loses ffmpeg's stderr.
- **When a QC metric fails, verify the metric before "fixing" the media** (the Hann-window 0.707 bleep false-alarm; the loudness-based splice check that always fails).
- **Never lip-sync repaint** for talking scenes; native Veo dialogue + voice-clone is the working architecture (make-ad lesson) — relevant if AI clips ever include speech.
- **Media stays out of git.** The repo is PUBLIC. `Media/`, `YouTube Long Form Video Content/`, `Short-form video content/` are ignored; run `git check-ignore -v` on any new output folder before staging. The original V4 pipeline was lost to this once — commit the CODE (skill, scripts, plan templates), never the footage.
- **The competitor-authored critique** (cutback.video's "what breaks" post) is directionally right — transcript-only cutting clips words, Claude can't preview, duration math drifts — but every failure has a known mitigation above; don't let it push us into buying Selects without the Phase 1 evidence.
- **Cost discipline:** transcription is free (local Whisper); Selects/ButterCut/video-use/Hyperframes/color-grade-ai are all free tiers; only AI clip generation costs real money and falls under the $10/session cap with pre-stated estimates.
- **Two agents, one Mac:** if a bake-off session drives Claude Desktop (ButterCut) while Claude Code runs, don't fight over the same UI — sequence them.

## Relevant Files & Locations

- `.claude/skills/shorts/` — the architecture to extend (incl. `reference/full-bleed/`, `reference/cover.py`)
- `.claude/skills/make-ad/SKILL.md` — AI clip generation lessons + runners
- `.claude/skills/_shared/gemini-image.js`, `.claude/skills/_shared/COSTS.md`
- `.claude/skills/imagesandclips/SKILL.md` — B-roll contact-sheet recipe
- `Media/B roll/` (gitignored) — the B-roll library; `YouTube Long Form Video Content/` — prior projects + transcripts
- Memories: `shorts-production-style`, `thumbnail-design-system`, `ai-ad-creation-research`
- External: github.com/browser-use/video-use · cutback.video/selects (+ /selects/mcp) · buttercut.io + github.com/barefootford/buttercut · github.com/heygen-com/hyperframes (+ official Claude connector) · github.com/isaacrowntree/color-grade-ai · huggingface.co/ResembleAI/resemble-enhance · github.com/Rikorose/DeepFilterNet · auphonic.com (paid fallback)

## Model & Effort Recommendation

| Scenario | Recommendation |
|---|---|
| **If Claude usage is low right now** | **Phase 3: Claude Fable** — included in Dan's Max subscription (since 2026-07-20, no extra cost; draws normal weekly allowance, capped at 50% of the weekly limit). It's the most capable model available at zero marginal dollars, and Phase 3 is the one genuinely hard, compounding piece. **Phases 1, 2, 4: Claude Sonnet 5, standard** (installs, validation runs, executing a literal spec — top-tier capability is wasted here, and Fable burns allowance faster). |
| **If Claude usage is high / approaching a limit** | Fable draws the SAME weekly allowance (it does not sit outside the plan), so near a limit: Phases 1–2 on **Codex flagship, medium effort** (routine installs + comparative testing), and **defer Phase 3 until allowance resets rather than downgrading it** — it's a one-time architecture build worth doing on Fable. If it can't wait: Opus with extended thinking. Phase 4 on Sonnet 5 once usage allows. |

Override note: Phase 3 is effectively always-Claude — it authors a `.claude/skills/` skill that must match this repo's Claude-specific conventions (skill format, QC-assertion style, J2 brand system), and brand-adjacent graphics judgment is involved. Run each phase as its own session to keep context clean.

## Starter Prompt for the Next Task

> Execute Phase 1 of `Handoffs/handoff-20260813-longform-edit-pipeline.md` — the rough-cut bake-off for the /longform-edit video pipeline. Read that handoff and AI_COORDINATION.md first; the tool landscape and architecture decisions are settled there, do not re-research them. Ask me which raw footage folder to use, then install video-use (try local Whisper before paying ElevenLabs) and Selects (free API key), run the same footage through each, and give me the candidate rough cuts plus a written verdict on which rough-cut engine Phase 3 should use. ButterCut free is optional if time permits. Near-zero spend expected; state any cost before incurring it. Update AI_COORDINATION.md with the verdict when done.

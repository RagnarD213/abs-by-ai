---
name: hub-editing
description: "Formats and per-shoot facts: green-screen standards, chroma key, shoots, audio demos, edit kit, Muhammad workout model"
metadata:
  type: reference
---

# Editing detail

- [Realistic liquid motion](realistic-liquid-motion.md) and the approved mixed greens assets.

- [Cross-family video reviews](cross-family-video-reviews.md) covers reviewer routing and the December 11 two-video blind test.

Second-level memory index, split out of MEMORY.md on 2026-11-01 so that file loads whole. Same one-line pointers; open the entry before relying on it.

- [Hide set changes behind a cutaway](hide-set-changes-behind-cutaway.md): 12-11: composited table/set changes never slide or drop in on screen; a real cutaway clip covers the change
- [Long-form green-screen standard](longform-greenscreen-standard.md): LOCKED 10-30: Celebrity Ozempic R5 is how every long-form green-screen film is built
- [Green-screen backgrounds](green-screen-background-cycle.md): LOCKED 10-27 for long-form: greenscreen-bg template; reaction Shorts keep Codex R5
- [Reaction format](greenscreen-reaction-format.md): LOCKED 10-25: Bill Maher Codex R5 sequence, title, colour; no fixed green-screen AI since 10-27 (lean: Claude long-form, Codex Shorts)
- [Dan's skin color targets](dan-skin-color-targets.md): 12-23: he rejected a warm grade as too orange; fit color to approved ads and VSL numbers, tank included
- [Chroma key standard](chroma-key-standard.md): 10-21: Claude DS-40 R2 key is the house key (replaces Codex R3)
- [Key efficiency](chroma-key-efficiency.md): keys cheap like Codex; excerpts + key once (10-24)
- [10/15 shoot](shoot-1015-format.md): lav left only, clips; roll map
- [8/28 shoot](shoot-828-slog3-format.md): three roll families
- [9/23 shoot](shoot-923-format.md): FX30, roll map
- [Outdoor looks](outdoor-look-options-round-one.md): colour, audio, crop options round 1; studio standard
- [Audio demos](audio-comparison-clips-start-on-speech.md): start on speech
- [Sound effects](no-swipe-sound-effect.md): soft low swoosh ok
- [Cutdown seams](cutdown-seams-single-source.md): check vs master
- [Caption overprint](caption-trailing-entry-overprint.md): on CTA pill
- [Kit autofill](vertical-kit-autofill.md): kit_run.py vertical
- [Edit sheet](edit-sheet-and-kit-sheet-path.md): kit_run --sheet
- [Kit master](kit-master-path-soft-blue.md): --master --sbl
- [Editor kit](editor-shorts-graphics-kit.md): top-strip overlays
- [Ad finals](ad2-vertical-approved.md): folder + naming
- [Revision status](revision-status-check-live-doc.md): check live Doc
- [Revision pictures](revision-docs-link-every-picture.md): link each
- [Videos to Review](videos-to-review-folder.md): copy 45 s+
- [Workout edits](workout-videos-model-muhammad.md): model Muhammad
- [RO-05 recut](ro05-salad-cut-rejected.md): intro, saturation
- [Voice bass](voice-bass-standard.md): +3 dB at 120 Hz
- [Centering](vertical-centering-standard.md): crop lands on Dan
- [16:9 cards](no-height-crop-horizontal-in-vertical.md): keep full height
- [No boxes](no-boxes-without-reason.md): fill the frame
- [Decision budget](decision-budget-per-video.md): 10-15 per video
- [BT.601 trap](untagged-video-bt601-trap.md): decode as BT.709
- [Longform finals](longform-delivery-location.md): finals in folder; work in `renderq.py workdir` folder
- [M6 network drive drops](m6-network-drive-drops.md): 11-16: M6 edits on M2 drives die when the share drops; keepalive + throttled copies
- [Client micro-approvals](client-micro-approvals-for-uncertain-edits.md): 12-07/12-10: client unhappy with a full edit = micro-approval page of every change (pre-picked clips, Skip To A Clip + My Picks), never another full render; RECOVERY-ROUND.md
- [Client VSL motion graphics and upsell tone](client-vsl-no-verdict-cards-upsell-tone.md): 12-09: ban text-heavy static verdict cards (use product shots + animated motion graphics), use positive reassuring upsell music, inherit exact latest FE assets, scan FE rejected clips, and micro-approve before full re-renders
- [Cut-out traps](cutout-frame-and-gap-traps.md): 10-30: one-frame decode lag + closed arm gaps; audit every shot
- [Audio joins smooth](audio-joins-smooth-before-ship.md): 10-20: seamscan every join, listen twice, fix; never carry a failing audio row
- [Audio strip](audio-never-over-strip.md): never past reference
- [Editor audio](editor-audio-untouched.md): untouched, --verbatim
- [Framing](framing-standard-hair-anchored.md): hair anchor, NEAR/FAR
- [Clip fit + calm camera](vertical-clip-rule-and-calm-camera.md): verticals fill, else square, else whole; camera 30% calmer; clip_fit.py
- [Take picks](take-selection-rule-approved.md): last clean take
- [Jump cuts](muhammad-trial-edit-analysis.md): punch-in or insert hides
- [Swearing](swearing-never-cut-never-ask.md): stays, never ask
- [No next round until review is finished](no-next-round-until-review-finished.md): 11-16: notes still coming or a decision open = write the handoff and wait; never start the next chat on partial feedback
- [Review page](review-page-what-i-decided.md): "What I decided"
- [Review pages seek](review-page-must-seek.md): review_server.py only; http.server cannot scrub
- [Review page plays in side pane](review-page-plays-in-side-pane.md): 11-14: Dan reviews in the app's side pane; load a video into the player at start, side panel from 760 px, test at 800 and 1150 px; 12-18: no sound = the app mutes the pane unless launchPreviewSound is on (check that first)
- [Neon review needs picture first](neon-review-needs-picture-first.md): 12-22: Neon can't open large MP4s; xreview now adds exact reading parts by itself, no flags or private copy; export with a keyframe every 2 s
- [Select, not kill](review-pages-select-not-kill.md): 11-12: on pick pages he clicks what he WANTS (Select/Pick); untouched = out; clip template changed
- [Edit Queue page](edit-queue-artifact-is-working-list.md): show every change
- [Self bake-off](self-bakeoff-before-dan-reviews.md): judge first
- [Round 1](round1-full-graphics-review.md): show all graphics
- [Whole short in one round](short-form-whole-video-round.md): ads/shorts nearly approved: full video, not 30 s
- [Zero-edit goal](revisions-zero-edit-goal.md): diff Dan's edits
- [Revision voice](revision-docs-in-dans-voice.md): always as Dan
- [Editor messages](editor-message-voice.md): Dan's voice, praise first
- [Human editor tolerance](human-editor-end-of-job-tolerance.md): 11-02: late rounds from Muhammad/Zeeshan send back only missing/broken things; polish goes to "For Dan's call"
- [Real demos + down-arrow CTA](real-demos-and-down-arrow-cta.md): 11-19 exercise demos in any video = real B-roll (gym + home); funnel video CTA = "Click the button below" + down arrows, no in-video button
- [Gemini agy for next long-form green screen](gemini-agy-next-longform-greenscreen.md): 11-25 default after RO-24 blind rebuild passed; Dan launches it natively, never Claude/Codex; not yet an AGENTS.md rule
- [No usage pause for edits](no-usage-pause-for-edits.md): 12-10: the 90%-weekly-usage stop for edits is lifted; keep editing regardless of usage
- [AAC export spike](aac-encode-peak-spike.md): 12-23: ffmpeg AAC at 256k can add a peak the mix does not have; check the export, use 320k
- [Vertical Shorts first](shorts-vertical-first-broll-final-check.md): 11-16: no horizontal previews; color-correct every B-roll insert

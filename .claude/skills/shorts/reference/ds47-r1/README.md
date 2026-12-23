# V-Taper Exercises SFC R1 · DS-47

Private Codex recipe; media outside Git. Full request is a dedicated Short. R1 delivers the required outdoor colour/voice/crop choices and all proposed visuals in narrated context. Planned speech60.427s; no complete Short, burned captions, final delivery gate or independent full-candidate audit yet. No Dan approval.

Work: `/Volumes/Extreme/_edit_work/DS-47/round1/`. Read its `RESUME.md`, `edit-plan.json`, `records/` and `Docs/DS47_R1_REVIEW_RECEIPT_20261026.md`. Review: http://127.0.0.1:9214/. Three genuine choices; recommended B/A/1. Pause for those choices under current VIDEO-RULES outdoor and pre-render approval rules. Acquire editcap before production; release while with Dan.

Adapted from `ds55-look-r1` rather than a new voice/framing system. Shared voice_chain/audio_gate, landing, HyperFrames0.8.97 templates and RGB compositor are the only implementations. Presenter Rec.709 native portrait autorotation, no extra transpose. B-roll already has its source LUT and is adjusted, not LUT-processed again. Cached context base parts compare exact source start/frame count/crop/grade; do not reuse after source changes without fingerprint verification.

Rebuild order, only when needed: shared selftest once; prepare.py; graphics.py; assets.py; track_vacuum.py; contexts.py; render look.py; shared audio_gate on voice-A.wav with `--ab review/media/reference-then-recommendation.m4a`; mux_look_final.py; page.py; check_look_final.py; review_server.py refresh. Calls run inside the shared render queue. run_prepare.sh is the test/prepare wrapper. No full-film command exists yet.

listen_final.py makes five paid Gemini quality requests. Existing response/mapping/usage files should be reused, not rerun out of habit. gemini_listen.py reads the existing local key without printing it. The seven quality calls were estimated under$2 total; actual billed dollars unavailable. No new image/motion generation.

Learned traps: sidecar C1756 words are corrupt in the study sentence and the160 token spans a removed restart; align the actual kept words before captions. The clean opening is read3. Use the corrected ARENT line and full second vacuum instruction. B0450 needs a1300-wide source window for both dumbbells; B0428 needs its full height and room under the title as Dan stands. Dense shared landing track, not one guessed crop center. Shared audio_gate --ab writes AAC: use .m4a or .mp4, never .wav. Filter `._*` AppleDouble files out of every media glob.

Keep the audio reference-tone failure explicit (A12/13), full-candidate review pending and scope of measured preview checks honest. Limited model preview screen misread moving B-roll as static and falsely called a head crop; exact native proofs and motion measurements reconcile both in the work record. Never treat that model response as an independent full-film PASS.

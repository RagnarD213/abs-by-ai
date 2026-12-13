# AD | All American Greens Upsell 3: ACV Detox Gummies — finish R3 (Codex, M6)

Name the chat "AAG Upsell 3 AD R3". Job root: `/Volumes/SSK SSD/_edit_work/WV-11/r1` (M6). Read `Handoffs/video-editing/00-RULES.md` and `.claude/skills/ad-edit/SKILL.md` first. Run `editroute/resume.py check WV-11`, then `editcap.py acquire WV-11 --title "All American Greens Upsell 3: ACV Detox Gummies" --type AD` before any render. Never upload, publish or schedule. No em dashes on screen or in Dan-facing copy.

## Dan's approved R3 scope (all already built into the files)
Price card C; S1 card says "Apple Cider Vinegar" in white with matching grammar; forest/gold graphics; 6-bottle tier emphasised; CTA "Tap The Button Below / To Add It To Your Box"; study cards full screen. Open Dan question: keep the three full-screen study cards or swap to photos/clips. WV-08 carry-overs (`plan/WV08_CARRYOVER_R4.md`, `../AAG_VSL_DECISIONS_20261212_R4.md`) are for R4, not this round.

## State at handoff (2026-12-13)
Last full render R3i (sha 8624c2e6…, 14606 frames) failed the watch judge on silent mouth movement at take joins. Fixes are ALREADY applied on disk but not rendered:
- `build/full/edl.json`: ranges 2,4,12,18,20,21 trimmed to measured speech onset minus 0.12 s (backup `edl_r3i.json`).
- `build/draft.py` (backup `draft_r3i.py`): picture always cuts with the audio join unless a full-screen card hides it; WIDE ends within 0.6 s of each top card; K cards fade out over 4 frames.
- `build/tl.py`: captions L067/L106 start with capital "And". Captions are verbatim ("found that lowers", "I bet", "full year of money back" are what he says).
- `python3 audio.py full` already ran on the new EDL (voice_E.wav 14:33). **piccuts did NOT run.**

## Steps
1. From r1: `PATH=<repo>/Media/video_edit/bin:$PATH python3 <repo>/.claude/skills/_shared/cut/piccuts.py decide --build build/full --mode raw --raw src/C1992.MP4 --edl build/full/edl.json` (~10 min).
2. In build: `python3 gtimes.py`, then `python3 draft.py full --plan`; confirm no frame gaps, no same-level adjacent visible shots, no visible shot < 1.5 s, and `lipsync` lines say "moved".
3. Change the watch dir in `run_final.sh` (`watch_r3i` → `watch_r3j`), run `bash run_final.sh` (render, audio gate, gate plan, watch pass). Known non-fixes: `audio:stamp`/tone (Dan's locked voice E), `captions:sync` (gate back-search artifact; see `full/caption_sync_evidence.md`).
4. Update `full/negative_events_scan.json` for the new sha (frames_checked int), rerun `python3 gate_plan_r3.py`.
5. Fresh independent judge on `review/work/watch_r3j/JUDGE_PROMPT.md` → `logs/findings.json`; `watch.py --judge logs/watch_pass.json --findings logs/findings.json --by "<who>"`. Check every take join for silent mouth movement ≥ 0.3 s; fix and re-render if found.
6. While still holding the slot (xreview refuses without it), run `xreview.py run WV-11 --round 3 --video "build/full/WV-11 R3 full 1080p.mp4" --editor opus --brief /Volumes/SSK SSD/_edit_work/WV-11/WV-11-R3-BRIEF.md --sha256 <sha> --title "All American Greens Upsell 3: ACV Detox Gummies"`. Never render over the file while it runs. Move the old `round3/xreview` aside first. Codex Video Understanding failed twice before; Neon worked.
7. Delivery gate: `deliver/gate.py FILE --format ad9x16 --plan build/full/gate_plan.json`.
8. Update `review/work/r3_checks.json` frame count, `python3 review/recipe/build_page_r3.py`, serve `review_server.py 11011 "<r1>/review"`, check at 800/1150 px with `?review_mode=automation` (silent).
9. Copy to `~/Movies/Videos to Review/AAG Upsell 3 AD R3 - full.mp4`; `editcap.py release WV-11 --review`; queue `queue.py set WV-11 draft_review` + artifact sync + `mark-synced`; `notify_review.py WV-11 --title "All American Greens Upsell 3: ACV Detox Gummies" --url http://127.0.0.1:11011/`; update the WV-11 board line; safe-push.

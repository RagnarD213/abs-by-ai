AD (All American Greens sales video). Task name: `AAG VSL AD R1`.

# WV-08 All American Greens VSL, Round 1: continue on the M2

Written 2026-12-09 by the M6 Claude chat "AAG VSL AD R1" after the read-only prep below. That chat stopped before any production because (a) `editroute.py pick WV-08 --kind VSL --round 1 --chroma` routed the edit to the **M2** (Extreme at `/Volumes/Extreme/_edit_work/WV-08`, 1.89 TB free), and (b) its own context was already 67% full from loading the rules. Nothing was claimed, acquired, rendered or generated. Queue row is still `ready`.

## Usage guard (Dan, 2026-12-09, first priority)

Dan: "Can you monitor usage and pause this if we hit 90%? I want to ensure that Joint Vigor OTO1 has enough usage to complete its task as first priority."
- Call `mcp__ccd_session_mgmt__get_usage` before every heavy step (each render, each agent launch, each review build). If "Weekly · all models" is at or above 90%, stop production at a clean point, release the slot (`editcap.py release WV-08 --review` if a page is up, else plain release), write the state into this file and tell Dan.
- Reading at handoff: weekly all models 52% (resets 2026-12-10 16:00 UTC), Fable 60%.
- Joint Vigor OTO1 (`SRM-JV-OTO1-R1`) holds an active edit slot; never take work or capacity from it.

## Job

Execute `Handoffs/video-editing/WV-08-all-american-greens-vsl.md` with `/ad-edit` (Dan named it), after `Handoffs/video-editing/00-RULES.md`. One native 9:16 phone VSL, V Shred model, no 16:9. Approved house chroma key (`.claude/skills/_shared/chroma-key/README.md`), calibrated to C1989. Best take of every line, first review before any full render (`.claude/skills/_shared/PRE-RENDER-APPROVAL.md`), every gate, a fresh `ra-reviewer`, deliver, notify Dan (`notify_review.py`), `queue.py set WV-08 delivered --by Claude` plus the Edit Queue artifact mirror.

Start: `queue.py set WV-08 in_progress --by Claude`, one ACTIVE board line, `editcap.py acquire WV-08 --title "All American Greens VSL" --type AD` on the M2.

## Source facts already verified

- `C1989.MP4` on M2 Extreme `/Volumes/Extreme/12:08 dan rose fitness shoot - green screen/` (copy on Expansion). 3663.66 s, 2160x3840 after rotation -90 (no transpose), 29.97, Rec.709 tags present, black tank, green screen.
- Sidecar complete (`C1989.roll.json`): lav verdict single-live, `-map 0:a:0 -af pan=mono|c0=c0`; transcript Whisper small, 8,379 words.
- The small-model transcript garbles several spans (e.g. the wheatgrass cholesterol take, the "Look at these five foods" counter takes, product-label section) and merges restarts. Re-transcribe kept spans with the chunked pass (`ad-edit/reference/whisper_chunked.py`) or medium/large in 8 s isolated windows before locking any take, and run `_shared/cut/junk.py` (STRETCH, REPEAT, ORPHAN).
- Non-script material to exclude: prompter "roll it back" calls, centering chat with the crew, airplane-noise pauses ("I can hear it"), a crew conversation about the product name and planes, a "which one's mine" break. Airplane noise: compare floor per take (ad-edit lesson 57) and prefer the quieter take.
- The hook was read about six times at the top (0:00 to roughly 3:30); later takes are usually the fluent ones. The editor picks the hook unless two reads genuinely compete.

## Script and copy

- Script: ALL AMERICAN GREENS VSL SCRIPT - FINAL, Google Doc `1ou_totUDpxO4OIijJZfjtDGxpiEIfpHvxBQuSdpexNg`. Filmed wording wins.
- Final copy edits: `Docs/COPYEDIT_ALL_AMERICAN_GREENS_VSL_PASS2_AS_DELIVERED_20261203.md`.
- Audience: mostly men plus 5-10% women, 30-60. No "guys like us" or male-only on-screen framing (memory `all-american-greens-audience-framing`).
- Spoken claims Dan filmed are pre-approved; on-screen graphics follow the believable-claims rule.

## Start from the approved model, not a blank folder

Great Again T VSL (WV-03), Codex, approved by Dan 2026-11-30 ("OK. Approved."): `/Volumes/Expansion/_edit_work/WV-03/round16/delivery/Great Again T VSL AD R16 - FINAL.mp4`, sha256 `e058f3f2158b101cdccec2d4e8da9f3baea9cb78c8f1ed36419c850a900abc50`. Same camera, same green-screen set style, same 9:16 VSL format, wood kitchen background.
- Its build is patch-on-patch: the full-film pipeline lives in `/Volumes/Extreme/_edit_work/WV-03/round8/` (BRIEF_R8_FILM.md, tools/, graphics/, motion/), with later fixes in `/Volumes/Expansion/_edit_work/WV-03/round9` to `round16` (`round10/recipe`, `round12/recipe/assemble.py`, `round12`'s `patches.E`, `round8 card_timing_r8`). Key recipe: `WV-03/round1/key/recipe`. Read round8's film brief and round16's `checks/independent-review.md` first.
- Benchmark rule: compare colour, key edges, voice, framing, graphics and pacing against that R16 master side by side before Dan sees anything.
- Dan's background pick for Great Again T was the wood kitchen; for a new product, show the opening in the WV-03 wood kitchen next to one alternative only if the review method calls for a look choice, otherwise carry the wood kitchen.

## First review contents (per PRE-RENDER-APPROVAL)

Opening (first minute) keyed and graded in context, colour and level-matched voice options starting on speech, every graphic as a still then in motion (Soft Blue Light HyperFrames), all stock/library/AI items (AI frames as START+END pairs after `framecheck/gate.py` and a fresh `frame-reviewer`), and the full take map with any proposed spoken-line cuts shown as the full transcript with strikethrough. Product imagery: real All American Greens tub/label assets first; search the clip library and the 12/08 shoot before generating.

## Starter prompt (new Claude session on the SSH connection `m2`, Opus 5.5, high effort)

> AD (All American Greens sales video). Name this chat "AAG VSL AD R1". Read `Handoffs/handoff-20261209-wv08-aag-vsl-r1-m2.md` first and follow its usage guard: check usage before every heavy step and stop at 90% weekly, because Joint Vigor OTO1 has priority. Then read `Handoffs/video-editing/00-RULES.md` and `Docs/SHOOT_1208_FOOTAGE_REPORT.md` and execute `Handoffs/video-editing/WV-08-all-american-greens-vsl.md` on this Mac: cut "All American Greens VSL" from the 12/08 shoot, roll C1989. Use /ad-edit. Key with the approved house chroma key. Start from the approved Great Again T VSL R16 recipe named in the handoff. Best take of every line, first-review approvals before the full render, every gate, independent audit, deliver, send me the review copy, update the queue.

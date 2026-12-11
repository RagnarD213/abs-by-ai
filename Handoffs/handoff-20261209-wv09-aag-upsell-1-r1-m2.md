AD (All American Greens sales video). Task name: `AAG Upsell 1 AD R1`.

# WV-09 All American Greens Upsell 1: Pre-Paid Packs, Round 1: continue on the M2

Written 2026-12-09 by the M6 Claude chat "AAG Upsell 1 AD R1" after read-only prep. It stopped before production because
`editroute.py pick WV-09 --kind AD --round 1 --chroma` routed the edit to the **M2** (rule 4: a full chroma key goes to the
M2 first; it had a free slot, 2 of 3 in use; the M6's 2 slots were both full). Work folder:
`/Volumes/Extreme/_edit_work/WV-09` on the M2 Extreme (1.77 TB free). Nothing claimed, acquired, rendered or generated.
Queue row is still `ready`.

## Usage guard (carried from Dan's WV-08 instruction, 2026-12-09)

Dan, on the sibling VSL: "Can you monitor usage and pause this if we hit 90%? I want to ensure that Joint Vigor OTO1 has
enough usage to complete its task as first priority." Same rule here: `get_usage` before every heavy step (render, agent
launch, review build); at 90% weekly (all models), stop at a clean point, release the slot, write the state into this file
and tell Dan. Reading at handoff: 67% weekly, resets 2026-12-10 16:00 UTC. Never take capacity from Joint Vigor.

## Job

Execute `Handoffs/video-editing/WV-09-all-american-greens-upsell-1-pre-paid-packs.md` with `/ad-edit` (Dan named it),
after `Handoffs/video-editing/00-RULES.md`. One native 9:16 phone upsell, no 16:9. Approved house chroma key
(`.claude/skills/_shared/chroma-key/README.md`), calibrated to C1990. Editor picks every take (hook too, unless two reads
genuinely compete). First review before any full render (`.claude/skills/_shared/PRE-RENDER-APPROVAL.md`), every gate, a
fresh `ra-reviewer`, deliver, notify Dan (`notify_review.py`), `queue.py set WV-09 delivered --by Claude` plus the Edit
Queue artifact mirror.

Start on the M2: `queue.py set WV-09 in_progress --by Claude`, one ACTIVE board line,
`editcap.py acquire WV-09 --title "All American Greens Upsell 1: Pre-Paid Packs" --type AD`.

## Source facts already verified

- `C1990.MP4` (16.7 GB, 914.4 s) on M2 Extreme `/Volumes/Extreme/12:08 dan rose fitness shoot - green screen/`, copy on
  Expansion. Portrait: decode to 2160x3840, no transpose. Black tank, green screen. Read: slate 0:00-0:21, upsell
  0:21-14:48, prompter glare pause about 10:30-11:13, wrap 14:48-15:14.
- Sidecar complete (`C1990.roll.json`, `.roll.md`, contact sheet): lav verdict single-live, channel 0 only
  (`-map 0:a:0 -af pan=mono|c0=c0`, SNR 38.4 dB, EDT 72 ms); channel 1 is dead (-68.8 dB).
- The sidecar transcript is Whisper small. On the sibling VSL roll it garbled spans and merged restarts: re-transcribe kept
  spans with `ad-edit/reference/whisper_chunked.py` or 8 s isolated windows, and run `_shared/cut/junk.py` before locking
  any take.

## Start from the approved model, not a blank folder

Great Again T Upsell 1: Prepaid Packs (WV-04), finalized by Dan 2026-11-21. Same format (9:16 upsell on green screen, wood
kitchen), same offer structure. Master: M2 `/Volumes/Expansion/_edit_work/WV-04/round5/GAT Upsell 1 AD R5 - FINAL.mp4`,
SHA-256 `e7df11bb30cf824dff99d448e939d71b3a4fde9caad9a2ee0c2be221b05b877e` (M6 copy in `Codex Ad Videos/Great Again T
Upsell 1 - Prepaid Packs/`). Recipes: `WV-04/round2-plan`, `round3`, `round4`, `round5/ROUND-5-FINALIZATION.md`. Benchmark
colour, key edges, voice, framing, graphics and pacing against it side by side before Dan sees anything.

Dan's standing direction for these upsells (WV-04 round 2 handoff, still in force):
- Cleaner, less busy and more trustworthy than the VSL. Dan on camera is the default for every line.
- AI clips: at most two or three in the whole upsell, each shown first as a blind START+END pair. In WV-04's final he cut
  the only remaining AI clip (the sofa) for camera footage, so lean to none.
- Graphics: the script's own on-screen cues (pack/price card, the unchecked checkbox, the button pill from the first "click
  the button" to the end) plus a few key-point cards at the larger upsell size. About one graphic a minute outside the offer.
- Production value from the camera scene: clean key, NEAR/FAR zoom step on every join, exact captions, smooth audio joins.

## Coordinate with WV-08 (same shoot, running on the M2)

The All American Greens VSL R1 (WV-08) is being cut from C1989 on the same set, same outfit, same light. Reuse its key
calibration, look and voice choices once they exist (copy into WV-09, never run inside `_edit_work/WV-08`), so the funnel's
VSL and upsells match. If WV-08 has not settled a look yet, carry WV-04's approved look and voice and show the usual
round 1 options.

## Script and copy

- Script: Upsell 1 in All American Greens Upsell Scripts 1-4, Google Doc `12qNO_rkH_x1r4cFxDUh7WW0Zv4Wez-rUE3P7fOUOWtk`.
  Filmed wording wins.
- Audience: mostly men plus 5-10% women, 30-60. No "guys like us" or male-only on-screen framing (memory
  `all-american-greens-audience-framing`). Spoken claims Dan filmed are pre-approved; on-screen graphics follow the
  believable-claims rule. Price cards must match the prices Dan actually says on camera.
- Product imagery: real All American Greens tub/label assets first (`Handoffs/greens-funnel-*`, the label contest folder);
  search the clip library and the 12/08 shoot before generating anything.

## Starter prompt (new Claude session on the SSH connection `m2`, Opus 5.5, high effort)

> AD (All American Greens sales video). Name this chat "AAG Upsell 1 AD R1". Read `Handoffs/handoff-20261209-wv09-aag-upsell-1-r1-m2.md` first and follow its usage guard: check usage before every heavy step and stop at 90% weekly, because Joint Vigor has priority. Then read `Handoffs/video-editing/00-RULES.md` and `Docs/SHOOT_1208_FOOTAGE_REPORT.md` and execute `Handoffs/video-editing/WV-09-all-american-greens-upsell-1-pre-paid-packs.md` on this Mac: cut "All American Greens Upsell 1: Pre-Paid Packs" from the 12/08 shoot, roll C1990. Use /ad-edit. Key with the approved house chroma key. Start from the approved Great Again T Upsell 1 R5 named in the handoff and match the WV-08 VSL's look. Best take of every line, first-review approvals before the full render, every gate, independent audit, deliver, send me the review copy, update the queue.

## State log

- 2026-12-09 17:35 CT (M2 chat "AAG Upsell 1 AD R1"): queue `in_progress` (rev 2, set on the M6 where the row lives; artifact mirrored). Board line up. Usage 67% weekly. `editcap acquire` exit 3: all 3 M2 slots busy (WV-08, RA-25, RA-32) and the M6 is full too; WV-09 is first in line, `editcap.py wait WV-09` armed in the background. Read-only prep done: Upsell 1 script saved to `/Volumes/Extreme/_edit_work/WV-09/r1/script/aag_upsell1_script.txt`; sidecar read. WV-08 has voice options (recommends E, GAT chain adapted to C1989) and graphics in progress but no Dan pick yet, so WV-09 carries WV-04's look/voice with options.
- Next when the slot opens: chunked re-transcribe of C1990 0:21-14:48, junk.py, take map; key calibration from WV-08 `r1/key` recipe (copied); opening + offer-section first review.
- 2026-12-09 evening CT (graphics subagent, M2): all 13 R1 graphics built and rendered through the render queue in `/Volumes/Extreme/_edit_work/WV-09/r1/graphics/` (`.mov` + `_still.jpg` + `_preview.mp4` each; `GRAPHICS.json`, `GRAPHICS_REPORT.md`; recipe `recipe/gfx.py`), forked from WV-04 R5 FINAL templates and placements. Key points K1 to K5, full screens F1 restock / F2 guarantee, O1 offer (6 Tubs $199, $33 per tub, instead of $97, save $64), T1 tiers ($177 / $199 hero / $299), CB unchecked "Keep My Monthly Shipments", C01/C02/E1 plain-text CTA with arrows.
- Product pixels: approved tub `web-front.png` (sha 0f46db28) copied from M6 `Contest/approved/all-american-greens-final-20261202/` into `r1/graphics/assets/product/`; WV-04 gold seal. No AI, $0. Usage 68% weekly at render start.
- Durations and beat times are provisional (script pace): after the take map, `gfx.py --times times.json --render` then `--previews`. Overlay cards need the wide framing under them (hair top about 442 px).
- Open for Dan (in the report): no button pill (standing 2026-11-19 rule; WV-04 wording kept), the added "Instead Of $97" line, the new tiers card, K3/K4 optional.
- 2026-12-09 19:45 CT (M2 take-map subagent): TAKE MAP done, no render. Re-transcribed C1990 20.5-914 s with medium.en in 97 pause-aligned isolated chunks plus 58 offset 7 s windows on garbled spans (`r1/asr/`); recipe in `r1/recipe/` (WV-08 scripts adapted). 130 script lines all mapped; est. **9:07 at 1.0x** (~8:38 with pause tightening). Hook = read 2 (41.4-51.1 s), read 1 equal, not brought to Dan.
- Prices all said as scripted ($199/$33/$97/$64/$383/$299/$177). junk.py on final EDL: 0 confirmed, 0 high; fixed HEAD breath at L084. Listen checks: L111 "keep coming" heard as "keep tumming" by every pass (only read); L049 "stay on" heard "stand".
- Windows: opening L001-L014 src 41.42-128.92 (cut 0:00-0:56.9); offer L088-L112 src 546.82-712.04 (cut 6:24.2-7:48.2). Outputs: `r1/plan/take_map.json|md`, `edl_take_map.json`, `full_transcript_proposed.md`, `junk_report.json`. Next: key/look/voice, first review per PRE-RENDER-APPROVAL.
- 2026-12-09 21:05 CT (M2 key/look/voice subagent): KEY done, house R2 recipe, RIM=3, fresh C1990 plate (camera unchanged vs C1989). Opening plate `r1/key/plates/O1_fg_straight_alpha_ungraded.mov` (ProRes 4444 alpha, src 40.83-129.07 s, 2645 f) + lav wav. Full-piece: mcflicker 0.566/0.744 worst, hair 0.506/0.848; rim 0.0104 vs camera 0.0623; see-through = soft hair strands only; specks single pixels + one real hair tip. Detail `r1/key/CALIBRATION_C1990.md`.
- Levels (WV-04 rule, hair top y 77): FAR 1.1975 (camera bottom edge off screen), NEAR 1.437; head ~10% larger on screen than R5 (closer camera). `r1/work/levels.json`.
- COLOUR `r1/look/colour_options/` A WV-04 R5 exact (12% darker than R5 frame on this exposure), B WV-08 lead (+2% bright, warmest), C R5-fit (skin -1%, warmth +0.008) = recommended; `r1/look/LOOK.json`.
- VOICE `r1/look/voice_options/` A untreated, B voice_chain default, C exact WV-04 chain, D R5-fitted EQ (0.40 dB mean band diff = recommended), E WV-08 option E; all -14 LUFS / -2 TP, start on speech. Gates fail on tone only (B also flux). Measurement only, nobody listened. `r1/look/VOICE.json`, `VOICE_REPORT.md`.
- Next: build the opening/offer first review on the recommended C + D with the A/B/E alternatives playable; slot still held.
- 2026-12-09 23:02 CST (Claude, M2): R1 first review built, served at http://127.0.0.1:10909/ (managed, silent checks then owner handoff verified: 30 players load and seek, all paused, sound ready). Drafts: `r1/build/opening/WV-09 R1 opening draft 1080p.mp4` (0:56.9) and `r1/build/offer/WV-09 R1 offer draft 1080p.mp4` (1:30.6, O1/T1/CB/C01 on word times); opening copy in Videos to Review. Offer keyed as O2/O3 (frame + matte checks PASS; the extra lossless measures were skipped for both).
- Benchmark `r1/BENCHMARK.md` vs WV-04 R5: skin within 1%, -14.2 LUFS, voice bands 0.6/1.1 dB, captions identical, export hair top 34 px (PASS). No open gaps; nothing listened. Minor: lone "of" caption chunk at offer 73.4 s.
- 8 decisions on the page: colour C, voice D, CTA wording, Instead Of $97, tiers card, K3/K4, slips L111 (7:39) and L049 (3:26). Edit slot still held; parent releases and notifies.
- 2026-12-10 (parent chat): R1 first review live at http://127.0.0.1:10909/ (opening 0:56.9 + offer section 6:24-7:55, colour A/B/C rec C, voice A-E rec D, 13 graphics, full transcript, slips L111/L049). Slot released `--review`; queue `draft_review` rev 3 + artifact mirrored; Dan notified. Usage 80% weekly. Open nits: lone "of" caption chunk at offer 73.4 s; voices/joins measured not listened. Next on Dan's picks: `editcap acquire`, full 9:07 assembly with the remaining key-point cards, gates, fresh ra-reviewer, deliver.
- 2026-12-10 ~09:45 CT: Dan's R1 picks saved `r1/review/DAN_NOTES_R1.md` (colour B, voice E, all graphics kept, slips kept with corrected captions). Kitchen (not wood) and green graphics wait on WV-08's decisions; Dan or the WV-08 chat will message. Usage 88% weekly at the time, so heavy R2 work holds until the 16:00 UTC reset. Then: 0:22 junk fix, full-film key, grade B + voice E, green graphics variant; composite waits for the kitchen.
- 2026-12-10 ~13:00 CT (M2 R2-prep subagent): R2 prep in `/Volumes/Extreme/_edit_work/WV-09/r2/` (`R2_PREP.md`). 0:22 fixed: L007 read 1 (68.43-71.75, contiguous with L006); full EDL `r2/plan/edl.json` 27 ranges, 9:06.4; L006 "goi-" confirmed phantom (isolated medium.en x3). junk.py 0 confirmed; piccuts on all 26 joins (NEAR/FAR step each). Watch: a 0.36 s open-mouth inhale sits at the new 0:22 step (fix recipe in R2_PREP).
- Voice E full film `r2/audio/voice_E.wav` (no join clicks; gate fails tone/flux as every R1 option did). Captions R2 (`r2/build/tl.py`): "coming", "stay on", lone "of" merged. Graphics retimed (all 0.65 s earlier, R1 Soft Blue movs valid); green (WV-08 study "forest" shade) stills `r2/graphics/green/`.
- Whole-film key running in the background, one lane (20 new pieces + R1 O1-O3), then `r2/recipe/post_key.sh` bakes grade B into every plate. Provisional silent opening proof over the GAT white kitchen: `r2/proof/WV-09 R2 opening proof - PROVISIONAL white kitchen - silent.mp4`, hair >= 43.9 px.
- Waits on Dan/WV-08: kitchen and graphics colour. Composite command in `R2_PREP.md`. Slot still held (parent releases).
- 2026-12-10 afternoon CT (R2b; F1 kept at 4.2 s after re-time, parent's request): cut the 0.36 s open-mouth inhale at 0:22 (L006 out 68.04, L007 in 68.37, join pinned k=0, step on it); audio, junk, piccuts, graphics times redone; film 9:06.1. Proof v2: `r2/proof/WV-09 R2 opening proof - PROVISIONAL white kitchen - silent v2.mp4`. Silent breath frames gone; 3 frames open on the spoken "I" (in sync); air at the join ~0.08 s.
- 2026-12-10 23:20 CT (R2 key complete): P12/P13/P14/P16 re-keyed with MIN_FRAMES=10 (short pieces tripped the 200-frame partial-cache guard; r2 export_plate_ll.py guard now reads MIN_FRAMES too), grade B baked. All 23 pieces (P01-P20, O1-O3) keyed and graded; every frame count matches `pieces.json`; new-plate mid frames clean (`r2/proof/minframes/`).

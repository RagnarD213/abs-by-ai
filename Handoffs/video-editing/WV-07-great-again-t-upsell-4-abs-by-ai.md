AD (Great Again T upsell video). Task name: `GAT Upsell 4 AD R1`.

# WV-07: Great Again T Upsell 4: Abs By AI

**Current status (2026-11-29).** Dan approved Round 4. The exact 4:38.879 edit is finalized. Website setup is open in the [Round 4 setup handoff](../handoff-20261129-wv07-upsell-4-setup.md).

**Round 1 in production on the M6 (2026-11-19, Claude chat "GAT Upsell 4 AD R1", took over the held batch row chat-WV-07-R1).** Job folder `~/Projects/_edit_work/WV-07` (M6 internal; verified local copy of the C1904 range in `src/`, `src/MAPPING.json`). Take map `plan/take_map.md`; whole cut 4:41 (`film/work/edl/edl_tight.json`). Round 1 = first 78 s + every later graphic in context. Not approved, uploaded or scheduled.

## Style for the upsells (Dan, 2026-11-16, from his Upsell 1 round 1 review)

Cleaner, less busy and more trustworthy than the VSL. More of Dan on camera, fewer AI clips. Graphics and clips only now and then, on a key point. High production value. Colour Matched and voice House bass were his picks on Upsell 1; show them as the recommended options. Key-point cards are slightly larger than the VSL's (taller, and clearly wider with a lot of text). Detail: `WV-04-round-2-revisions.md`, sections 1 and 2.

## Read first

`00-RULES.md`, `.claude/skills/_shared/VIDEO-RULES.md`, and the shoot report `Docs/SHOOT_1113_FOOTAGE_REPORT.md` (format, orientation, camera clock, full roll map).
Script: Great Again T upsell scripts, Google Doc `1lOl-CdLLIkvMQmECAmHz2WmrHfbpDOzxMuKlTMtXRcc`. The filmed wording wins where Dan departed from the script.

## Sources

Working copies: `/Volumes/Extreme/11:13 dan rose fitness shoot - green screen/`. Verified second copy: `/Volumes/Expansion/Abs By AI Raw Footage/11:13 dan rose fitness shoot - green screen/`. Never modify the originals.
Times are minutes:seconds into each roll from an audio pass: close, not frame-accurate. Read each roll's `.roll.json` sidecar (word timings, mic pick) before cutting; run `pick_lav.py` if a sidecar is missing.

| roll | range | notes |
|---|---|---|
| `C1904` | 44:43-54:50 | upsell 4: Abs By AI |

Orientation: **portrait (stored 3840x2160 with rotation -90; decode to 2160x3840, add no transpose)**. Sony FX30, 29.97p, S-Cinetone / Rec.709 (grade as Rec.709, no log LUT). One stereo LPCM audio stream.

## Build

- Green screen: key with the approved house key (`.claude/skills/_shared/chroma-key/README.md`), calibrated to these rolls.
- Pick the best take of every line across all takes listed above. Watch the whole range; hook restarts and retakes are common on these rolls.
- Graphics follow the Soft Blue Light HyperFrames standard. AI clip frames, if any, go to Dan as START and END pairs first.
- First review before any full render, per `.claude/skills/_shared/PRE-RENDER-APPROVAL.md`.

## Deliver

One native 9:16 upsell video for the same phone funnel as the VSL. No 16:9. Covers and upload/setup are separate tasks after Dan approves the film (Codex owns setup).

## Starter prompts

**Claude: Opus 5.5, high effort.**
> AD (Great Again T upsell video). Name this chat "GAT Upsell 4 AD R1". Read `Handoffs/video-editing/00-RULES.md` and `Docs/SHOOT_1113_FOOTAGE_REPORT.md`, then execute `Handoffs/video-editing/WV-07-great-again-t-upsell-4-abs-by-ai.md`: cut "Great Again T Upsell 4: Abs By AI" from the 11/13 green-screen shoot, rolls C1904. Use /ad-edit. Key with the approved house chroma key. Best take of every line, first-review approvals before the full render, every gate, independent audit, deliver, send me the review copy, update the queue.

**Codex: GPT-6.1 Sol, high effort.**
> AD (Great Again T upsell video). Name this chat "GAT Upsell 4 AD R1". Read `Handoffs/video-editing/00-RULES.md` and `Docs/SHOOT_1113_FOOTAGE_REPORT.md`, then execute `Handoffs/video-editing/WV-07-great-again-t-upsell-4-abs-by-ai.md`: cut "Great Again T Upsell 4: Abs By AI" from the 11/13 green-screen shoot, rolls C1904. Use `.claude/skills/ad-edit/SKILL.md`. Key with the approved house chroma key (`.claude/skills/_shared/chroma-key/README.md`). Follow the first-review approvals before the full render. Deliver, send Dan the review copy, update `00-MASTER.md`.

AD (All American Greens sales video). Task name: `AAG VSL AD R1`.

# WV-08: All American Greens VSL

**Filmed source ready for editing.** Registered from the 12/08 shoot. Not edited, rendered, approved, uploaded or scheduled.

## Read first

`00-RULES.md`, `.claude/skills/_shared/VIDEO-RULES.md`, and the shoot report `Docs/SHOOT_1208_FOOTAGE_REPORT.md` (format, orientation, camera clock, full roll map).
Script: ALL AMERICAN GREENS VSL SCRIPT - FINAL, Google Doc `1ou_totUDpxO4OIijJZfjtDGxpiEIfpHvxBQuSdpexNg`. The filmed wording wins where Dan departed from the script.

## Sources

Working copies: `/Volumes/Extreme/12:08 dan rose fitness shoot - green screen/`. Verified second copy: `/Volumes/Expansion/Abs By AI Raw Footage/12:08 dan rose fitness shoot - green screen/`. Never modify the originals.
Times are minutes:seconds into each roll, checked against the spoken announcements in the transcripts; read each roll's `.roll.json` sidecar (word timings, mic pick) before cutting.

| roll | range | notes |
|---|---|---|
| `C1989` | 0:03-60:58 | full VSL read in sections with retakes, pickups, and airplane pauses; black tank |

Orientation: **portrait (stored 3840x2160 with rotation -90; decode to 2160x3840, add no transpose). Sony FX30, 29.97p, S-Cinetone / Rec.709 (grade as Rec.709, no log LUT). One stereo LPCM audio stream**.

## Build

- Green screen: key with the approved house key (`.claude/skills/_shared/chroma-key/README.md`), calibrated to these rolls.
- Pick the best take of every line across all takes listed above. Watch the whole range; hook restarts and retakes are common.
- Graphics follow the Soft Blue Light HyperFrames standard. AI clip frames, if any, go to Dan as START and END pairs first.
- First review before any full render, per `.claude/skills/_shared/PRE-RENDER-APPROVAL.md`.
- All American Greens audience is mostly men plus 5-10% women ages 30-60. Check final VSL copy edits in `Docs/COPYEDIT_ALL_AMERICAN_GREENS_VSL_PASS2_AS_DELIVERED_20261203.md`.

## Deliver

One native 9:16 phone VSL (V Shred model). No 16:9. Covers and upload/setup are separate tasks after Dan approves the film (Codex owns setup).

## Starter prompts

**Claude: Opus 5.5, high effort.**
> AD (All American Greens sales video). Name this chat "AAG VSL AD R1". Read `Handoffs/video-editing/00-RULES.md` and `Docs/SHOOT_1208_FOOTAGE_REPORT.md`, then execute `Handoffs/video-editing/WV-08-all-american-greens-vsl.md`: cut "All American Greens VSL" from the 12/08 shoot, rolls C1989. Use /ad-edit. Key with the approved house chroma key. Best take of every line, first-review approvals before the full render, every gate, independent audit, deliver, send me the review copy, update the queue.

**Codex: newest GPT Sol, high effort.**
> AD (All American Greens sales video). Name this chat "AAG VSL AD R1". Read `Handoffs/video-editing/00-RULES.md` and `Docs/SHOOT_1208_FOOTAGE_REPORT.md`, then execute `Handoffs/video-editing/WV-08-all-american-greens-vsl.md`: cut "All American Greens VSL" from the 12/08 shoot, rolls C1989. Use `.claude/skills/ad-edit/SKILL.md`. Key with the approved house chroma key. Follow the first-review approvals before the full render. Deliver, send Dan the review copy, update `00-MASTER.md`.

# Great Again T VSL AD R10 on the M2

[Round 9 private review with jump times](http://127.0.0.1:9831/). On November 29, 2026, Dan approved all Round 9 revisions and frames and asked for the next round to run on the M2. Use the complete 23:44 wood-kitchen film as the starting cut. Begin creative work when Dan supplies Round 10 notes.

## Verified M2 checkpoint

| Item | Where to find it on the M2 |
| --- | --- |
| Edit checkout | `/Users/danielrose/Projects/Claude/Projects/Abs By AI` |
| Working project | `/Volumes/Expansion/_edit_work/WV-03` |
| Round 9 master, SRT and evidence | `/Volumes/Expansion/_edit_work/WV-03/round9/delivery/`. Use `assembly-receipt-m2.json` for current paths. |
| Round 9 edit scripts, source assets, and notes | `round9/recipe/`, `round9/sources/`, `round9/work/` and `round9/owner-inputs/` inside the working project |
| Camera roll, exact Round 8 comparison, and older source plates | `/Volumes/Extreme/_edit_work/WV-03/src/C1903.MP4`, `round8/` and `round5/` inside the original project on Extreme |
| Recovery source | Google Drive backup `gdrive_backup:_edit_work backup 2026-11-24/WV-03/round9 (Extreme copy)` |

The previous M6 travel folder is historical. Round 9 was restored onto the M2's Expansion drive from the November 24 backup. Verified the 1080×1920 export at 42,688 frames, all 55 saved edit segments, and the presence of 23 editable insert and graphics assets. The backup checksum check matched all 167 selected files. Its receipt is `round9/delivery/checks/m2-backup-verification.txt`. The M2 reads earlier source files on Extreme and writes new work to Expansion. Its storage check selected Expansion for an additional 10 GB. Use the normal M2 render queue.

- Exact Round 9 MP4 SHA-256 `5d0d1d97544f73b1bee5fb9406f7bd6a3f611bff74fdc342ffb6d2864f219705`.
- Exact Round 9 SRT SHA-256 `4427ce451a5190a0a0ccab46c6b0da45f642bdb5cc7e4a460d643fc9f2a9adb1`.
- Exact Round 8 MP4 SHA-256 `2f8ac9bc5a3de3ee8a1bf1e001b2f789ae0047eaa14701f94f616d4126a58627`. Use its media and camera timing when needed for a requested change. The Round 9 master already includes the two narration trims and buying pause.

## Next round

1. Use **Codex GPT-6.2 Sol, High, Standard**. Verify the job routes to the M2 with the shared resume helper and acquire the existing `WV-03` edit slot on the M2 when work begins. Read the live VSL and video rules. Create `/Volumes/Expansion/_edit_work/WV-03/round10/` for new work.
2. Translate Dan’s new notes against the Round 9 player clock. Reuse the approved cut, crops, real photos, prospect exercise and Decision at Work clips, static CTA, single-screen $97 offer, and gold 365 DAY seals wherever his new notes leave them in place. The last round was reviewed as a full film. Retain the underlying media, revised captions, and exact master.
3. Use `round9/delivery/assembly-receipt-m2.json` and `round9/work/round9-frame-map.json` to map work back to source. The Round 9 recipe now resolves earlier source files on Extreme even though its project is on Expansion. `python3 recipe/full_film.py plan` from `round9/` is a read-only inventory of the saved picture. Generate requested changes from a new round directory.
4. Once there are new notes and a new candidate, inspect the affected joins and phone readability, run checks on the exact output, and provide a private M6 review with jump times. Keep media checks silent and leave the review paused with sound ready. Round 9's automated release report still shows a fail, including the inherited voice-tone flag. See `round9/delivery/checks/delivery-gate-ad9x16.json`. Creative approval of the revisions is recorded. Public release needs its own authorization and checks.

## Starter prompt

> Continue Great Again T VSL AD R10 on the M2 using GPT-6.2 Sol High at Standard speed. Read `Handoffs/handoff-20261129-wv-03-round10-m2.md`. Resume WV-03 from the verified Round 9 working files on the M2's Expansion drive and use my new Round 10 notes. Keep the approved Round 9 master as the comparison. Save new work under Round 10, then return a checked private review with jump times.

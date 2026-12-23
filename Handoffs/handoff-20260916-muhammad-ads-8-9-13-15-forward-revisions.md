# Handoff — get Ad 9's round-3 notes into Muhammad's doc and forward Ads 8, 9, 13, 15 to him

**Written 2026-09-16.** Correction to an earlier claim in this session: Ads 8, 9, 13 and 15 from Muhammad's 09-14
batch are **not** sitting unreviewed. A session on 2026-09-15 already watched all four 09-14 cuts and wrote full
timestamped revision notes — they're on disk in `revision docs/` and three of the four are already pasted into
Muhammad's shared Google Doc. **The only reviewing left to do is Ad 9's, and the only real work left is forwarding.**

## What's actually true (verified 2026-09-16 by reading the live Google Doc)

Doc: `https://docs.google.com/document/d/1L2XJKLFrRJHKlcL4Iii70iFvZeiNNeplxYQw2aeAJ_A/edit`

| Ad | Round written (local file in `revision docs/`) | In the shared Google Doc? |
|---|---|---|
| 8 | `ad8-revisions-muhammad-round3-9-15-26.md` — "This is the last list on this ad" | ✅ yes, at "AD 8 — ROUND 3" |
| 9 | `ad9-revisions-muhammad-round3-9-15-26.md` — "This list ends the job" | ❌ **missing** — the doc only has AD 9's round 1 and round 2 sections. Round 3 was written locally 09-15 but never pasted in. |
| 13 | `ad13-revisions-muhammad-round3-9-15-26.md` — "This list ends the job on this ad" | ✅ yes, at "AD 13 — ROUND 3" |
| 15 | `ad15-revisions-muhammad-round2-9-15-26.md` | ✅ yes, at "AD 15 — ROUND 2" |

Each local `.md` has a matching `.summary.md` (e.g. `ad8-revisions-muhammad-round3-9-15-26.summary.md`) written for
Dan, with a scorecard against the previous round and a **paste-ready Upwork message** at the bottom. Read those
before touching anything — they're short and they tell you exactly what changed and what's left.

Do **not** re-watch these four cuts or re-write the notes. That work is done. This is a filing + communication job.

⚠ **Not yet verified: whether Muhammad has actually been messaged.** "Forward it" on the board and the stale
`state.json` watch note are the only basis for treating these as unsent — nobody has checked his Upwork room
(`room_49041dfecc20c11fb2d7b9b0b8aac744`) directly. **Step 0, before sending anything: read his recent messages in
that room.** If he's already replying to round 3/round 2 notes (or asking about them), they were sent — don't
re-send, just catch up on his reply and report that to Dan instead.

## Do this, in order

0. **Check Muhammad's Upwork room for any reply to round 3 (Ads 8/13) or round 2 (Ad 15) before assuming these are
   unsent.** See the warning above.
1. **Paste Ad 9's round-3 section into the shared doc.** Copy the full contents of
   `revision docs/ad9-revisions-muhammad-round3-9-15-26.md` (the `## AD 9 — ROUND 3 (...)` heading through the end)
   and add it to the Google Doc, in the same place/style as the other round-3 sections (append after the existing
   AD 9 — ROUND 2 section, matching its heading format `## **AD 9 — ROUND 3 (I Tried to Get Abs With ChatGPT.
   Here's What Happened.)**`). Use the Drive doc tools already available in this session
   (`mcp__3d8f3a7c...read_file_content` to re-read current state if anything has changed since 09-16; use the
   project's Google Docs editing path the same way prior sessions have edited this doc — check `Docs/` for how
   other sessions write into Google Docs, or ask Dan if no clean tool path exists).
2. **Send Muhammad the four paste-ready Upwork messages** (one per ad, from each `.summary.md`) in his Upwork room
   (`room_49041dfecc20c11fb2d7b9b0b8aac744` — see `.claude/skills/editor-deliveries/state.json`). **Sending a
   message on Dan's behalf needs his explicit go-ahead in that session — surface the four messages and ask before
   sending**, even though the notes themselves are already approved-quality output. Combining all four into one
   message is fine if it reads cleanly; don't change their content.
3. **Update tracking once sent:**
   - `.claude/skills/editor-deliveries/state.json` → the `watch` note "Ads 8 V3, 9 v3, 13 V3, 15 V2 are new ~25-30
     MB review cuts needing /revisions (last notes 09-10)" is stale — replace it with something like "Ads 8, 9, 13
     forwarded round 3 / Ad 15 forwarded round 2 on 09-16; waiting on Muhammad's next cuts."
   - `AI_COORDINATION.md` — delete or update the "Muhammad batch 09-14 reviewed 2026-09-15 ... Forward it" bullet
     once this is done; delete this handoff's row in `Handoffs/README.md` and its own file when finished.

## What NOT to do

- Don't write new revision notes for 8, 13, or 15 — they're already in the doc and already reviewed.
- Don't touch Ads 6, 7, 10, 14 (already finalized/filed) or Ad 3 (separate round-6 thread) — out of scope here.
- Don't mark anything "final" — that's Dan's call after Muhammad answers these notes.

## Model and starter prompt

Small, mechanical job — no video work, no rendering. **Sonnet 5 or Fable 5.1, effort medium** is plenty.

> Execute `Handoffs/handoff-20260916-muhammad-ads-8-9-13-15-forward-revisions.md`: paste Ad 9's missing round-3
> revision notes (`revision docs/ad9-revisions-muhammad-round3-9-15-26.md`) into Muhammad's shared Google Doc
> (`1L2XJKLFrRJHKlcL4Iii70iFvZeiNNeplxYQw2aeAJ_A`), matching the existing round-3 sections' format, then surface the
> four paste-ready Upwork messages (from the `.summary.md` files for Ads 8, 9, 13, 15) and ask Dan before sending
> them in Muhammad's Upwork room. Update `editor-deliveries/state.json` and `AI_COORDINATION.md` once sent.

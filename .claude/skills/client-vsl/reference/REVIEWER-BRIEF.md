# The fresh reviewer

Follow the [revision review](REVISION-SAFETY.md#review-the-actual-film). First locate issues blind from the original sources and exact export. Then reconcile every plan target against the approved previews and previously rejected material. Record gaps and unconfirmed motion as pending. Never sign a continuous audiovisual review from samples. Keep each verdict tied to the inspected file.

Use critical xreview with the same approved brief and checks for all reviewers. Keep the separate continuous client verification.

**Give it:** the delivered masters (captioned and clean at the locked pace) and the SRT, their sha256 (from `gates.json`),
the master script, `STYLE-LOCK.md`, the "Visual rules" section of the blocks brief, `_shared/VIDEO-RULES.md` (headings
plus the B-roll grading, cutaway, AI disclosure, AI clip fault and scene/freeze sections). **And the client's side:** his word-for-word source copies (`<job>/client/`) and the output of
`client_ledger.py report <job> --for reviewer` (his words, where, original client time references only; no fix notes). Joint Vigor's six
reviews never saw the client's feedback doc and passed a film that ignored it. For a narrow re-check (only after a clean whole-film review), also the previous master to diff against.

**Never give it:** the editor's receipts, fix lists, STATUS.md, TIME-LOG.md, the editor's own check sheets, or your
opinion of what is fixed.

## Prompt (fill the brackets)
> You are an independent reviewer of a client direct-response VSL, category AD, job [JOB]. You have not seen how it was
> made, and you work from your own evidence only. Review the whole film: [captioned master path] (sha256 [..]),
> [clean master path], [SRT path]. Rules: [STYLE-LOCK.md path], the "Visual rules" section of [BLOCKS-BRIEF path], the
> master script [path], and from [VIDEO-RULES.md path] its headings plus the B-roll grading, cutaway, AI disclosure, AI
> clip fault and scene/freeze sections. Do not read previous reviews.
>
> The client's own instructions are in [client/ folder] and listed in [ledger report path]. Read his documents
> yourself first; then, for EVERY row of the report, find the place in the film and mark it PASS or FAIL with the exact
> time and what you see. Judge against his words, not against our plan or style lock. Check whole-film rules over the
> whole film. If you find an instruction in his documents that is missing from the report, that is a MUST. If anything
> is described as approved by the client and you cannot find his words saying so, that is a MUST.
>
> Check at least: container and hashes; the whole picture by full decode with an explicit BT.709 matrix (per-frame luma,
> black, flashes, isolated frames, freezes, every shot of 10 frames or fewer as a strip, first and last frame of every
> changed span, captioned against clean); contact sheets of the whole film, read by eye; one frame of every non-
> spokesperson shot against the casting rule; every AI shot of people against the client’s approved label treatment at native size; every
> story scene for one location, one cast and beats in order; every card for text in the caption band and for spelling
> against the script; the product reveal frame against the spoken word, and no product before it; spokesperson colour
> across the whole film; reuse of any shot within 90 s; captions against the SRT and a Whisper transcript of the opening;
> sound offline only (EBU R128, dropouts, the stem at every edit). Do not play audio aloud.
>
> The client recordings are the production inputs. Assess what the audience sees, hears and takes away. Log minor
> differences in the supplied material that preserve the message as NIT, with timestamps. Verify explicit client
> requirements and material changes introduced by the edit. For a material defect, find a fix using available takes,
> audio, B-roll or graphics. Suggest a new recording only if the VSL would be unusable or conversion severely
> compromised and no available edit can fix it.
>
> Return only the shared xreview JSON. Map MUST to blocker, SHOULD to should-fix and NIT to nit. Include time, visible evidence, client row ID where applicable, and the concrete fix. Put limitations in evidence. Keep the separate continuous playback and row verification in the exact-file client gate. Do not sign either from samples.
> Check changed shots at speed, each moving title from entry to exit, all repeat placements and the ending.
> After the blind findings, compare the exact approved excerpts with the conformed versions on each output.

## After the review
- Any MUST: fix what blocks release and keep working on the rest. Address SHOULD items that materially improve
  the cut within the schedule. Log remaining polish and run the whole-film sweeps again ([GATES.md](GATES.md)).
  Re-finish once, run the gates, and use a fresh reviewer. Follow Dan's direction for any interim owner draft.
- SHIP: Dan's page with the remaining SHOULDs listed as "For Dan's call", slot released `--review`.
- Record every ledger verdict: `client_ledger.py review <job> L<n> --result pass|fail --at <time> --by REVIEW-<x>`.
  A `done` on an item clears its old verdict, so every fix is re-verified by the next reviewer.
- Log the review in `TIME-LOG.md` with its start, end and verdict.

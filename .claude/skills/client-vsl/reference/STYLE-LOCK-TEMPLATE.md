# <Product> VSL: style lock (R4 onward)

Record [micro-approvals](REVISION-SAFETY.md) by clip ID, version, source hash, decision ledger ID and permitted placements. Separate accepted appearance from motion constraints. Keep rejected material and open calls visible.

Category: AD (client VSL). Written <date time> CT by <model> from the client ledger (`client_ledger.py report <job>`,
gate `--stage plan` PASSED <time>): <client>'s round 2 and round 3 picks (<where and when he sent them>) AND every other
instruction he has written (brief, feedback docs, messages). A lock written from the picks alone is how Joint Vigor
lost his feedback. Job `<JOB>`, <Mac>. Every render from now on (the full edit, the cut version, upsells, vertical) uses
exactly this. Change it only on the client's or Dan's written instruction, and record the change here with the date.

| Area | Locked choice | Source of truth (file, script, tool) |
|---|---|---|
| Opening (0:00 to <t>) | <option id, clip picks, in-points, shrink> | <opening builder, takes, picks.json> |
| Set and framing | <option> | <plate, compositor and its mode, key> |
| Speed | <1.1x>, pitch kept (atempo) with matching picture speed-up | <pace tool> |
| Music | <bed, source id and licence>, ducked from word timings, voice about 20 dB over music in speech, about -13.5 LUFS integrated, true peak no higher than -1 dBTP | <music tools, mix report> |
| Callouts | <style>, on the spokesperson only | <callout tool> |
| Mechanism animation | <option> | <graphics folder, sample> |
| Captions | Yellow, word by word, burned in; a clean master and an SRT alongside | <caption tools> |
| Key visuals | <approved ids>; revised: <ids and the spec for each> | <kv folder, builder> |
| Script | <full / cut set>; cut points on sentence boundaries so a cut version is a clean lift | <master script, cuts doc> |
| Delivery format | 1920x1080, H.264 yuv420p bt709, AAC 48 kHz | |

## The client's standing rules (every `rule` item in the ledger, his words, with its id)
- [L<n>] "<his exact words>" -> <how we apply it, and the gate that audits it over the whole film>
- <one line per rule: imagery he does not want reused, casting, what must not be revealed before a section, pacing,
  reference films to follow, things he said to keep>

## The client's notes on earlier footage (every open `note` item: where it lands in this film)
- [L<n>] <trial time> "<his words>" -> <the fix> at about <film time>

## Standing content rules for this job
- Casting: <the client's rule, with every exception and the script lines it covers>.
- Every figure, price, date and study detail comes from the master script (prices also checked against <order page>).
- AI scene label treatment and its source: [client decision, or the shared standard if delegated].
- No em or en dashes in any on-screen text.
- Video and images: Google subscription (Flow) first, Codex subscription as the alternative; paid API only after a
  recorded subscription failure.
- Nothing goes to the client without Dan's approval. No calls.

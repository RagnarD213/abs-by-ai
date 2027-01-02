# Client video delivery gate (AD)

**Revision scope (Dan, 2027-01-02).** Route [limited revisions to an approved cut](../../../../Docs/rules/client-work.md#limited-revisions-to-an-approved-cut-dan-2027-01-02) before using the full-build commands below. Keep the client decisions and a record of the changed scenes and delivery checks. The full-film review and receipt requirements below apply to full builds.

Version 3 requires the [cumulative plan, micro-approvals and per-export review](../reference/REVISION-SAFETY.md) before issuing a full-film receipt. Earlier receipts cannot authorize another release. Short decision previews use their own packet checks. Keep all records private.

Use the final export with its actual sound. Keep the evidence in the private client job folder. Run the gate separately on every full-film MP4 that will go on Dan's page or to the client, including any clean master or alternate pace. The review page builder and the delivery ledger both recheck the receipt before proceeding.

```sh
python3 .claude/skills/client-vsl/tools/delivery_gate.py FILE --job JOB --rows ROWS.json
python3 .claude/skills/client-vsl/tools/client_ledger.py gate JOB --stage deliver --file FILE --rows ROWS.json
```

The gate writes `FILE.delivery-gate.json` next to the movie, with the results and exact SHA-256. Keep the source files and evidence referenced by that receipt available to the page builder and delivery ledger. R5 builders accept `--video FILE --captions SRT --job JOB` after their existing `ROWS.json OUTDIR` arguments. R4's full-film builder requires `--rows ROWS.json`. Pass `--file` again for each additional client delivery variant.

## Independent review

Run `xreview.py run` as documented in [xreview](../../_shared/xreview/README.md) with `--tier critical --kind client`. Use the original client direction with the approved plan. Resolve findings before the final gate. In inputs.json set `xreview` to the absolute path of merged.json and `editor_model` to opus, fable, sol, astra or neon. Retain the underlying reports and any answers. This is separate from the uninterrupted synchronized row verification below.

## Export evidence

Under `JOB/delivery/<video-sha256>/`, save the following.

- **`inputs.json`** contains `sha256`, `editor`, `captions`, `captions_sha256`, `source_map`, and `source_map_sha256`. Use paths relative to that evidence folder or absolute paths. Supply the SRT from the final caption render at final playback speed. On a clean export use the matching delivery SRT. Save inputs from the actual export before changing any plans.
- **Source map** contains `kind: "source_ranges"`, `duration_s`, and ordered `segments` covering the complete rendered timeline. Each has `start_s`, `end_s` and `kind`. A `speaker` entry also has `source_fps` (a number or rational such as `"30000/1001"`) and `picture` and `audio` objects, each with `source` (the recording identifier) and `in_s` and `out_s` (times on that recording). Split entries at every cut, switch of source, or retime. Declare `cover` and `silent` entries with a `reason`. Include talking-head inserts and testimonials. Joint Vigor's prior exports can use `kind: "joint_vigor"` with the archived `plan`, `edl`, their `plan_sha256` and `edl_sha256`, `start_s`, `end_s`, `pace`, `duration_s`, and `exclude` (removed ranges in plan seconds). The legacy map interrogates the rendered camera plan and dialogue edit list. Precomposited inserts require their own audiovisual review.
- **`blind-review.json`** comes from an independent reviewer. Give the reviewer the export and the client's original instructions, without the editor's claimed fixes or timestamps. The report records `sha256`, `reviewer`, `reviewer_session`, `reviewed_at` (ISO-8601 with time zone), a specific `method`, `viewing: "continuous-synchronized"`, `blind: true`, `moving_video: true`, `audio: true`, `whole_film: true`, `reviewed_duration_s`, `verdict: "PASS"`, `findings: []`, and `row_verifications` keyed by row ID. A PASS entry contains `result: "PASS"`, `client_words`, `fix` (the reviewer's confirmed description, shared with the page), `observed` (specific visible or audible evidence), `spoken_quote` and `t` (seconds into this export). The reviewer must be able to inspect movement and the audio together. A contact sheet, waveform measurement or picture-only model cannot sign this report. Do not use a paid API for this review.
- **`ROWS.json`** is the page data. Its `asked` array holds `id`, `words` (the client's exact note), `fix`, `verdict`, and `t`. Use `"Done"` only with reviewer proof. For an unavailable request, use `"Can't do"` with a reason in `fix`, a matching `"CAN'T DO"` reviewer verdict and the same `evidence` list of `{path, sha256}` source records in both. Copy the client's quoted spoken phrase into `spoken_quote` if the client supplies one. For a note that gives no dialogue quote, the reviewer selects the words heard at the fix. Use enough consecutive words to identify a unique occurrence near the time. The gate finds the quote in the final-file Whisper transcript and checks both the reviewer's and page's timestamps. The builder uses the transcript time and displays **not yet** for rows still awaiting verification.
- A scoped milestone can record a correspondence-only item with `status: "correspondence"`. The matching page row has `t: null` and no film verdict. Under `ROWS.json`'s `correspondence` mapping, include its `status` (Logged or Pending), `detail` and unchanged `evidence` fingerprint. The exact-file delivery ledger also requires the independent correspondence verdict, which confirms the record and its pending state where applicable.

## Remeasured caption evidence

The default check uses local Whisper on the actual export. An independently remeasured full word transcript can be supplied with `--caption-evidence FILE` when the automatic transcription misidentifies terms or cue boundaries. Supply the exact video and SRT SHA-256, the SHA-256 of the export’s decoded 16 kHz mono signed 16-bit PCM, the measurement method, the word locations, and the source evidence with its file hashes. The gate decodes and hashes the final soundtrack again and applies the same caption and row checks. It records the evidence in the receipt.

## What runs

1. Local Whisper decodes the final audio, checks the captions and supplies transcript timestamps.
2. The saved render plan and dialogue edit list check the picture and audio source times within one source frame on every declared speaking segment.
3. The gate checks the critical xreview reports and editor responses against the exact file. A separate Astra High stills and transcript comparison retains the legacy `gemini` receipt key. Keep source sync and the continuous synchronized client verification. Sampled evidence alone cannot sign that verification.
4. Evaluate these findings against the exact export. Use `--gemini-adjudication FILE` with the exact-file `sha256`, `audit` fingerprint and `decisions` keyed by the original `flag`. Each decision records `verdict` (`CONFIRMED` or `NOT CONFIRMED`), specific `observed` evidence and its `{path, sha256}` fingerprints in `evidence`. Confirmed defects fail the receipt. Unconfirmed automatic findings remain advisory. Any overlap with an unsettled client instruction or required check stays open in the independent revision review until verified. Source sync, captions, a passing blind review, and transcript evidence for every Done or Can't do row are required for delivery.

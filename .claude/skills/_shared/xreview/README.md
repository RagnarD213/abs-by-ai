## Review slot sharing (2026-12-12)

Run outside a production wrapper. Set EDIT_REVIEW_JOB to the acquired job ID for subfolders. Keep the printed attempt ID for editcap.py corrections JOB ATTEMPT or clean JOB ATTEMPT after evaluation. See [the complete operating instructions](../editcap/README.md#review-slot-sharing-2026-12-12-both-macs). Never use an internal review as an owner handoff or clearance.

# Independent video review

Run after the editor's full gates and self bake-off. Keep the frame, motion, watch, benchmark and client checks. The overnight queue runs this step automatically. For interactive jobs use the full delivery gate with its xreview options, or run directly from the project root.

```sh
XR=.claude/skills/_shared/xreview/xreview.py
python3 "$XR" run "$JOB" --round "$N" --video "$FILE" --editor "$MODEL" --brief "$BRIEF" --sha256 "$HASH" --title "$TITLE"
python3 "$XR" check "$JOB" --round "$N" --video "$FILE" --editor "$MODEL" --brief "$BRIEF"
```

JOB is the job directory or a matching parent ID of FILE. Use the approved blind plan only. The default search covers JOB/roundN, JOB/rN and JOB for JOB-RN-BRIEF.md, ROUND-N-PLAN.md and RN-BRIEF.md. Never pass editor notes, build logs, answers, prior reviews or later decisions. Use --checks for an approved skill checklist when the default skill does not match. For clients include the original client direction in the approved brief and keep separate continuous synchronized verification and the ledger. For multiple variants use separate job subfolders.

| Editor | Routine | Critical |
|---|---|---|
| opus | Astra, Neon | Fable, Astra, Neon |
| neon | Opus, Astra | Fable, Opus, Astra |
| sol or astra | Opus, Neon | Fable, Opus, Neon |
| fable | Astra, Neon | Astra, Neon |

The explicit Opus critical row includes Fable. For Fable edits, where the table specifies no separate row, use the two other families and never self-review. The job ID, optional --kind, job.json kind and critical flag determine the tier. Client/SRM, Joint Vigor, VSL, upsell, web and paid ads are critical. Use --tier critical for Dan's flags. An explicit --tier overrides inference. --skip-opus-if-short drops routine Opus only. --only opus,fable,astra,neon is for comparisons and cannot clear production. Claude sessions run sequentially, alongside the two audiovisual reviewers.

**December 12–17, 2026 Claude budget exception:** New Codex organic LFC/SFC reviews use Astra and Neon (including extracted Shorts). Identify the real organic job code or kind, and use the normal production command, not `--only`. All sales and client routes stay unchanged. The normal pair resumes at the Thursday 10 a.m. Central reset (16:00 UTC); a valid review started before that time stays valid for the same export.

Review files live in JOB/roundN/xreview. Each run archives prior reports and responses there under history. Inspect merged.md and each cited report. Exit 0 means clean, 1 means findings or a preflight error, and 2 means incomplete review or invalid command arguments. Never treat absent evidence as clearance. Any replacement export needs a new hash-bound review. To answer a finding on unchanged bytes, write answers.json alongside merged.json with the SHA-256 of merged.json and one specific response per finding. Preserve any stricter client requirements. Run check before opening a review page for Dan.

```json
{"merged_sha256":"<hash of merged.json>","answers":{"F1":"<specific evidence resolving this finding>"}}
```

Astra uses ChatGPT at default service tier. Neon uses official agy on the main Google subscription. Opus and Fable use Claude Max. All run at High. No metered provider. No audible playback. The local agy.lock also checks existing CLI processes. A warning stops the local run and triggers a paired-Mac stop request. Immediately tell Dan and confirm both Macs stopped, particularly if the peer was offline. Do not retry or clear agy.STOP while unresolved.

Run `python3 .claude/skills/_shared/xreview/test_xreview.py` for offline tests. See [verified methods and timings](RESULTS.md).

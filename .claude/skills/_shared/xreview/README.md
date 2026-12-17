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

Use Docs/rules/claude-review-budget.md and the production xreview route for all video checks, including client work, comparisons, revisions and retries. This supersedes all older model lists and automatic Claude agent instructions.

Pass the real project type via job.json or --kind. An ordinary upsell is distinct from an upsell test. Production automatically selects the current reviewers. Run the same command after an incomplete attempt. Matching evidence is retained. For an original saved packet use --frozen PATH with its adjacent packet_hashes.json. Comparisons via --only have separate folders and cannot clear production. Follow [the current subscription rule](../../../../Docs/rules/claude-review-budget.md). Use --fable on run and check to select Fable in any production video review. The queue accepts a boolean fable setting on the job. Use --only fable for a separate comparison. The launcher checks the included account and Fable limits plus Usage Credits off at launch. If a limit is exhausted, retry only the missing review after the verified reset.

Review files live in JOB/roundN/xreview. Each run archives prior reports and responses there under history. Inspect merged.md and each cited report. Exit 0 means clean, 1 means findings or a preflight error, and 2 means incomplete review or invalid command arguments. Never treat absent evidence as clearance. Any replacement export needs a new hash-bound review. To answer a finding on unchanged bytes, write answers.json alongside merged.json with the SHA-256 of merged.json and one specific response per finding. Preserve any stricter client requirements. Run check before opening a review page for Dan.

```json
{"merged_sha256":"<hash of merged.json>","answers":{"F1":"<specific evidence resolving this finding>"}}
```

Astra uses ChatGPT at default service tier. Neon uses official agy on the main Google subscription. Use the provider selected by the current review policy. All run at High. No metered provider. No audible playback. The local agy.lock also checks existing CLI processes. Google warnings are informational. Keep edits running on both Macs. A failed or incomplete review remains pending. Preserve explicit manual stops. See the [Google AI subscription rule](../../../../Docs/rules/ai-generation.md).

Run `python3 -B -m unittest discover -s .claude/skills/_shared/xreview` for offline tests. See [verified methods and timings](RESULTS.md).

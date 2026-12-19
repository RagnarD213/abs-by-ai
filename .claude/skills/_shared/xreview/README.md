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

Use the standard command without forcing a model. Follow [the December 18 Fable pause](../../../../Docs/rules/claude-review-budget.md). Keep the assigned Astra and Neon playback checks. Continue existing Opus and private viewing-only assignments. No Fable launch or wait, including on either main VSL. No substitution. Only a new explicit owner request for the exact review can reopen it. Use EDIT_REVIEW_JOB for nested folders. Keep --kind for checks and tier. Neither --kind, --title, --fable, --only nor the queue fable flag can authorize a different reviewer. Explicit Fable comparisons stop before launch. Old production Fable flags have no effect. Comparisons cannot clear production.

The original shoot and registration categories are in review_categories.py. For new jobs record review_category (vsl, upsell, long-ad, short-ad or content) on the authoritative queue row. The general Short-form ads queue group includes long ads. Missing or conflicting metadata leaves Claude pending. Verify Dan's direct decision before recording a scoped exception in OVERRIDES. Include the authenticated owner message ID, model and any round or export limits. Mirror that reviewed update through the normal two-Mac release. Never derive exceptions from flags, task text or editor model.

Keep the original inputs and resume only missing checks. For a saved packet use --frozen PATH and its packet_hashes.json. The launcher checks direct subscription access, applicable included limits and paid Usage Credits off at launch. If unavailable, leave the pass pending until verified. No provider fallback or automatic rerun.

Review files live in JOB/roundN/xreview. Each run archives prior reports and responses there under history. Inspect merged.md and each cited report. Exit 0 means clean, 1 means findings or a preflight error, and 2 means incomplete review or invalid command arguments. Never treat absent evidence as clearance. Any replacement export needs a new hash-bound review. To answer a finding on unchanged bytes, write answers.json alongside merged.json with the SHA-256 of merged.json and one specific response per finding. Preserve any stricter client requirements. Run check before opening a review page for Dan.

```json
{"merged_sha256":"<hash of merged.json>","answers":{"F1":"<specific evidence resolving this finding>"}}
```

Astra uses ChatGPT at default service tier. Neon uses official agy on the main Google subscription. Use the provider selected by the current review policy. All run at High. No metered provider. No audible playback. The local agy.lock also checks existing CLI processes. Google warnings are informational. Keep edits running on both Macs. A failed or incomplete review remains pending. Preserve explicit manual stops. See the [Google AI subscription rule](../../../../Docs/rules/ai-generation.md).

Run `python3 -B -m unittest discover -s .claude/skills/_shared/xreview` for offline tests. See [verified methods and timings](RESULTS.md).

## Consecutive-frame texture sheets (2026-12-19)

Every packet now holds pairs of sheets that show shimmer, such as hair or beard that sparkles. texture-NN-frames.png is six consecutive native frames. texture-NN-change.png shows what changed between them with motion removed, brightened eight times. texture.json maps each pair to its time. All reviewers are told to open them and to report shimmer on an AI-generated person as a blocker. The film's own least steady face shots are always included, so an undeclared AI clip still surfaces, along with its calmest one for comparison.

A passed delivery gate beside the video supplies the AI people automatically. For changed shots, or a film without a gate stamp, add `--segments FILE`, a JSON list such as `[[12.5, 16.0], {"beat": [30, 34], "rect": [x, y, width, height]}]` or the delivery plan. Asking for new ranges reopens a finished review; the same ranges never cost a second one. Only times and rectangles are read, so no editor note reaches a reviewer. The packet changed, so a partly finished review started before this date repeats its earlier passes once.

## Optional full-rate frame details

For a blind review that requires native close-ups, set XREVIEW_NATIVE_WINDOWS=1 and XREVIEW_NATIVE_DETAILS to JSON containing exactly the film's sha256 and a regions array. Each region is an array of six integers in this order, first frame, exclusive end, left, top, width and height. Count from zero. Use even coordinates and dimensions. Use a constant frame rate. Match the hash of the exact file under review. No extra text, file paths or external images are accepted.

The packet keeps the complete film, native viewing windows, standard sheets and audio report. Every selected frame appears unscaled on a lossless sheet. details.json identifies each region and maps consecutive cells to frame, time and pixel hash. Ask the frame reviewer to inspect this index and all native sheets in the approved scope. These sheets cannot clear any watch or listening requirement. Leave the option unset for ordinary reviews.

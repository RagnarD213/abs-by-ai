# Private footage and asset search

For CONTENT and AD, Claude, Codex, Antigravity and other editors. Applies to intake, revisions, resumes, all crops and formats, demos and client jobs. Keep all existing approvals, direction, edit limits, review and archiving checks. New assets remain unavailable until reviewed. The search is a lead, never permission.

The installed programs live in the owner's private library directory. Only the M2 reads the authoritative catalog and archive. The M6 uses a verified copy. Never write private data here, in a web project or into a shared Drive folder. No server, publishing or paid service is required. Use Python 3.9+.

## Editor workflow

Run from the job work folder. Intake runs through editcap or the queue. If working outside those routes, call intake on entry. For client work use the registered client job code. Do not query another collection. If the scope is unavailable, stop sourcing and report it.

    L="$HOME/.absbyai-library/live"
    python3 "$L/workflow.py" intake JOB --title "specific source or title"
    python3 "$L/library.py" "action or equipment" --mode action
    python3 "$L/library.py" '"exact spoken phrase"' --mode speech

Create ASSET_PLAN.json with the actual needs as part of planning. Run plan on every change. Read the results, inspect the original ranges, choose a pick or record the specific pass_reason or dan_direction for each key. Plan again with the decisions. Use the exact generation shot ID as the need key. Run source before opening stock, downloading, commissioning or generating. Omitted needs require omit true and a reason. A source-only project uses an empty needs list and a specific no_inserts reason. Example shape with fictional values:

    {"job":"DS-777","round":1,"version":"v1","source":"studio introduction","variant":"main",
     "needs":[{"key":"a","at":3,"type":"footage","query":"rope pull","pick":"B0001"}]}

    python3 "$L/workflow.py" plan .
    python3 "$L/workflow.py" source . --need a

Use the second command only when seeking new material. Check Dan's real footage first, then existing generated choices, then stock, subject to the brief. Inspect the selected interval for correct motion, resets, teaching intent, grade, framing and repetition. For demos use type demo, the intended teaching use and the matching pickup text when no real material exists. No checkbox replaces motion review. Broken search, offline sources or missing permissions do not count as misses. Continue independent work.

Export ASSET_EDL.json from the actual timeline. Bind the final export hash before delivery. Supply in/out in seconds relative to the selected file, at on the output timeline, first_frame and last_frame in original coordinates for frame-limited clips, and rep_in, rep_out and motion_evidence for exercises. An example structure is below.

    {"job":"DS-777","round":1,"plan_version":"v1","source":"studio introduction",
     "video_sha256":"actual digest","uses":[{"key":"a","id":"B0001","at":3,"type":"footage",
     "path":"actual candidate path","in":1,"out":2,"inspection":"specific findings for that interval"}]}

    python3 "$L/workflow.py" check .
    python3 "$L/workflow.py" delivery . --sha ACTUAL_DIGEST
    python3 "$L/workflow.py" finalize JOB --sha APPROVED_DIGEST

The shared gate runs delivery. Finalize only after approval of those exact bytes. Use a separate variant for each export. Preserve the normal approval registry. If hand-editing a plan or using a custom renderer, reconcile every source and insertion with the actual timeline. No automatic verification of an arbitrary renderer or browser download is possible from a separate JSON file alone.

## Recovery

Use events.py sync to retry durable changes or full for the configured bounded intake directories. This does no media analysis. See coverage.md, gaps.json, failure.json and mirror-gap.json in the private directory. Never publish the index, transcripts, client evidence, receipts, paths, or signing keys. Preserve the last good copy and the original registration system. Revert code and restore the corresponding private programs together. Do not promote a queue release without its normal checks.

# Make the overnight editing system stable

**Executed November 30, 2026. Infrastructure stability checks passed on both Macs. Unattended video pilot not run.**

[Installation and verification receipt](../Docs/OVERNIGHT_SYSTEM_STABILITY_20261130.md). The M2 background file checks passed on fresh requests. The earlier timeout could not be reproduced, and any recurrence now identifies the folder and operation. The existing production holds and approvals remain in place. The instructions below preserve the original scope.

Recommended: **Codex GPT-6.2 Sol, High reasoning, Standard speed**. The local Codex model catalog was checked November 30 and lists this model and High effort. Recheck the newest available Sol when starting; follow Dan's current model rule. One implementation owner, on M6 with M2 access through `ssh m2`. Existing video editors keep their ownership.

## Requested outcome and scope

Dan asked for item 1 of the overnight improvement plan: **make the overnight system stable**. Once he starts this handoff, implement, test, commit, push and install the scoped fixes on both Macs. Complete routine reversible work without asking him to approve each implementation choice. This handoff is prepared work, not a launched repair session.

Deliver a stable installed queue that is insulated from ongoing edits in the shared project, plus working file access from the actual background services on both Macs. Keep real source verification, capacity limits and truthful reporting. Reuse the existing system and November 18 repairs.

Do not start or schedule the three-video pilot, ten-video night, production canary edit, new video round or new monitoring automation. Job preparation, approval/checker disputes, reorganizing video chats and throughput testing are later steps. Tiny launcher/service canaries needed to verify this repair are in scope; they must not claim or edit real videos.

## Verified starting evidence, November 30

These are read-only observations, not a permanent diagnosis. Refresh them before acting.

- Latest overnight report says **New starts: enabled**, but **New starts blocked: installed source differs from pushed main**, naming `.claude/skills/_shared/editroute/editroute.py` and `resume.py`. This is a release/source consistency failure, not proof the scheduler is disabled.
- M6 saved launchd-context drive probe: `passed: true` for the required folders and mounted Expansion.
- M2 latest saved launchd probe: `passed: false`, `all folders`, **file-access check timed out after 60 s (a drive or share is hung)**. Do not assume this is another missing privacy grant. Determine the exact folder and operation that hangs.
- An older November 20 preflight records passing drive access on both Macs. Old November 18 Full Disk Access instructions therefore cannot be treated as today's diagnosis.
- The report still includes historical R1 questions. Those are not fresh user choices or authorization to restart edits. In particular, current Man Boobs approvals are recorded in `Docs/SL36_REVIEW_DECISIONS_20261130.md`; leave them intact.

Evidence locations on each Mac: `~/.absbyai-batch/morning-report.md`, `drive-probe-launchd.json`, `drive-probe-request.json`, `control.json`, `snapshot.json`, and `~/Library/Logs/absbyai-edit-queue/`. M2 is authoritative for batch manifests/state under `~/.absbyai-batch/`.

## Read first

Current AGENTS.md and CLAUDE.md; `scripts/edit-queue/README.md` (newer named-batch sections supersede legacy September instructions); `Docs/OVERNIGHT_BATCH_IMPLEMENTATION_20261115.md`; `Docs/OVERNIGHT_BATCH_NIGHT1_20261116.md`; `Docs/OVERNIGHT_BATCH_REPAIRS_20261118.md` and its review receipts. Historical handoff: `Handoffs/handoff-20261118-overnight-batch-start-and-permission-fixes.md`.

Inspect current `batch.py`, `batch_runner.py`, `eq_common.py`, `dispatcher.py`, launcher configuration/install scripts, and dependencies in `_shared/editroute`, `editcap`, `renderq`. The existing `fingerprints()` compares runtime files in the mutable project against `origin/main`; trace all call sites before changing that contract.

M6 live repo: `/Users/danrrose/Projects/Claude/Projects/Abs By AI`.
M2 live repo: `/Users/danielrose/Projects/Claude/Projects/Abs By AI`.

## 1. Establish ownership and preserve the running system

Read current editcap/renderq state, service definitions, running workers, source diffs and coordination notes on both Macs. Check for another active owner changing these same scheduler files. Do not duplicate that work or overwrite their changes.

Use a clean `codex/` worktree. Save service arguments, interpreter paths, enabled/paused settings, active claims, relevant release/source checksums and rollback instructions before deployment. Preserve the authoritative ledger, work folders, approval records, other owners' changes and existing PAUSE/group holds. No reset/stash/add-all or bulk cleanup of dirty files.

## 2. Install a stable, versioned runtime

Use a small installed release mechanism instead of running overnight services directly from the mutable shared checkout. Reuse an existing release mechanism if one is already present. Choose a local per-Mac location outside the project; do not put executable work on an SMB share.

Required behavior:

- Each promoted release identifies an exact pushed Git commit and manifest of runtime dependencies. Install to a staging location, verify it, then promote atomically. Both Macs report the same approved release identity, while preserving host-specific configuration.
- Verify installed bytes against that approved release. An unrelated working-tree edit or later unpromoted commit must not stop the installed queue. A missing or modified installed runtime file must still block starts and name the file. Do not delete/ignore the source check, accept arbitrary dirty code, or merely change its expected hash until it passes.
- Trace imports, launcher paths, child commands, runtime instruction files, model/executor configuration and root-path assumptions. Copying only `batch.py` while imports still resolve into mutable code does not establish isolation.
- **Separate program code from current job data.** Keep reading/writing the existing live ledger, current job briefs/approvals, queue settings, work folders and review destinations. A frozen checkout must not create a second `jobs.json` or ledger, resurrect old approvals, or render against stale instructions. Make code/data roots explicit where needed.
- New starts use the promoted release. Running workers keep the release they started with through all child commands; retain old releases while in use. No updating dependencies underneath an active worker.
- Provide a short explicit update/rollback procedure. Normal code development continues in worktrees; promotion, not each project edit, changes the installed overnight runtime.

## 3. Diagnose and fix the M2 background file timeout

Run the existing probe through the actual launchd service and exact interpreter it uses, with a fresh request id. Successful SSH/chat-shell access is not background-service proof.

Record progress and bounded results per folder and operation: mount/path resolution, create, write, rename and cleanup. A timeout must identify its last folder/operation instead of only saying `all folders`. Preserve existing required-versus-optional folder policy and reject stale, cached, incomplete or incorrectly resolved probe results.

Identify whether the cause is a hung drive/share, wrong path, overlapping probe, interpreter/service mismatch, permissions or something else. Apply the narrow fix supported by the evidence. Do not blindly repeat a Full Disk Access grant, hide a required drive, disable the probe or substitute SSH-driven ticks for the real service.

Use only the probe's own files; no deleting media or other jobs' files, force-unmounting active drives, changing reserve thresholds or rebooting during live work. If an actual manual OS permission step is unavoidable, finish independent work first and give Dan the exact app/interpreter/folder and observed error. Do not ask for a grant based solely on the old handoff.

Repeat fresh launchd checks on both Macs after installation and observe the normal periodic service path as well. No overlapping probe runs or stale-success reuse.

## 4. Verify and deploy without starting production

Use relevant existing tests and add focused regressions for changed behavior. Test faults only in isolated fixtures, not by killing live editors or modifying the real installed release for a demonstration.

Verify:

1. Both installed releases match their manifests. Unrelated edits in a disposable project do not block them; tampering with a fixture installed runtime does block and names the changed file.
2. Services use the intended installed entry points and exact interpreters. Fresh background access passes for every required folder on each Mac, with resolved paths and operation results. Hung-path fixtures time out with useful detail and clean only their own files.
3. Every editor/reviewer route enabled for this queue can launch a tiny real one-turn canary through the actual background launcher and return its reply. Sign-in status or an SSH-only invocation is insufficient. Use existing canary facilities and record model, release, role, host, PID and exit status; no video editing or paid APIs.
4. Existing claims, admission limits, allowance backoff, stop controls, ownership, exact-file quality checks and truthful outcomes still work. Release promotion/rollback leaves live work untouched and cannot launch a disabled/held production job.
5. A fresh preflight and report no longer show these source/drive blockers. Any remaining capacity, storage or account issue is reported honestly. A passing preflight does not prove an overnight production run.

Switch services only in a way that preserves running worker groups. If a service must drain before its definition can safely change, wait for that service to become idle; never terminate an edit to meet this handoff. Do not enable new batches, resume the general backlog, remove holds, change schedules or override Dan's pauses. Preserve prior control settings after synthetic verification.

## Deliver and stop

Commit/push only owned changes, verify installed release hashes on both Macs, and save `Docs/OVERNIGHT_SYSTEM_STABILITY_20261130.md` with the actual cause/fix, version/paths, background-probe and launcher-canary evidence, tests, untouched active jobs/settings, rollback procedure and remaining blockers.

Report one of these states plainly:

- **Infrastructure stability checks passed; unattended video pilot not run.** All checks above have actual evidence.
- **Partly repaired or blocked**, naming the specific failed check, owner and next action. Never say the overnight system is proven merely because code/tests/preflight pass.

Update this handoff and its OPEN index entry. Give Dan the next recommended pilot as a separate proposal only. Do not launch it or create a new chat yourself.

No `agy`, Gemini CLI, `gemini.sh`, consumer Google OAuth bridge/proxy/wrapper, paid Gemini API or Vertex, directly or indirectly. No Antigravity launch. Codex/Claude subscription routes only. Any media checks remain silent and follow the normal paused, sound-ready handoff.

## Starter prompt

Make the overnight editing system stable. Read `Handoffs/handoff-20261130-overnight-system-stability.md` and execute item 1 only: fix the queue release mismatch, isolate its installed runtime from shared project edits, diagnose the M2 background drive-access timeout, and verify/install the fixes on both Macs. Preserve live edits, existing approvals, holds and queue limits. Use the existing system and produce actual background-service proof. Do not start any production batch or overnight pilot. Report what is verified and what remains unproven.

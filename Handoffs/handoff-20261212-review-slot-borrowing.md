# CONTENT and AD editing infrastructure | Share edit slots during AI review

December 12, 2026. Codex on M6, GPT-6.3 Astra, High. Dan starts this build in a fresh chat. This is scheduler and local Edit Desk work. No production edit, new round or reviewer should be started to test it.

## Outcome

Build, install and verify the change on **both Macs**. Keep **one edit slot on M6 and two on M2**. While an edit is waiting for independent AI review or the editor is evaluating feedback, let another already authorized, waiting edit on that Mac use the open slot. The original editor can read findings and plan fixes immediately. When it needs production again it gets first use of the next safe opening, without rejoining the ordinary line. The other edit keeps its completed work. Dan also asked, “Also modify the edit dash to accurately describe what's happening when a video releases its spot during review”.

Treat the scheduler and dashboard as one delivery. Dan starts every next video round himself. Continue only work he has already started in the same round and original chat. Never launch a new editor, handoff, next round, or unattended backlog to fill a vacancy. Preserve existing approval boundaries, priorities, holds, required reviews and silent checks. No changes to video content, marketing, publishing or paid services.

## Evidence and first action

On Dec 12 Central, M6 WV-08 (All American Greens VSL) held the sole edit slot while WV-11 (All American Greens Upsell 3) waited from 11:04:41. The 11:30:08 to 11:56:05 Neon review and corrections period had 19m 23s with zero logged render steps and no heavy step. The four-second sheet extraction starting at 11:56:08 explains the brief “Render slot held” on the desk. Treat these as a historical test case. Do not modify those jobs. A CPU snapshot or ETA is insufficient to decide a release.

Start by reading AGENTS.md, AI_COORDINATION.md, the applicable rules and the existing implementations. Check Git and live versions on both Macs. Preserve concurrent edits, especially the already modified dashboard sources. Trace one interactive and one queued round from acquisition through independent review, correction and handoff to Dan. Reproduce the blocked example in isolated fixtures before changing admission. The temporary values in editroute/hosts.json supersede older 2/3 descriptions for this build.

M6 project is `/Users/danrrose/Projects/Claude/Projects/Abs By AI`. M2 via `ssh m2` is `/Users/danielrose/Projects/Claude/Projects/Abs By AI`. Verify again at build time.

## Scheduling behavior

1. Distinguish whole-edit permission from individual render steps. Signal review start explicitly for Neon, Astra, Opus, Fable and applicable independent reviews across interactive and queue paths. Track the host, job, round, owner, attempt and exact candidate, including parallel reviews and retries. Keep the same editor, files, queue claim, review checks and heartbeat. No false delivery, stall, notification or “with Dan” state on an internal review.
2. Finish any already-running production step safely. Once clear, release only that edit's production capacity. During review, allow feedback analysis and necessary lightweight review checks through the existing resource limits. A helper must remain visible without reclaiming a whole edit slot. Prevent detached work, live tickets, nested wrappers, heartbeat or dashboard reconciliation from double-counting or accidentally reactivating it. Require reacquisition for corrections that need production, including rendering or generation.
3. Offer the vacancy to the next eligible already-started waiting round under existing order and machine ownership. Record who lent and who borrowed it. Respect CPU, memory, drive, user-presence and explicit reservations. No double allocation or chains of duplicate promises if another edit enters review. Waiting for Dan or a client continues to release capacity under existing rules, with no internal-review priority carried into a future round.
4. When review results arrive, allow immediate analysis. Reserve priority for the original when production is needed. If capacity is free, resume it immediately. Otherwise block the borrower's next production step, let its current safe unit finish, save the checkpoint and return capacity before ordinary work. Use any free slot on the same Mac first. On M2 leave the unrelated second edit alone. If no correction or further production is needed, clear the return claim and let the borrower continue. Preserve the paused edit's place and resume it at the next eligible opening. Handle simultaneous returns deterministically without starving other work or overriding Dan's explicit priorities.
5. **Target at most 120 seconds from requesting production back to real resumption wherever practical.** Count queue polling, handback, and actual first work. Make long borrowed renders resumable in short, verified chunks, allowing time for overhead. Checkpoint and reuse finished pieces. Verify joins, frame count, timestamps, audio sync, continuity, captions and final quality against uninterrupted output. For indivisible work that could block a timely return, prefer other bounded steps or defer that work until a normal slot opens. If a running step overruns, let it reach safety, show why, and record the delay. Never kill or blindly suspend processes, discard progress, bypass limits or promise a guaranteed two minutes.
6. Use durable, atomic, repeatable transitions. Handle late and duplicate signals, clean reviews, failures, timeouts, stale owners, restart, lost connectivity, cancellation, expired loans and unclaimed returns. Preserve completed work and reconcile with real running processes before granting capacity. Keep old workers safe during rollout. Neither a stale estimate nor a dead reviewer can grant clearance or create a permanent reservation.

## Edit Desk is required

Update the read-only desk at http://127.0.0.1:8976/ including per-Mac cards, shared waiting list, slot bars, ETA details and machine details. Use live scheduler state. Show each video once per relevant list, with the title of its counterpart where useful. Example wording for the M6 case follows.

| Actual state | What Dan should see |
|---|---|
| Review underway, slot free | Greens VSL · In AI review with Neon · Edit slot released. M6 shows 0/1 in use. |
| Another video takes it | Greens VSL · In AI review · Upsell 3 is using its slot. Upsell 3 · Using the Greens VSL slot temporarily. M6 shows 1/1. |
| Feedback being evaluated | Greens VSL · Checking review feedback · Edit slot released. |
| Corrections ready, borrower finishing | Greens VSL · Next to resume · Waiting for Upsell 3 to finish its current step. Upsell 3 · Finishing this step, then pausing. Show elapsed wait and any overrun. |
| Capacity returned | Greens VSL · Resumed for corrections. Upsell 3 · Paused with progress saved · Waiting to resume. |
| Clean review, no further production | Remove the temporary relationship. Show the actual next stage and keep the other video working. |
| Dan's approval needed | Show the ordinary owner review state only after the actual handoff. |

Keep actual render steps and resource usage separate from whole-edit occupancy. A thumbnail extraction can appear as a brief review check. Show a reviewer only when confirmed. Never invent an ETA or let an old “waiting” label override a resumed job. Show last verified information and timestamp, mark stale or conflicting data clearly and withhold unverified claims. The screenshot also showed “Last full reading: never”, scheduler version and feature warnings. Check installed source digests and compatibility on both Macs, correct real mismatches and preserve genuine warnings. Do not suppress verification to make the page look healthy.

## Where to inspect

- Under `.claude/skills/_shared/` inspect `editcap/editcap.py` (occupancy, settle, acquire, wait and release), `editroute/` (hosts, priority, resume and routing), `renderq/renderq.py` (admission, fairness, nested steps and history), `xreview/xreview.py`, `xreview/queue_review.py`, delivery hooks, `eta/` and `stallwatch/`. Existing render-step borrowing and urgent flags alone do not implement whole-edit return.
- Inspect `scripts/edit-queue/`, `scripts/edit-watch/` and `scripts/edit-dashboard/` including observe.py, desk_records.py, server.py, app.js, policy.json, tests and install.py. Check the pinned runtime under `~/.absbyai-edit-runtime/`, installed observers and desk under `~/.local/share/abs-edit-dashboard/`. Verify which copies actually run. Use the supported install and release paths.
- Inspect each Mac's `/tmp/absbyai-editcap/registry.json`, `/tmp/absbyai-renderq/`, `~/.absbyai-eta/` and `~/.absbyai-edit-watch/` read-only for evidence. Use separate test state and ports. Keep private review content and blind reviewer evidence out of the desk.

## Prove it works

- Run existing scheduler, routing, review, watcher and dashboard suites plus new deterministic tests covering every transition above on both host configurations. Test interactive and batch paths, repeated review cycles, stale old workers, concurrent claims, an empty queue, slow steps, restart during handback and conflicting data. Use synthetic media and simulated reviewers, no real production jobs or paid calls.
- Exercise a timed local example on each Mac. Demonstrate useful borrowed work, a return during a long render, first resumed work, saved borrower progress and eventual completion without duplicate steps. Confirm counts never exceed 1 and 2, no unrelated M2 interruption and no duplicate editor. Measure actual delays and report any over 120 seconds with reasons.
- Verify both cards and the shared queue visually through all states with isolated fixtures on desktop and phone widths. Install the compatible versions and verify the live desk against both Macs, including current versions, counts and existing work. Keep the desk observational. No changes to live jobs for demonstration.
- Roll out reversibly, preserving in-flight edits and tracking old-version workers. Provide and test a disable path that drains current work safely and restores previous scheduling. Follow project delivery rules for scoped commits, sync, installation and verification. Update operating instructions so editors use the actual review and return hooks. Remove only this OPEN entry when executed.
- Report what is installed and enabled, observed handback times, useful borrowed time, outstanding limitations, rollback and the [Edit Desk](http://127.0.0.1:8976/). Distinguish simulated tests from live observations. Dan should need no routine setup.

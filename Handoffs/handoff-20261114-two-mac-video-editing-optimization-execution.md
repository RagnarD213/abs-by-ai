# Implement the approved two-Mac video editing plan

**Ready to start.** On November 14, 2026 Dan said “Okay I approve the revised plan.” He then requested a skill named `$priority-edit` in GPT/Codex and `/priority-edit` in Claude. One Codex infrastructure chat on the M6 owns implementation on both Macs. Recommended model is GPT-6.1 Sol, high effort. The [approved plan](../Docs/TWO_MAC_VIDEO_EDITING_OPTIMIZATION_PLAN_20261114.md) holds the operating rules, limits, rollout order and acceptance tests. The earlier planning handoff is historical.

**First action.** From the existing Abs By AI project on M6, read the plan and shared video rules. Capture the live owners, queues, installed and checkout hashes, free space and archive state on M6 and via `ssh m2`. The assessment is a November 14 snapshot. Check who owns the DS-107 router files before changing them. Keep that job with its editor and proceed with independent phases while its files are in use. Use isolated worktrees and scratch registries. M6 checkout is `/Users/danrrose/Projects/Claude/Projects/Abs By AI`. M2 checkout is `/Users/danielrose/Projects/Claude/Projects/Abs By AI`.

**What already exists.** Both Macs have a [shared priority skill](../.claude/skills/priority-edit/SKILL.md) in the project’s Claude skills folder. Each local Codex skills directory links to its own project copy. The installed queue can prioritize newly submitted render steps within their lane. Whole-edit priority and a dedicated M6 reservation still require implementation. The handoff author installed the skill instructions without submitting a production job.

**How Dan will use it**

| Dan’s request in either client | Required behavior |
|---|---|
| “This edit is a priority” | Carry priority through host selection, whole-edit admission and individual render steps. Give the edit the next eligible turn under the approved fairness rule. Other work can use available capacity. |
| “Give this edit the M6 until the checked preview is ready” | Reserve M6 editing time for that job. Let running steps reach a safe checkpoint, park the affected edits with their progress and original owners, and yield a whole-edit slot if needed. Start eligible priority work as soon as it fits. M2 continues its own work. Release automatically at the milestone, when awaiting Dan, on cancellation or on expiry. Restore the parked edits’ places and verify they can continue. |

Use the existing router and queues as the common authority for both clients. Update the shared skill with actual supported commands after rollout. Test both invocations in fresh Codex and Claude sessions against isolated state. Exercise ordinary priority and a third job requesting a busy M6, the case where two edits already own both slots. Verify release, owner crash, resumption and independent M2 progress. No production film was designated urgent in this handoff.

**Remaining work in order**

1. Record baseline wait, time to first checked preview and time to checked delivery. Fix the contact-sheet builder holding a slot for only milliseconds while its child runs for minutes. Fix the missing scheduler version in published slot records.
2. Protect archives and test restoration. The installed archiver on M2 was newer than its checkout. Check the actual Seagate mount, destination contents, index, review references, restored links and hashes before relying on source removal. Use disposable fixtures.
3. Implement both priority modes, bounded use of spare cores by short tasks, fair turns for competing jobs, storage checks and the M6 presence rule. Keep two whole edits on M6 and three on M2. Preserve M6’s six-core allowance while Dan is present and ten after 30 minutes idle, and M2’s eight-core allowance.
4. Prove original-chat resume, waiting-job wake-up, mirrored media, delivery and rollback. Run the approved paired tests on quiet machines. The earlier of 18 scratch runs or 90 aggregate machine-minutes ends the benchmark. Preserve active work, house quality checks and blind identities.
5. Repair executable discovery and test launcher behavior with fake jobs while the M2 dispatcher stays paused. Starting an unattended production job requires separate approval. Roll out at quiet boundaries one Mac at a time. Report what actually shipped and passed on each, measured timings and any remaining evidence gaps.

**Completion evidence.** Deliver the two working invocation examples with their actual results, per-host versions and tests, restore proof, measured effects on preview delay and M6 responsiveness, and the dispatcher’s paused state. Distinguish installation from verified behavior. If a real-film outcome depends on its editor or Dan’s review, identify the pending milestone.

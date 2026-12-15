# CONTENT and AD editing infrastructure | Faster green-screen edits on both Macs

December 15, 2026 · Codex on M6 · GPT-6.3 Astra · Max effort · Standard speed

**Status at handoff** — Dan requested the implementation package. Investigation and planning are complete. No changes to the running editors, queue, storage or approvals have been made for this package. Dan starts this work himself. One implementation owner handles all four phases in order in the same task, with no new session required between phases.

Dan's exact decision

> Okay let's implement your plan as recommended for everything except the options that require spending money. Give me a handoff document or a series of handoff documents, as you think is best, to implement the full plan, and recommend the model and effort level. Give me the starter prompt in chat

## Start here

Start now on the M6 in Codex with GPT-6.3 Astra, Max effort. Read and implement all four phases of "/Users/danrrose/Projects/Claude/Projects/Abs By AI/Handoffs/20261215-edit-speed/START.md" in order. Use both existing Macs and spend $0. Keep active edits, quality checks and approvals intact. I start all new video rounds myself. Verify the improvements on both Macs and report measured results.

Build, install and verify the free changes. Use the linked specifications as one continuous assignment. Start with a read-only snapshot and an isolated replay of the 13.7-second graphic below. Continue through deployment, tests and a results report. Keep a single progress record across phases with baseline, changes, tested versions, enabled features by Mac, rollback, unresolved items and exact resume point. Continue independent work through any blocked item. If context requires another session, save progress and give Dan one continuation prompt. Never start another task yourself.

| Order | Work and original plan numbers | Required outcome |
|---|---|---|
| 1 | [Queue, overnight work and capacity](01-queue.md) · 1, 5, 10 | Short tasks finish faster while longer jobs progress. Both Macs can help one authorized round. |
| 2 | [Chroma key and creative editing](02-key.md) · 2, 4 | Accelerate the approved key. Start final processing as soon as visible footage is known, alongside creative work. |
| 3 | [Reusable production, revisions and checks](03-production.md) · 6, 7, 8, 9 | Reuse technical setup by shoot, rebuild changed sections and remove duplicate processing. |
| 4 | [Seagate storage and final verification](04-archive.md) · 3 and overall acceptance | Index existing transparent footage first, store missing reusable material inexpensively and demonstrate reuse. |

**Budget is $0 in new spending**, overriding the usual generation allowance. Existing equipment, local tools and included subscriptions only. No paid credits, metered APIs, paid cloud, purchases, hiring or upgrades. No new promotional signups or billing changes. Entirely exclude the paid options. Do as much as possible with isolated local tests. No marketing writing, client outreach, publishing, production ad creation or changes to approved masters.

## Before touching a live system

- M6 project `/Users/danrrose/Projects/Claude/Projects/Abs By AI`. M2 via `ssh m2`, project `/Users/danielrose/Projects/Claude/Projects/Abs By AI`. Verified on December 15. Recheck real paths, owners, active reservations, pauses, local changes and deployed versions on both. Check Git and read `AI_COORDINATION.md` at entry and close. Both checkouts had concurrent edits. Preserve unrelated work and newer local rules. Use project Git delivery procedures, including the main folder safe-push rule. Never blanket sync the two trees.
- Read current AGENTS.md, Docs/rules/{handoffs-and-models,video-editing,ai-generation,client-work,claude-review-budget,code-and-deploy}.md, the complete .claude/skills/_shared/VIDEO-RULES.md, PRE-RENDER-APPROVAL.md there and the applicable production instructions. Read ~/.codex/notes/standing-task-authorizations.md before any audiovisual tests. Use current dated instructions, including Dan's newer manual starts. Paths below prefixed with `shared/` mean `.claude/skills/_shared/`.
- Keep Dan's existing priority and admission decisions, active edits, owner chats, pins, review links, exact selections and approvals. Never start a production edit, next round, background editor, dispatcher, reviewer for testing or paused task. No new handoffs launched. Extend only already-authorized work within its approved scope. No skipping client picks or full-render holds. No changes to live jobs to collect benchmark data.
- Use isolated fixtures, temporary queue directories and copies of cleared excerpts. Keep client data private. Simulations must not contact real workers, take production claims or wake a dispatcher. Queue actual media processing under the existing controls on each Mac, even benchmarks. Use the normal route and edit capacity for any authorized production work. No bypass flags. Preserve all required independent audiovisual review, final exact-file checks, and silent operation. Pause and verify before restoring owner sound. Never change system volume.
- Maintain correct AD and CONTENT routing, including Shorts only from long-form content and the prescribed ad versions for eligible ads. This assignment changes shared tools. It does not authorize any individual deliverable.

## Measured starting points to reproduce

The prior investigation used local render histories, slot registries and per-job logs. Verify current state. Use the 24 hours ending December 15 at 9 AM Central as the historical comparison, with steps starting and finishing in that window. Filter heavy steps by labels matching key, matte, stage1 or chroma for an approximate key-related total. Keep summed slot time separate from elapsed time and CPU usage.

- M2 Pro recorded 1,329 of 1,819 heavy slot-minutes on key-related steps. 189 heavy steps took under a minute after waiting over two minutes. The corresponding M6 count was 32.
- **All American Greens Upsell 2: Eternal Burn AM/PM** (M2, WV-10) took 65m15s elapsed on ten consecutive graphic parts matching `paint.py part T1`, 410 frames. Processing used 2m05s, aggregate waits 63m08s. Other work ran in those waits. Check actual whole-film completion too.
- From midnight to 4 AM Central, logged allocations averaged 1.1 editing cores on M6 and 7.8 on M2. Idle allocation alone does not prove available memory or permission. M6 later showed memory pressure and about 17 GB of swap in use. Both have 32 GB RAM.
- **All American Greens L04: Gummy Bears vs. Greens Powder** (M6, RA-39) logged about 96 of 254 processing minutes in motion stabilization and 78 in export across 31 completed pieces. See phase 2.
- **Joint Vigor Upsell 1** logged 1,656 light steps. Multiple versions and required checks contributed. Measure actual duplication before changing anything.

Start from `/tmp/absbyai-renderq/{history.jsonl,events.log}`, `/tmp/absbyai-editcap/registry.json`, `~/.absbyai-eta/history.jsonl` and the read-only [Edit Desk](http://127.0.0.1:8976/). Snapshot relevant rows privately before logs rotate. Exclude stale home-directory render logs. If evidence has rotated, use an equivalent controlled fixture and say so.

## Definition of success

Increase checked, review-ready deliveries per week and shorten time from starting an authorized round to its verified review link. Separate waiting on Dan or clients, generation, compute, review and rework. Track approvals separately. Report representative ads, content and client work separately, normalized for visible presenter minutes and revision size. Compare equivalent loads, repeated runs and cold versus warm reuse. Track median and slowest-decile waits, maximum wait, overnight work completed, memory pressure, storage and first-pass quality.

The original goals of roughly 2× faster keying and 1.5–2× overall throughput are hypotheses. Never add overlapping savings or claim gains from simulations as production results. Ship verified improvements independently. Keep any unsafe or slower path disabled, record the failed comparison and pursue other free alternatives. Give Dan a concise measured report with what is live, what remains unproven and any genuine blocker. No routine work for Dan.

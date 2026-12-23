---
name: hub-workflow
description: "Standing process rules, many also in AGENTS.md: batch approval, downloads, handoffs, dashboard pause, task chips, planning"
metadata:
  type: reference
---

# Workflow

Second-level memory index, split out of MEMORY.md on 2026-11-01 so that file loads whole. Same one-line pointers; open the entry before relying on it.

- [Batch approval](batch-approval-once.md): ask once, with count
- [Downloads allowed](downloads-always-allowed.md): never ask to download photos, videos, files (10-21)
- [Drive public](drive-always-public.md): anyone with link
- [Drive backup](drive-backup-capability.md): rclone, quota trap
- [No em dashes](no-em-dashes.md): outward-facing text only; fine in chat/internal
- [No compliance talk](audit-focus-growth-not-compliance.md): unless asked
- [Handoff prompt](handoff-starter-prompt-rule.md): starter + model
- [Handoff rows](handoffs-not-auto-added-to-dashboard.md): only if asked
- [Dashboard](dashboard-paused.md): old /dashboard RETIRED 12-23; only absbyai.com/dash
- [Suggested tasks](suggested-task-plain-language.md): plain title and tldr, tech in prompt
- [Day planning](evening-planning-process.md): /plantheday saves board + calendar at /dash
- [Priority tasks](prioritization-task-naming.md): PRIORITIES - MON D YYYY
- [Meal tasks](daily-meal-tasks.md): one recurring entry each
- [Categorize](categorize-before-editing.md): CONTENT or AD first
- [Gate the harm](gate-the-harm-not-just-the-fix.md): bound a fix's damage
- [Shared fixes](shared-fix-may-not-reach-the-pipeline.md): check forks
- [QC worktree](qc-corpus-worktree-trap.md): needs symlinks
- [Push rejects](github-push-false-failure.md): fetch before retry
- [Session cleanup](claude-session-cleanup-job.md): never by age
- [Video task names](video-task-sidebar-naming.md): edits, setup, V/S/Sh ads, "<Editor> revisions"; title first, never a code alone
- [Contest task names](contest-task-sidebar-naming.md): 12-03: contests only (funnel/label/copy/etc.) rename sidebar chat to `<BRIEF DESCRIPTION> - <MODEL>` in ALL CAPS (e.g. `FUNNEL DESIGN - NEON`); include in every contest handoff starter prompt
- [iPhone Mirroring](iphone-mirroring-control.md): Claude can drive his phone; always authorized, never ask
- [Opus 5.5](opus-5-5-release.md): replaced as default by Opus 5.6 on 2026-12-21, see model-routing-plan
- [Reviews](reviews-on-opus-5-5.md): on Opus 5.5
- [OpenAI plan](openai-dots-and-plan-tier.md): ChatGPT Pro, dots
- [Astra vs Fable](astra-vs-fable-verdict.md): FCPXML bridge
- [Thread cap off](renderq-thread-cap-off-until-keys-capped.md): renderq v3 -threads cap OFF until keys capped
- [Setup encodes](setup-encodes-low-priority.md): nice 20, low priority
- [Edit routing](video-editing-executor-routing.md): Codex first cuts
- [Three roles](three-role-video-pipeline.md): plan, edit, review
- [Sonnet rounds](sonnet-for-assembled-rounds.md): locked plans only
- [Overnight queue](overnight-edit-queue.md): shares 5-h window
- [C1652 bar](codex-ds17-beat-claude-lessons.md): read EDITOR-CARD.md
- [Stepwise edits](codex-stepwise-editing-approach.md): steps, then render
- [Edit cost](video-editing-cost-quality-feedback.md): too costly, 09-14
- [Edit master list](video-editing-master-list.md): 00-MASTER.md
- [Docs bullets](google-docs-nested-bullets.md): nesting from HTML export
- [Review pages retire](review-pages-retire-idle.md): 11-02: idle 3 days → retired so the Mac cannot freeze; `review_retire.py --restore PORT`
- [Two-Mac edit routing](two-mac-edit-routing.md) — M6 2 slots + M2 3 slots; editroute.py pick before editcap acquire
- [Edit Queue ETA](edit-queue-eta.md): 11-18: sessions report steps with eta.py; page shows ETA ranges every 10 min, no AI; never post ETAs in chat unprompted
- [Antigravity memory & improvement loop](antigravity-memory-and-improvement-loop.md): 11-24: Antigravity reads/writes this shared memory via GEMINI.md + .agents/hooks.json (SessionStart loads AGENTS.md overflow + MEMORY.md); do not delete or create a separate silo
- Agency (SRM) work: 11-02: Upwork, outreach, no-calls rule and SRM email memory live in the Social Response Marketing project (`~/Projects/Claude/Projects/Social Response Marketing`)
- [Client ledger gates client work](client-ledger-gates-client-work.md): 11-19: every client instruction itemized in his exact words the turn it arrives; client_ledger.py gate before build, review and any send; never 'approved by client' without his quote
- [Client message lessons](client-message-lessons.md): 11-27 greet by name, recommend with a reason, commit a day; 12-11 sound like Dan typing, no "As promised" or recycled openers, never imply earlier rounds were less careful, pick-vs-note conflicts get bullet alternatives
- [Client messages: review in chat first](client-messages-review-in-chat-first.md): 12-09: paste every client message word for word in chat and wait for Dan's OK before sending; only very routine acknowledgements skip
- [Work drive order](work-drive-order.md): 11-06: internal first, then Extreme, Seagate last; Seagate corrupts copies, checksum always
- [Delegate to Codex until Nov 26](delegate-to-codex-until-nov-26.md): 11-20: Claude usage low; until Thu 11-26 delegate as much as possible to Codex, incl. Claude-owned edits
- [Claude schedules stopped](claude-scheduled-tasks-stopped.md): 11-29: all moved to Gemini/Antigravity; queue top-up and other routines don't run in Claude; don't recreate

- [Startup rules](startup-core-packs.md) Local checks, rule placement, skill descriptions and the one-week watch.
- [Allegations are not facts](allegations-not-fact.md): 10-06/10-08: never mention accusations or cases against public figures
- [Same standard for every side](assessment-symmetry.md): 10-08: one template, swap test, judge results
- [Major decisions](claude-codex-major-decisions.md): independent Claude and Codex plans, then one merged plan
- [Execute his picks](execute-dans-explicit-picks.md): 10-06: build exactly what he names

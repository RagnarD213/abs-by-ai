# Handoff: Victory Dashboard → "Work Session Focus Tasks" workflow

**Date:** 2026-07-23
**Project:** Abs By AI (Victory Dashboard at absbyai.com/dashboard — Dan's personal productivity dashboard, hosted in the same repo/server)
**Business goal this serves:** Profitability indirectly — this is the daily operating system Dan uses to prioritize and execute Abs By AI work. A cleaner focus loop = more shipped tasks per week.

## Objective

Rework the dashboard's "Today's Plan" band into a short-horizon **"Work Session Focus Tasks"** section: only the tasks Dan will work on in the next 1–2 hour block (max 7 open tasks), not everything for the day. Completed tasks stay visible in the section (sense of accomplishment), with new tasks inserted **above** the checked-off ones. Each morning, Claude picks the 3 most important tasks with a one-line "why" for each. Add a sessions-completed-today counter and a stale-task alarm for the backlog columns.

**Origin:** On 2026-07-23 Dan manually tried this workflow — cleared the plan down to a few tasks, knocked them all out within an hour, and loved it ("rather than letting it get cluttered with tasks that never get done"). This build makes that workflow the permanent design.

## Current State (how the dashboard works today)

- **Page:** `dashboard.html` in the **project root** (NOT `public/`) — 2394 lines, single self-contained file. Served by an explicit route at `server.js:131` (`app.get('/dashboard', ...)`). Do not move it into `public/`; the root location is intentional and the explicit route is what makes it reachable (static serving is restricted to `public/` for security).
- **Plan band UI:** `dashboard.html:795–800` (`<section class="plan-band">`, title markup "Today's Plan" at line 797). CSS `.plan-band` / `.plan-item` / etc. at ~lines 254–339.
- **Plan logic:** `dashboard.html` ~lines 1528–1740. Key pieces:
  - `planState = { date, order[], excluded[] }` — persisted to localStorage AND synced to the server via `POST /api/plan`.
  - `buildPlanSeq()` (~line 1594): the plan shows every task with `priority === 'key'` (unless excluded) plus anything dragged in, honoring `order`.
  - `ensurePlanDay()`: plan resets automatically on a new **local** day (order/exclusions cleared). This is what clears yesterday's completed tasks — keep it.
  - Completion is content-keyed: `taskCheckId(listKey, task.text)` — a task checked in the plan shows checked in its column for free. **Renaming a task's text orphans its checked state.**
- **Data files (these ARE the database — GitHub-API persisted, never untrack):**
  - `todos.json` — `{ business: [], health: [], personal: [] }`, each item `{ text, priority }` where priority ∈ `key | high | med | low` (plus optional `recurring` on habit tasks). No timestamps currently.
  - `plan.json` — `{ date, order, excluded }`.
  - Task checks live in a separate GitHub-persisted store (`server.js` ~line 873, `/api/task-checks`).
  - The server reads/writes these via the GitHub contents API (`server.js:706–830`). **A `git push` to main updates live dashboard data, and dashboard interactions create commits — always `git pull --rebase` immediately before pushing** to avoid clobbering checks/edits Dan made in the browser.
- **Server bits:** `GET/POST /api/plan` (`server.js:819–828`), `GET/POST /api/todos` (`server.js:756+`), `normalizeTodos` at `server.js:710` (⚠️ verify it preserves any new fields you add to task objects — if it whitelists fields, `why`/`addedAt` would be silently stripped on save).
- **Morning routine:** scheduled task `abs-by-ai-morning-brief` runs daily at 6:36am — SKILL.md at `/Users/danielrose/.claude/scheduled-tasks/abs-by-ai-morning-brief/SKILL.md` (57 lines). It currently builds the morningbrief page and picks ONE headline key task; today's dashboard key-task setting (commit `3a18b9e`) was done manually in a chat session by editing `todos.json` priorities + `plan.json` and pushing.

## Key Decisions Already Made (do not relitigate)

- **Rename** "Today's Plan" → **"Work Session Focus Tasks"** — the section represents the next 1–2 hour work block, not the whole day.
- **Cap = 7 tasks** (Dan raised it from 3): sometimes a block is several small tasks. Recommended interpretation: the cap applies to **open (unchecked)** tasks — completed ones accumulate below without counting against it. (Flag in the summary if you implement it differently.)
- **Completed tasks stay visible** in the section all day — Dan explicitly wants the accomplishment feel of seeing checked-off items. They clear naturally at the next-day plan reset.
- **New tasks insert ABOVE the checked-off tasks** — both when Dan adds them and when Claude adds them after a completed block. Open tasks on top, done tasks sink below (stable order within each group).
- **Morning 3 with a one-line "why":** each morning Claude sets the 3 most important tasks in the section, each with a short reason line (e.g. "photo shoot is Friday — this blocks it").
- **Picking rules for the morning 3:** (1) highest-leverage money/business task first, (2) whatever unblocks something time-sensitive, (3) one quick win for momentum. Recurring health habits (workout, supplements, shower, salad) stay in the Health column — they're routines, not focus work.
- **Sessions-completed counter:** "⚡ N sessions today" next to the section title. A session completes when the last open focus task is checked off.
- **Stale-task alarm:** backlog tasks untouched 7+ days get flagged so they can be pruned (do / delete / delegate) each morning.
- Refill during the day happens conversationally (Dan says "next session" / brainstorms with Claude, tasks go in above the done ones) — no auto-refill mechanism needed.

## Detailed Plan

1. **Rename + copy.** `dashboard.html:797` title → `Work Session <span class="accent">Focus Tasks</span>` (keep the accent styling). Update the empty-state copy (~line 1613) to match the new concept ("No focus tasks yet — pick what you'll knock out this block…"). Check for any other "Today's Plan" strings (tooltips, comments, the subtitle tagline if it references the old flow).
2. **Open/done ordering + insert-above behavior.** In `renderPlan()`, partition the sequence into open-first, done-below (stable within each group). Ensure every add path (drag-in, key-priority auto-include, and Claude's morning/refill edits via `plan.json` order) lands new items at the **top of the open group**, above all done items. Keep drag-reorder working within the open group.
3. **7-task cap.** Enforce max 7 open tasks in the section: block further drag-ins/adds with a brief inline message ("Focus is full — finish something first"). Done tasks don't count. Also document the cap in the morning-routine instructions (step 7) so Claude respects it when writing `plan.json`.
4. **"Why" line.** Add an optional `why` string on task objects in `todos.json`; render it as a small muted line under the task text in the focus band only (not the columns). ⚠️ First verify `normalizeTodos` (`server.js:710`) and the client's save path round-trip unknown fields — if either strips them, extend them to preserve `why` (and `addedAt` from step 6).
5. **Sessions counter.** Add `sessionsCompleted` (number) + the date to `plan.json`/`planState`. When a check-off leaves zero open tasks in the section (and there was ≥1 open task before), increment and sync. Render "⚡ N session(s) today" in `.plan-band-head`; hide at 0. Resets with the daily plan reset.
6. **Stale-task alarm.** Add `addedAt` (ISO date) to task objects: set on creation in the dashboard add flow; backfill missing timestamps with today's date on first save (one-time migration is fine). In the Money/Health/Personal columns, show a subtle ⏳ badge on non-recurring tasks ≥7 days old. Skip recurring habits.
7. **Update the morning routine** — edit `/Users/danielrose/.claude/scheduled-tasks/abs-by-ai-morning-brief/SKILL.md` (requires running on Dan's Mac, where that file lives). Add a dashboard step: each morning, (a) clear yesterday's `key` priorities in `todos.json`, (b) pick 3 tasks per the picking rules, set `priority: "key"` + a one-line `why` on each, write `plan.json` with the fresh date/order, (c) list any ⏳-stale tasks in the morning brief with a do/delete/delegate prompt for Dan, (d) `git pull --rebase`, commit, push (that's how the live dashboard data updates).
8. **Verify + ship.** Local: open `dashboard.html` via the dev server, test at desktop width — rename, cap at 7, check-off keeps the task visible and sinks it below open ones, new add lands on top, counter increments when the section clears, stale badge shows on an artificially backdated task, no console errors. Then commit (`git pull --rebase` first!), push to main, confirm Railway deploy, and re-verify all of the above on https://absbyai.com/dashboard. Update `AI_COORDINATION.md` per project rules.

## Things to Avoid / Lessons Learned

- **`todos.json` / `plan.json` are live production data**, written by the server via the GitHub API whenever Dan interacts with the dashboard. Never edit-and-push without `git pull --rebase` immediately first; never untrack these files.
- **Don't move `dashboard.html` into `public/`** — root location + explicit route is the working, intentional setup post-security-hardening.
- **Task identity is the text string** (`taskCheckId(list, text)`). Don't "improve" task wording during the build or in morning edits — it silently loses checked state and streaks.
- **The daily reset (`ensurePlanDay`) is a feature** — it's what clears yesterday's completed pile. Don't remove it while implementing "completed tasks stay."
- `normalizeTodos` on the server may strip unrecognized fields — test the `why`/`addedAt` round-trip through an actual save before assuming it works.
- Dan is non-technical: explain the finished result in plain language, and keep the UI self-explanatory (no settings, no modes).

## Relevant Files & Locations

- `dashboard.html` (project root) — all UI + client logic; plan band markup ~795, plan JS ~1528–1740, tag/priority helpers ~1492
- `server.js` — `/dashboard` route :131, todos persistence :706–776, plan persistence :778–828, task checks ~:873, `normalizeTodos` :710
- `todos.json`, `plan.json` (project root) — live data
- `/Users/danielrose/.claude/scheduled-tasks/abs-by-ai-morning-brief/SKILL.md` — morning routine to extend (step 7)
- Live: https://absbyai.com/dashboard (Railway auto-deploys from GitHub `main`)
- `AI_COORDINATION.md` — update per project rules when starting/finishing

## Model & Effort Recommendation

| Scenario | Recommendation |
|---|---|
| **If Claude usage is low right now** | Claude Sonnet 5, standard thinking |
| **If Claude usage is high / approaching a limit** | Codex (current flagship), medium effort |

This is well-specified single-page front-end work plus small server tweaks — routine build territory, no Anthropic-API prompt code, no brand-voice writing. One caveat: **step 7 edits a file on Dan's Mac** (`~/.claude/scheduled-tasks/...`), so run the task in Claude Code locally (or have whichever tool you use do steps 1–6 and finish step 7 in a quick local Claude Code session).

## Starter Prompt for the Next Task

> Read `handoff-20260723-work-session-focus-dashboard.md` in the Abs By AI project root and execute it fully. It reworks the Victory Dashboard's "Today's Plan" band into a "Work Session Focus Tasks" workflow: rename, 7-open-task cap, completed tasks stay visible with new tasks inserted above them, per-task "why" lines, a sessions-completed-today counter, a 7-day stale-task badge on the backlog columns, and an update to the morning-brief scheduled task so Claude sets the 3 morning picks (with why lines) using the picking rules in the doc. All key decisions are already made — do not relitigate them. Start with step 1 (the rename in `dashboard.html:797`), verify each behavior locally, then `git pull --rebase`, commit, push, confirm the Railway deploy, and re-verify live at absbyai.com/dashboard. Remember: `todos.json`/`plan.json` are live production data. Update `AI_COORDINATION.md` when you start and finish, and explain the result in plain, non-technical language.

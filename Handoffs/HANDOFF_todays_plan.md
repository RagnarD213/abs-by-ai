# HANDOFF — "Today's Plan" band + new `key` task status

**Goal:** Add a top-tier `key` task status and a large full-width "Today's Plan" section to the
Victory Dashboard (`absbyai.com/dashboard`). Key tasks auto-populate the plan; the user can drag
other tasks in to interleave lighter work, and drag key tasks out.

Status: **NOT STARTED** — this is a spec/plan handoff. All decisions below are confirmed by Dan.

---

## Confirmed decisions (do not re-litigate)

| Question | Decision |
|---|---|
| Does a task in Today's Plan also stay in its column? | **Mirror** — shows in both its column AND the plan. |
| Where does the section sit? | **Full-width band** directly below the VICTORY DASHBOARD header, above the 3-column grid. |
| Drag a KEY task OUT of the plan? | **Stay Key but excluded** — keeps Key status/label in its column, but is remembered as excluded so it won't auto-return today. |
| Reset cadence? | **Rebuild daily** — each new local day the plan repopulates from current Key tasks; that day's drag-ins/reorders/exclusions clear. |

These reconcile: exclusions + manual arrangement are **per-day**. Within a day they stick; on a new
local date the plan rebuilds fresh from all Key tasks.

Section title text: **"Today's Plan"**. Its text must be visibly larger than every other segment.

---

## How the dashboard works today (context)

Single file: [`dashboard.html`](dashboard.html) (~2073 lines, inline CSS + JS). Backend: [`server.js`](server.js).

- **Layout:** `.header` (VICTORY DASHBOARD) then `.grid` = 3 equal columns (Money / Health / Personal),
  each a full-height scroll column of `.card`s. Grid CSS at `dashboard.html:81` (`grid-template-columns: 1fr 1fr 1fr`, `height: calc(100vh - 89px)`). Header markup at `dashboard.html:693`.
- **Task model:** `todosState = { money, health, personal }`, each an array of `{ text, priority, recurring }`.
  Priorities today are `high | med | low`. State + persistence live around `dashboard.html:1120–1582`.
- **Render:** `renderAllTasks()` → `renderList(listKey, items, el, progressId)` at `dashboard.html:1416`.
  Sort order via `const PRI_ORDER = { high: 0, med: 1, low: 2 }` at `dashboard.html:1402`.
  Tag class/label chosen inline at `dashboard.html:1429–1430`. Target elements in
  `LIST_TARGETS` at `dashboard.html:1403` (`business-todos`, `health-todos`, `personal-todos`).
- **Completion is content-based:** `taskCheckId(listKey, text)` = `` `${listKey}::${text}` `` (`dashboard.html:1385`).
  `isDone(id, recurring)` at `dashboard.html:1147`. **This is why Mirror works for free:** the same task
  checked in the column or in the plan is "done" in both — no extra sync needed.
- **CRUD / forms:** `taskFormHtml` at `dashboard.html:1475` (edit/add priority `<select>`), quick-add
  selects in markup (`dashboard.html:729`, `835`, `1066`), `quickAddTask` at `dashboard.html:1531`,
  `saveTask`/`deleteTask` at `dashboard.html:1510–1528`.
- **Priority tag CSS:** `.tag-high` at `dashboard.html:247` (`.tag-med` / `.tag-low` adjacent).
- **Persistence (GitHub-file backed, survives Railway redeploys):**
  - `saveTodos()` at `dashboard.html:1568` POSTs `{ business, health, personal }` to `/api/todos`.
  - Server: `TODOS_FILE = 'todos.json'`, `loadTodos`/`saveTodosToGitHub` + `GET/POST /api/todos` at
    `server.js:694–756`. **`todos.json` is free-form JSON — no server-side priority validation**, so
    adding `"key"` needs NO server change to the todos path.
  - Task checks: `TASK_CHECKS_FILE = 'task-checks.json'`, `GET/POST /api/task-checks` at
    `server.js:794–886`. Combined fetch `/api/tasks-state` at `server.js:849`.
  - `/api/assign-priority` (`server.js:759`) is Haiku triage for "Claude's choice" quick-add; it returns
    only `high|med|low`. **Leave as-is** — Key is a deliberate manual choice, never AI-assigned.

---

## Implementation steps

### 1. New `key` priority (top of the ladder)
- `dashboard.html:1402` — `PRI_ORDER` → `{ key: 0, high: 1, med: 2, low: 3 }`.
- `dashboard.html:247` area — add `.tag-key` style. Use a distinct, stronger color than High's green
  (High uses `--green`); gold/amber (e.g. `background: rgba(245,166,35,0.18); color: var(--amber/#f5a623)`)
  reads as "above high." Confirm a `--amber`-ish var exists or hardcode.
- `dashboard.html:1429–1430` — extend `tagClass`/`tagLabel` to handle `key` → `tag-key` / `Key`.
- Add `<option value="key">Key</option>` (as the top option) to:
  - the three quick-add selects (`dashboard.html:729`, `835`, `1066`),
  - `taskFormHtml` select (`dashboard.html:1482`).
- Server: no change for todos. (Optional: none needed.)

### 2. "Today's Plan" full-width band
- Insert a new block **between `.header` (ends `dashboard.html:702`) and `.grid` (`dashboard.html:704`)**.
  It must be full width and sit above the 3 columns. Options: make it a sibling before `.grid`, or wrap
  header+plan+grid — simplest is a full-width `<section class="plan-band">` before `.grid`, and reduce
  the grid height calc accordingly (grid uses `height: calc(100vh - 89px)`; either drop the fixed height
  and let the page scroll, or subtract the band's height). **Recommend removing the fixed viewport height
  and letting the body scroll** so the band + columns coexist without clipping — verify on desktop + mobile.
- Style `.plan-band` larger than a normal card: bigger title, larger task text (bump `.todo-text`
  font-size within the band), prominent border/background. Give it a list container `#plan-todos`.

### 3. Plan state + auto-populate
- New per-day state (mirror pattern of `checkedTodos`/`taskLog`):
  ```js
  let planState = { date: localToday(), order: [], excluded: [] };
  // order: arranged sequence of check-ids (key tasks + dragged-in tasks)
  // excluded: key-task check-ids the user dragged OUT today
  ```
  Mirror to localStorage; hydrate from server on load.
- **Daily rebuild:** on load/render, if `planState.date !== localToday()` → reset `order=[]`,
  `excluded=[]`, set `date`.
- **Build plan members on render:** walk all three lists; a task is an auto-member if
  `priority === 'key'` and its id ∉ `excluded`. Members = auto-members ∪ ids already in `order`.
  Render in `order`; append any auto-member not yet in `order`. Each rendered item is a reference to
  the real task (look up by content-id) so checkbox/edit reuse existing handlers. Reuse `isDone`/toggle.

### 4. Drag-and-drop (HTML5 DnD)
- Make column `.todo-item`s and plan items `draggable="true"`; set `dataTransfer` to the check-id.
- **Drop onto `#plan-todos`:** insert the id into `order` at the drop position (interleave). If it was a
  key task previously excluded, remove from `excluded`. Persist.
- **Reorder within the plan:** move id within `order`. Persist.
- **Drag a plan item out** (drop onto a column, or a small "✕/remove" affordance on plan items): remove
  from `order`; if the task's `priority === 'key'`, add its id to `excluded`. Persist.
- Respect existing click-to-toggle — distinguish drag from click (dragstart threshold / don't toggle on
  drop). Test on touch too if feasible (HTML5 DnD is desktop-first; a pointer-based fallback may be needed
  for mobile — acceptable to ship desktop-first and note the gap).

### 5. Persistence endpoint (server)
- Add `PLAN_FILE = 'plan.json'` with `loadPlan` / `savePlanToGitHub` + `GET/POST /api/plan`, copying the
  `todos.json` pattern at `server.js:694–756`. Shape stored: `{ date, order, excluded }`.
- Client: `savePlan()` POSTs to `/api/plan` (debounce ok); hydrate on load alongside todos/checks.
  Optionally fold into the existing combined `/api/tasks-state` fetch to save a round-trip.

### 6. Verify (required before commit)
Use the preview/browser tools (never ask Dan to check manually):
1. Start dev server (`node server.js` / project run skill) and open `/dashboard`.
2. Set a task to **Key** → it appears in Today's Plan automatically and still shows in its column.
3. Drag a Personal task in between two Key tasks → interleaves; reload → order persists (same day).
4. Drag a Key task out → disappears from plan, still shows **Key** in its column, does not auto-return.
5. Check off a task in the plan → shows done in its column too (and vice-versa).
6. Simulate a new day (temporarily stub `localToday()` or edit stored `date`) → plan rebuilds from Key
   tasks, drag-ins/exclusions cleared.
7. Confirm no console errors; check mobile width layout isn't clipped.
Screenshot the working band for Dan.

---

## Gotchas
- **Mirror is free** because completion is content-id keyed — do NOT build a separate done-sync for the
  plan; reuse `taskCheckId`/`isDone`/`toggleTodo`.
- `money` list maps to server key `business` (see `saveTodos` at `dashboard.html:1568` and
  `normalizeTodos` at `server.js:701`). Preserve that mapping.
- `todos.json` has no priority whitelist server-side, but double-check nothing client-side rejects an
  unknown priority (the `tagClass` ternary falls through to `tag-low` if not handled — handle `key`).
- Grid currently uses a fixed `calc(100vh - 89px)` height; adding the band above it will clip unless you
  adjust the height or drop it. Verify scroll behavior on desktop and mobile.
- Per repo memory: **site has no live users on this dashboard** and the workflow is auto commit+push to
  `main` (Railway auto-deploys). Pull `--rebase` before pushing. Confirm with Dan only if unsure.

---

## Recommended model to execute
**Claude Opus 4.8** (`claude-opus-4-8`).

Rationale: this is a single-file, stateful front-end feature — new drag-and-drop interaction, a per-day
state machine with daily-reset + exclusion edge cases, and a layout change that can clip the existing
fixed-height grid. The correctness risks are in the interaction/state logic and CSS layout, exactly where
a stronger model earns its keep, and there's meaningful browser-based verification to drive. Opus 4.8 is
the right call. (If cost/speed matters more than polish, Sonnet 5 could handle the mechanical parts, but
I'd keep Opus for the DnD + daily-reset logic and the layout verification.)

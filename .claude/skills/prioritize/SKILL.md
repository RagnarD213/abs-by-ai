---
name: prioritize
description: "Rank possible next tasks using current project work and open handoffs. Use for “what should I use my limit for,” “what's the priority” or “help me plan my hour.” Recommend an order and give starter prompts. Never execute the recommendations in the planning session."
---
For Abs By AI, first read `Docs/rules/handoffs-and-models.md`, `Docs/rules/personal-ops.md` from the project root.

## When to use

Brainstorm and rank what Dan should work on next — "what should I use my limit for", "what's the priority", "help me plan my hour/day". Reads the dashboard, coordination file and open handoffs, then delivers a ranked recommendation with a ready-to-paste starter prompt per item. NEVER executes the recommended work — Dan runs execution in separate sessions to preserve tokens and context.


## Night-before board and calendar (Dan, 2026-11-16)

The planning deliverable is now tomorrow's proposed personal board and calendar at https://absbyai.com/dash. Plan the night before so Dan can start from the agreed plan at 8 a.m. Read `workboard/PLANNING.md` in the Abs By AI project for the saved hours, proposal mechanics and verification. This supersedes older chat-first timelines, morning planning defaults, Victory Dashboard reads/writes and automatic backlog intake below. Keep exact priorities in Dan's order, use title-only personal cards, and show the direct dated board link. The human Assistant Taskboard is the fourth column; do not put AI assignments there. Standard hours: work 8–9:30 a.m., gym routine 9:30–11:30 a.m., work 11:30 a.m.–7 p.m.; Tuesdays stop at 6:30 p.m. These hours apply every day unless Dan changes them. Check actual Google Calendar commitments. Proposed and accepted blocks are currently saved on the dashboard only; never claim Google sync. Do not create reminders or dispatch execution work as a planning side effect.

**Review cadence (Dan, November 16):** Start each work session with non-video work and put video-review/decision time at its end, immediately before gym, lunch or leaving for the evening. Review whatever is ready and unblock the next edit before Dan steps away. Use flexible review blocks, never predicted render-finish deadlines. Keep the four GAT upsells as individual cards. Exclude Google Ads follow-up from personal work when its only next action is already automated or scheduled. See `workboard/PLANNING.md`.

## Video editing assignments

Name proposed video editing chats `<Recognizable Video Title> <Type> R<round>`: LFC for long-form, SFC for dedicated shorts, SFL for shorts extracted from long-form. Retain existing paid-ad type labels. Use a brief recognizable video title first, no queue ID or generic action prefix, and preserve the actual round. Full rule: `/Users/danielrose/Documents/Claude/Projects/Abs By AI/.claude/skills/_shared/VIDEO-RULES.md`, "Video editing task names". This affects proposed editing chats, not this planning chat's own title.

# /prioritize — brainstorming & prioritization session

**Dashboard PAUSED 2026-10-05 (Dan):** do not read or write the Victory Dashboard (`/api/todos`, `/api/task-checks`, `/api/plan`) until Dan says the Codex rebuild is ready. Plan from his message, `AI_COORDINATION.md`, `Docs/DAN_DECISIONS.md`, handoffs and task lists only.

## The one hard rule

**This session's deliverable is the recommendation, not the work.** Do NOT start executing anything recommended — no browser driving, no code edits, no content drafting, no handoff execution. Dan deliberately runs execution in separate sessions to save tokens and keep each execution session's context clean. This is the standing exception to the bias-toward-action rule (CLAUDE.md, 2026-08-11). Reading and light verification (a curl, a grep, a status check) to *ground* the recommendation is fine and encouraged; producing the deliverable of a recommended task is not.

The only writes allowed in this session: updating this skill, memory, or the coordination/task boards if Dan asks — plus the dashboard intake rule below, which is a standing ask.

## Name the chat in the sidebar, every run (Dan's instruction, 2026-10-05)

Every /prioritize session renames itself so Dan can find it in the sidebar: `set_session_title("self", "PRIORITIES - MON D YYYY")`, all caps, three-letter month, no leading zero, e.g. `PRIORITIES - OCT 5 2026`. Use the date being planned (today for a morning run, tomorrow for an evening run). Do it without being asked, as part of delivering the plan. This replaces the 2026-10-01 "Daily Priorities MM-DD-YYYY" title.

## Evening mode — planning TOMORROW (Dan's instruction, 2026-09-10)

Dan now runs this at the **end of the day** to plan the next day, and the 6 AM morning brief sends him back to this chat to fire the sessions. When the ask is "plan tomorrow" (or it's evening), plan for tomorrow's date and, before finishing:

1. `mcp__ccd_session_mgmt__get_session("self")` → the `local_…` sessionId; rename the chat **"PRIORITIES - MON D YYYY"** (e.g. `PRIORITIES - OCT 6 2026`) with tomorrow's date (`set_session_title`).
2. Write `~/.claude/scheduled-tasks/abs-by-ai-morning-brief/next-day-plan.json`: `{ forDate, writtenAt, sessionId, sessionTitle, link, oneThing, fire: [{name, model}], dan: [..] }` with `link` = `claude://code/continue?session=<sessionId>`. Verified against the Claude app's URL handler 2026-09-10: the id must match `^local_[A-Za-z0-9-]{1,64}$` and is looked up among **non-archived** sessions — never archive a planning chat before its day ends. The brief renders it as element 1b and uses `oneThing` as its one thing; `fire`/`dan` only feed counts (the brief is committed to a public repo — the prompts stay in the chat).
3. `POST /api/plan` with `date` = tomorrow and `order` = the day's task ids (`money::<exact text>`), after the dashboard intake below so the ids exist.

Output shape in evening mode: a **timeline for the day** — tonight's 5-minute items, the morning's Dan decisions that unblock sessions, the sessions to fire first thing (Claude-intensive work goes in the morning — Dan's standing preference; respect the two-video-build cap), Dan's offline/physical work in the afternoon — plus one starter prompt per session. When Dan comes back in the morning and says "fire", he copies the prompts into new sessions; this chat still executes nothing.

## Dashboard intake (Dan's instruction, 2026-08-19)

**Any task Dan mentions in a /prioritize conversation that is not already on the dashboard gets ADDED to the dashboard by Claude in that session, with the priority Claude judges best.** This is now the PRIMARY way tasks enter the dashboard — Dan prefers surfacing tasks in these morning conversations over typing them into the board himself. Mechanics:

- Fetch `GET /api/todos` fresh, append the new tasks (never drop or rewrite existing ones), `POST /api/todos` the whole object back, and re-read to verify the adds persisted. Include `addedAt` (today) and a short `why` capturing the context Dan gave.
- Pick the list (`business`/`health`/`personal`) and priority yourself; say what you chose so Dan can override. Do not put Dan's own work in `assistant`.
- Dedupe against existing tasks by meaning, not exact text — if a task already covers it, say so instead of adding a duplicate.
- Same-day appointments (doctor, calls) are calendar items, not dashboard tasks — mention them in the plan but only add them if they carry follow-up work.

## What to read before recommending (all cheap, do in parallel)

1. **Dashboard tasks:** these endpoints are key-gated as of 2026-08-19 — set `DASH=$(grep '^DASH_SECRET=' ~/.absbyai-secrets.env | cut -d= -f2-)` first, then `curl -s -H "X-Dash-Key: $DASH" https://absbyai.com/api/todos` and `curl -s -H "X-Dash-Key: $DASH" https://absbyai.com/api/task-checks` (a bare curl now returns 401) — what's open, what priority, what's already done. Remember `business` displays as `money`.
2. **`AI_COORDINATION.md`** — the active task, anything another session owns right now (do not recommend work that would collide with it), and "EXACT NEXT ACTION" lines.
   **`Docs/DAN_DECISIONS.md`**: the open decisions only Dan can make (moved off the board 2026-10-16). Any that unblock a recommended item go first, with the decision's age from its date or `Decision since:`.
3. **Unexecuted handoffs:** the dashboard's `handoffs` list (the "Handoffs to fire" card; each row already carries its starter prompt and model), the OPEN section of `Handoffs/README.md` (the only handoff list since 2026-10-16; never auto-added to the dashboard since 2026-09-08), plus any dashboard row whose `why` names a `handoff-*.md` file; cross-checked against the coordination file for whether they already ran.
4. **Anything time-sensitive:** deadlines recorded in task `why` fields or the coordination file (store-review windows, targetSdk dates, ad-account states, shoot dates).
5. **Editor deliveries waiting on Dan's call** (added 2026-09-08): `cat .claude/skills/editor-deliveries/state.json` and read `pending`. Each row is an Upwork editor file (Muhammad / Zeeshan / Waleed) that the daily `editor-deliveries-daily` task could not classify as final or draft. **Mention every pending row in the session** — "Muhammad sent `<file>` for Ad N on <date>; is it the final? Say final and a session files it, or draft and it's dropped." — and if Dan answers in this session, either file it per `/editor-deliveries` (this is the one execution allowed here, it is a download and a `mv`) or delete the row. Empty list → say nothing.

## How to rank

In rough order of weight:

1. **Time-sensitive / decaying** — something that gets worse or expires if not done now (compliance windows, a reinstated-but-watched ad account, review deadlines).
2. **Unblocking** — work that unblocks revenue or other queued work (a skin that gates a campaign, a fix that gates spend).
3. **Claude-executable solo** — prefer items an agent session can finish end-to-end over items needing Dan's hands (his time is the scarcer resource). Flag Dan-only items separately.
4. **Fit for the model tier** — flagship-model time should go to judgment-heavy, multi-surface, verify-heavy work. Well-templated repeat work (another content batch, another script from a settled template) can go to Sonnet; say so.
5. **Sized to the window Dan named** — if he said "an hour", don't lead with a multi-day build.

## Output format

- A short ranked list (3–5 items max), each with one or two sentences of reasoning — why now, what it unblocks, roughly how long.
- **A ready-to-paste starter prompt for each recommended item**, so Dan can open a fresh session and paste it. If a handoff doc exists, the starter prompt should point at it by path and say "execute it"; if not, the prompt must be self-contained.
- Name which items need Dan personally vs. which a session can run alone.
- Name anything deliberately ranked low and why, in one line, so it isn't re-litigated.
- Then STOP. Do not ask "shall I start?" and do not start.

## Lessons

- **2026-08-11, the miss that created this skill:** Dan asked "what should I use my limit for?"; Claude gave good priorities and then immediately started driving Google Ads and drafting content in the same session — colliding with two other sessions Dan had already spun up for exactly that work. The recommendation was the whole job.

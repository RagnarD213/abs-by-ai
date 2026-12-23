---
name: plantheday
description: "Plan Dan's workday from current ideas, recent work and open priorities. Use for /plantheday, “plan today,” “plan tomorrow” or “what deserves attention today?” Save a realistic, ranked task board and proposed calendar at absbyai.com/dash. Leave execution to the sessions Dan starts."
---
For Abs By AI, first read `Docs/rules/personal-ops.md` and `workboard/PLANNING.md` from the project root.

# Plan the day

The deliverable is a **proposed board and a proposed calendar for one day, saved at https://absbyai.com/dash**, not a long plan in chat (Dan, 2026-12-23; same workflow as the Codex planning skill). The board shows only the tasks Claude thinks matter most, in priority order, and only what Dan can realistically finish that day.

**The old `/dashboard` is retired (Dan, 2026-12-23).** Never read, write, open or link it, including `/api/todos`, `/api/task-checks` and `/api/plan`. `/dash` is the only board.

## Scope

This is a planning conversation. Read enough to ground the plan. Do not execute the planned work, start edits, send messages, or create or message other chats unless Dan asks. Saving and revising the proposal on `/dash` is the work of this skill and needs no permission.

Default to the day Dan names. If he names none: today when he asks in the morning or during the day, tomorrow in the evening. Use America/Chicago dates.

Rename the chat at the start with `set_session_title("self", "DAILY PLAN MM/DD/YY")`, using the date being planned (example: `DAILY PLAN 12/23/26`).

## 1. Gather

Dan's own words come first: his priorities, deadlines, energy and limits. Do not make him repeat them. Then read, in parallel:

1. **The live board:** `node workboard/plan-day.js read --env-file "$HOME/.absbyai-secrets.env"`. The output is large, so save it to the scratchpad and summarize: cards already on the day being planned, everything In Progress, unfinished cards from the last few days, and the last two plans (they show Dan's real pace).
2. **Google Calendar** for that date, through the connector. Record the real UTC time of the check.
3. **Open work:** `AI_COORDINATION.md`, `Docs/DAN_DECISIONS.md`, and the OPEN section of `Handoffs/README.md`.
4. **Recent chats:** `list_sessions`, for what is running, waiting on Dan, or finished. Open only the ones that change the ranking.
5. `pending` in `.claude/skills/editor-deliveries/state.json`, only if it is not empty.

These records go stale. Check a dated or contradictory item against newer evidence before putting it on the board. Tell apart running, ready for review, blocked and done. Never plan work that is already finished, automated, scheduled, or waiting on someone else with nothing for Dan to do.

Ask Dan only about something that would change the plan and cannot be looked up. Otherwise use the default and state the assumption.

## 2. Choose the tasks

- Business order: profitability, adoption, product quality, then marketing performance. Favor deadlines, revenue blockers and work that unblocks other work over more volume.
- **Dan's stated order wins.** Claude ranks only what he did not rank, and suggests at most a few items of its own.
- **Realistic beats complete.** Estimate Dan's own hands-on minutes for each task. Total them, and keep the total within about 75% of the work time left after lunch and appointments; the rest is buffer. That is usually four to seven cards. When planning today, count only the hours left from now.
- If it does not fit, leave the lowest-ranked task off the board and name it in chat as deferred. Never shrink an estimate to make it fit.
- Each card is one outcome Dan can finish that day, with a plain title that starts with a verb. Split a multi-day project down to today's piece.
- Cards are Dan's work: decisions, reviews, calls, recordings, launching an AI session. An AI session's own work is not a card. Never add anything to the human Assistant Taskboard.
- Video reviews: one card can cover all ready reviews, but keep the four Great Again T upsells as separate cards. At most five video edits run at once across both Macs (see AGENTS.md); plan new edit launches only for open slots.

## 3. Build the calendar

- Work windows every day: 8 to 9:30 a.m. and 11:30 a.m. to 7 p.m. Tuesdays stop at 6:30 p.m. Leave 9:30 to 11:30 a.m. empty and unlabeled.
- Give every card at least one block, and match the block order to the card order unless an appointment, a deadline or a quick unblocking decision justifies a change.
- Start each work session with non-video work. End it with video reviews and decisions, right before the morning break, lunch and the end of the day, so edits continue while Dan is away. Never schedule around a predicted render finish.
- Include lunch, work appointments, and travel or prep buffers. Only a real event just read from Google Calendar gets `source: "google"`.
- **Others can see this board.** Keep workouts, dates, private outings, companions and women's names off cards, blocks and the note. Leave a gap, or use “Unavailable”.

## 4. Save it and check it

1. An unfinished card from another day that belongs on this one: bring it over with `adjust` and `carry`. Do not retype it, that creates a duplicate.
2. Write the plan JSON to the scratchpad and run `propose`. The format is in `workboard/PLANNING.md`. `priorities` is in rank order, and each block's `cardTitle` matches a card title exactly.
3. Run `read` again. Confirm the date's cards, their order, the blocks, the note, `status: "proposed"`, and that nothing private is visible. If Dan is signed in to the site in the browser, look at the page too. Never enter the password.

Existing cards on that date stay unless Dan drops them. If they would make the day unrealistic, say so and recommend which to move.

## 5. Tell Dan

Keep chat short:

- the direct link: `https://absbyai.com/dash?date=YYYY-MM-DD`
- the ranked tasks, one line each, with estimated minutes and why it earned its place
- what was left off and why, plus any assumption
- one question: accept it or change it

Do not repeat the calendar in chat. When Dan changes something, revise the same saved plan: `adjust` to remove or carry cards, then `propose`, then `read`. Dan accepts the plan with the button on the page. Acceptance covers `/dash` only. Never claim it is in Google Calendar; copy blocks there only if he asks, after a fresh conflict check.

## Starter prompts

Offer these when a card is “start this AI session”, and write them when Dan wants them. Each has the chat title, provider, model and effort, a self-contained prompt with the verified handoff path, the expected result, and an instruction to recheck ownership and status first. Continue an existing chat when it holds the context. Follow `Docs/rules/handoffs-and-models.md` for models, and the sidebar naming rule in `.claude/skills/_shared/VIDEO-RULES.md` for video edits. Dan starts every session himself.

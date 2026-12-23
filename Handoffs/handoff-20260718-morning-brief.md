# Handoff: Daily Morning Brief setup

**Date:** 2026-07-18
**Project:** Abs By AI (brief also covers Dan's personal markets/AI news)
**Business goal this serves:** Minimizing Dan's hands-on time + daily focus on the highest-leverage Abs By AI task (profitability). Replaces a ~40-min/day news + Twitter habit with a ~5-min brief.

## Objective

Set up a recurring scheduled task that builds Dan's morning brief every day (all 7 days), ready by **8:00 a.m. America/Chicago**, published as an **artifact web page that keeps the same URL every day** (the stable link is the habit anchor — Dan bookmarks it and opens it with his coffee instead of news sites). First produce one brief manually so Dan can approve the format, then schedule the recurrence.

## Current State

- Nothing is built yet. This session was planning only; all content decisions are final (see below).
- Available integrations confirmed in Dan's Claude environment: PostHog MCP (org "Rose Digital Holdings LLC", project "Default project" id 458833), Google Calendar MCP, web search, the `anthropic-skills:morning` skill (renders the brief as a styled HTML artifact and can set up the recurring task), and the `schedule` / `scheduled-tasks` tooling for cron routines.
- The Abs By AI task board is `AI_COORDINATION.md` in the project root: `/Users/danielrose/Documents/Claude/Projects/Abs By AI/`. Handoff docs live in the same root as `handoff-*.md` / `HANDOFF_*.md`.

## Key Decisions Already Made

- **Section order is fixed:** ⚡ Today's fuel → 🎯 Today's Plan → 📊 Business pulse → 📈 Markets → 🤖 AI news. Nothing else — explicitly **no general-news section** (that's the rabbit hole this replaces).
- **Today's fuel:** exactly one motivational quote per day, **strictly alternating between Andrew Tate and Brandon Carter only** — no other voices (Goggins/Jocko/etc. were offered and declined). Track whose turn it is (e.g., odd days Tate, even days Carter) so the alternation survives across runs. Theme filter: discipline, work ethic, no-excuses execution. Avoid repeating a quote within ~2 weeks.
- **Today's Plan:** Google Calendar events for the day + **top 3 key tasks** sourced from (a) the active/queued items in `AI_COORDINATION.md` and (b) any **unexecuted handoff docs** in the project root (a handoff written but not yet executed = a new key task). End with one line: "if you only do one thing today…". Task sources are calendar + board + handoff docs only — no other to-do lists.
- **Business pulse:** overnight PostHog numbers for absbyai.com — visitors, generations, signups, revenue events since the prior morning. Purpose: pre-empt the urge to "check on things."
- **Markets:** 2–3 sentence S&P 500 / Nasdaq / Dow summary, then **news-only** updates for exactly these 12 tickers: `VTI, QQQ, TSLA, SPCX, AMZN, GOOG, ET, EPD, WES, MPLX, PAA, CQP`. No news for a ticker = don't list it; if nothing across the board, one line: "nothing notable." Never pad.
- **AI news:** 2–4 genuinely major stories (model releases, big company moves, regulation) with a one-sentence "why it matters" each. Filter hard; incremental hype doesn't make the cut.
- **Cadence:** all 7 days, ready by 8am Central (schedule the run ~7:30am to be safe).
- **Delivery:** artifact page, same URL every day (redeploy to the same URL rather than minting new ones).

## Detailed Plan

1. **Build brief #1 manually.** Invoke `anthropic-skills:morning`. Gather: today's calendar (Google Calendar MCP), top tasks (read `AI_COORDINATION.md` "Next action" + Queued section, scan root for handoff docs newer than their execution), PostHog overnight counts (query events for pageviews, generation events, signups, Stripe/revenue events since yesterday ~8am), web search for index summary + the 12 tickers + AI news, and the day's quote (Tate/Carter alternation).
2. **Publish as artifact**, note the URL. Have Dan review the format once.
3. **Schedule the recurrence** via the `schedule` skill / scheduled-tasks: daily at ~7:30am America/Chicago, all 7 days. The scheduled prompt must be fully self-contained (restate every content rule above, the ticker list, the alternation rule, and instruct redeploying to the same artifact URL — pass the URL explicitly in the scheduled prompt).
4. **Verify:** confirm the first scheduled run fires and updates the same URL. OPEN: whether scheduled cloud runs can redeploy to the same artifact URL from a fresh session — verify with `action: "list"` + `url` targeting; if not possible, fall back to a stable delivery channel (e.g., the artifact list) and tell Dan.
5. Send Dan the link once, with a one-line "bookmark this" instruction.

## Things to Avoid / Lessons Learned

- Don't add sections beyond the five agreed — the whole point is brevity; padding recreates the habit being replaced.
- Don't let ticker "news" become filler — silence beats noise.
- Quote sourcing: use paraphrase-resistant short quotes with attribution; don't fabricate quotes. If a verified quote can't be found for the day's person, use a well-documented one even if older, rather than inventing.
- The scheduled prompt runs without this conversation's context — everything must be written into the prompt or this doc.

## Relevant Files & Locations

- Project root / task board: `/Users/danielrose/Documents/Claude/Projects/Abs By AI/AI_COORDINATION.md`
- Handoff docs: `handoff-*.md`, `HANDOFF_*.md` in project root
- PostHog: us.posthog.com, project id 458833 (via PostHog MCP)
- Live site: https://absbyai.com
- This doc: `handoff-20260718-morning-brief.md` (project root)

## Model & Effort Recommendation

| Scenario | Recommendation |
|---|---|
| **If Claude usage is low right now** | Claude Sonnet 5, standard thinking — both for the one-time setup and as the model for the daily scheduled runs |
| **If Claude usage is high / approaching a limit** | Still Claude (Sonnet 5) — this task can't move to Codex; if limits are tight, just delay setup rather than switching tools |

Override note: this is an **always-Claude** task regardless of usage — it depends on Claude-only surfaces (the `morning` skill, artifact publishing, PostHog + Google Calendar MCP connectors, scheduled cloud agents). Codex has none of these. Sonnet 5 is sufficient; Opus is overkill for assembling a daily digest.

## Starter Prompt for the Next Task

> Set up my daily morning brief per `handoff-20260718-morning-brief.md` in the Abs By AI project root. Read that doc first — it has all final content decisions (5 fixed sections, Tate/Carter quote alternation, the 12-ticker list, PostHog + calendar sources, 8am Central daily, same artifact URL every day). First action: build today's brief manually using the `anthropic-skills:morning` skill and publish it as an artifact so I can approve the format; then schedule the daily 7:30am America/Chicago recurring task with a fully self-contained prompt that redeploys to the same artifact URL.

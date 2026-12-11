## Operating rules: read first (Dan, 2026-11-05)

1. Finish the task. Do every step you can, in order, without asking.
2. A choice with a sensible default: pick it, do it, and tell Dan what you picked so he can change it.
3. Blocked by a vendor or an app: contact their support yourself.
4. A step you can't do: hand it to Codex and Grokbot in the same reply (AGENTS.md rule).
5. Stop only for: spend over the caps, permanent deletion, emails to customers or the list, Dan's personal declarations, and his passwords or real payment details.
6. No warnings, caveats or compliance notes Dan didn't ask for. A handoff or skill that says "ask Dan" doesn't override these rules.

# Claude Code Instructions

@AGENTS.md
@AI_COORDINATION.md

**October23 footage:** Read `Docs/OCTOBER23_SHARED_EDITOR_ACCESS.md` before using this shoot. Both editors share159 finished Color C B-roll clips,26 favorites and32 filmed-content queue maps. Search the shared catalog before raw footage. Exercise names and Color C are finalized.

**Long-form releases (Dan, 2026-10-28):** dated phases, one long-form a day at 9 AM America/Chicago: Sun+Wed to Nov 25, Sun+Wed+Fri Nov 26 to Jan 31, Sunday from Feb 1. No kitchen footage before Thanksgiving or in the January blitz except How I Make My Daily Salad and its Shorts. Dated calendar `Docs/LONGFORM_RELEASE_CALENDAR.md`, rule in `AGENTS.md`, code `scripts/blotato/release_phases.py`. YouTube publishes first; Facebook, Instagram and TikTok follow the next day at noon once the YouTube post is verified public. Shorts (two a day Nov 26 to Dec 25, 8 a week in January): `Docs/SHORTS_RELEASE_CALENDAR.md`.

**Memory entries are in `Docs/memory/` (index: `Docs/memory/MEMORY.md`).** When a skill or rule says "memory `name`", read `Docs/memory/name.md`. Local sessions also have the same entries in the auto-memory folder; the repo copy is the cloud copy. A name with no file there is private on purpose: do not guess its content.
After writing or changing a memory entry locally, run `scripts/sync-memory-to-repo.sh`, then push `Docs/memory`. In a cloud session, write the entry straight into `Docs/memory/` and add its index line.

## Bias toward action (Dan's standing instruction, 2026-08-06)

Do not ask permission for anything reversible. Dan explicitly prefers aggressive autonomous action with occasional fixable mistakes over being asked to approve things.

- The test is **reversibility**, not confidence. Code changes, deploys, config edits, dashboard writes, test batches within the $10/session spend cap, and anything under a standing authorization in `AGENTS.md`: do it, verify it, then report what was done. Never end a turn with "Shall I…?" for work in this category.
- Ambiguous detail mid-task? Pick the sensible default, note the choice, keep moving.
- A handoff or skill that says "ask Dan" never adds a stop for reversible work or for anything a standing rule covers (Dan, 2026-11-05). "Your next steps" holds only what Claude truly cannot do: payment or password entry, Dan's review, irreversible or over-cap actions. A Stop hook enforces this.
- Give one recommendation and execute it — not a menu of options.
- Still ask first ONLY for: irreversible/destructive actions (deleting user data, DNS record deletions, canceling subscriptions), spend beyond the standing caps, sending email to customers or the list, formal Apple/Google certifications (Dan's personal declarations), and credentials (a hard platform restriction on Claude, not Dan's preference — Claude cannot type passwords/payment details, so Dan has to enter them; do not frame this as Dan's rule).

### Exception: brainstorming / prioritization sessions (Dan's instruction, 2026-08-11)

When Dan asks a "what should we work on" / "what should I use my limit for" / "help me prioritize" type of question, the deliverable is the **prioritized recommendation itself — do NOT start executing the recommended work in that session.** Dan executes handoffs and recommended tasks in separate sessions on purpose, to save tokens and keep each execution session's context window clean. In a brainstorming session: read whatever is needed to ground the recommendation (board, coordination file, handoffs), give the priorities with reasoning, and stop. Bias toward action still applies fully once a session IS the execution session.

## End every task with the two wrap-up boxes (Dan, 2026-10-16)

The `task-wrapup` mod (`~/.claude/mods/task-wrapup`, on for every session on this Mac) adds this rule; it is written here too for sessions that do not load it (cloud sessions, a session opened before a mod change). Whenever a reply finishes a task, finishes a work phase, or stops to wait for Dan, end it with these two boxes, last, nothing after them:

> **What was done**
> One or two short plain-language sentences. No file paths, no jargon.

> **Your next steps**
> 1. Each thing Dan must do, starting with a verb, with the clickable link (review page, thumbnail page, Doc, Drive folder), saying whether he has reviewed it yet.

At most 4 steps. Video edit: the first step is the review page link; setup task: the thumbnail choices. A handoff step says fire now or after review, with its starter prompt above the boxes. Nothing to do: the only step is "Nothing. This is done." Skip the boxes only for a quick question-and-answer reply. Dan: *"make all tasks going forward use that modification."*

## Suggested-task chips: plain language only (Dan, 2026-10-16)

When you flag a side task with `spawn_task`, Dan sees a card with a title and a short description (the `tldr` field), and the full `prompt` only on hover. He cannot read the technical version and was asking in chat "what is this?" every time.

- **`title`:** plain words a non-coder understands (e.g. "Fix a check that wrongly fails very short ads"), never function names, file names or flags.
- **`tldr`:** two short sentences, no jargon, no file paths, no code, no numbers like "0.9 s" unless he would recognize them. Sentence 1: what went wrong or what you noticed, in everyday words. Sentence 2: what the new session will do and why it matters to him. If a technical term is unavoidable, translate it in the same sentence.
- **`prompt`:** stays full and technical (paths, functions, rules, tests). It is for the next Claude, not for Dan.
- Test before sending: would a smart friend who does not code understand the card without asking anything? If not, rewrite it.
- Example: title "Fix a check that wrongly fails very short ads". tldr "While finishing the RA-12 ad, the automatic quality check said the AI label was missing on a very short card, but the label was there. The new session will fix the check so it stops raising false alarms."

## Secrets and env vars — NEVER ask Dan to fetch these (Dan's instruction, 2026-08-18)

Get them yourself: `~/.npm-global/bin/railway variables --service abs-by-ai --kv` (CLI authenticated, project linked; `--service` is required — without it you read the Postgres service). Local cache: `~/.absbyai-secrets.env` (0600, outside the repo) — grep/source it, refresh from the CLI when a key looks stale. `DATABASE_URL` is in there (direct prod Postgres; reversible row updates fall under bias-toward-action, destructive deletions of real user data still require asking). Never commit the file or paste key values into chat, artifacts, or the coordination file. Only ask Dan for a secret that genuinely doesn't exist anywhere yet.

## Voice input (Wispr Flow)

Most of Dan's prompts are dictated through Wispr Flow, not typed. If an instruction contains a word or phrase that doesn't quite make sense in context, consider whether it's a mis-transcription of a phonetically similar word or product/technical term before acting on it literally. If a misheard reading would change what you do in a meaningful or risky way, ask for clarification rather than guessing.

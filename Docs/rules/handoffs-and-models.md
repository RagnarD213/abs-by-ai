# Task ownership, contests and model choice

For every handoff, include the verified M6 path, ready-to-paste starter prompt and recommended model + effort in chat. Read “Never start a handoff yourself”: Dan starts every video edit round himself (2026-12-12).

Read `Docs/memory/hub-workflow.md`. Read “Never start a handoff yourself” in AGENTS.md first. That rule overrides older auto-start wording. Read video-editing.md for cross-family reviews. Memory: `claude-codex-major-decision-template`.

For session coordination, read the core before closing work. Unexecuted handoffs are listed only in the OPEN section of `Handoffs/README.md`. Re-read the board from disk and edit only your own entry.

For video finalization read both setup sections in video-editing.md. Put the verified M6 file path in the starter prompt with the model, effort and start instruction. For Antigravity and Gemini, any method on the subscription is allowed since 2026-12-11; read the core rule's “Still in force” list before acting.

If instructions conflict, follow “Show Dan the full handoff and wait” in the core. Wait for Dan’s explicit answer resolving the conflict and approving what to send. Repeat for any change beyond his approval.

Contest titles are for Dan’s local sidebar only. Rename immediately. Every contest handoff and starter must explicitly state the exact title to set, including `<BRIEF DESCRIPTION> - COORDINATOR` for a separate coordinator. Never leak model names into blind review pages, filenames, URLs, metadata, or blind summaries.

- Claude model routing and established specialties (Dan, 2026-10-02, updated 2026-11-17)
- Contest task names in the sidebar (Dan, 2026-12-03)
- GPT model recommendations (Dan, 2026-10-20)
- GPT-6.2 routing (Dan, 2026-11-17)
- Codex can call Claude as a subagent (Dan, 2026-11-05)
- Claude and Codex on major business decisions (Dan, 2026-10-28)
- Context preservation

## Claude model routing and established specialties (Dan, 2026-10-02, updated 2026-11-17)

- Opus 5.5 (high effort, never max) is the Claude default for everything editorial: writing, scripts including ship-critical copy (VSL, /start page, ad scripts), edit plans, reviews, photo work, design-system locks, and routine first cuts (RO long-forms, DS shorts). Sonnet 5 runs mechanical checklist work. Fable 5.1 is escalation only: an edit or review Opus has failed twice, or a one-off second opinion on copy where a rewrite costs a filming day; never a category default. Codex Astra owns flagship first cuts (VSL, website video), image and thumbnail generation, and GUI-driven work; Codex Sol handles routine Codex work under the GPT-6.2 routing above. Every handoff recommends model + effort from memory `model-routing-plan`.
- **Fable 5.2 (Dan, 2026-11-09):** high effort (extra-high only for the hardest coding problem, never max) for hard coding: multi-file app, payment, shop or video-pipeline builds and bugs Opus missed; and for reviewing risky code before it ships (security audits stay on Opus, Fable's safeguards block them). Superseded 2026-12-11 by "Video reviews: cross-family reviewers" (Fable reviews critical videos). Former trial: the next 3 independent video reviews (`ra-reviewer`, `frame-reviewer`) run on Fable 5.2 high (Agent `model: "fable"`); log each in memory `fable-5-2-release` with what it caught versus what Dan later flagged; keep it if it catches more. Writing, photo work and edits stay on Opus 5.5 (page and website design: Codex Astra, see "Design work: Astra first"); Fable stays the escalation when Opus fails twice. Allowance low: drop the reviewer trial first. Evidence: memory `fable-5-2-release`.

## Contest task names in the sidebar (Dan, 2026-12-03)

Standing rule for Antigravity, Claude and Codex. Whenever a task or handoff explicitly says it is a **contest of any kind** (funnel design contest, copywriting contest, label design contest, packaging/branding/page design contest, VSL copy contest, etc.), name the sidebar conversation `<BRIEF DESCRIPTION> - <MODEL>` in ALL CAPS: a brief 2 to 4 word recognizable description of the contest followed by ` - ` and the short model name being used (for example: `FUNNEL DESIGN - OPUS`, `FUNNEL DESIGN - NEON`, `FUNNEL DESIGN - CARBON`, `LABEL DESIGN - CARBON`, `VSL COPY - NEON`). Keep the description short so both the contest and model stay visible in the sidebar.

- **Contests only:** Apply this format ONLY to explicit contests. Do not use it for regular non-contest tasks; follow the [shared video editing title rule](../../.claude/skills/_shared/VIDEO-RULES.md#video-editing-task-names-dan-2026-12-12) for editing tasks and keep existing conventions for uploads (`Setup`), editor revisions (`<Editor> revisions`), prioritization (`PRIORITIES - MON D YYYY`), and normal tasks.
- **Rename immediately at task start:** In Antigravity, call `ConversationService/UpdateConversation` (see the `conversations` skill) to set `annotations.title` on `$ANTIGRAVITY_CONVERSATION_ID`. In Claude, call `set_session_title("self", ...)`. In Codex, rename the thread if supported. For a separate coordinator chat, use `<BRIEF DESCRIPTION> - COORDINATOR`.
- **Include in every contest handoff:** Every contest handoff and ready-to-paste starter prompt (`/design-contest`, `/copy-contest`, and any other contest handoff) must explicitly state the exact title to set (e.g. `Name this chat "FUNNEL DESIGN - NEON".`).
- **Keep blind reviews blind:** This title is only for Dan's local sidebar so he can tell parallel model chats apart; never leak model names into blind review pages, filenames, URLs, metadata, or blind summaries. Memory: `contest-task-sidebar-naming`.

## GPT model recommendations (Dan, 2026-10-20)

- Dan: "Let's change these recommendations to always use the newest GPT model unless there is some very strong reason not to".
- For every GPT recommendation, handoff and newly requested GPT task, default to the newest GPT model available to Dan in the relevant client. Verify current availability when making the recommendation; do not freeze the rule to a model number. As of November 17, 2026, use GPT-6.2 Sol for routine Codex work and GPT-6.2 Astra High for new design work. Verify the newest available model in the assigned family.
- Recommend an older GPT model only for a strong, current, task-specific reason supported by evidence, such as a required capability the newest model lacks or a confirmed regression on that task. State the reason plainly with the recommendation. An old skill, saved handoff, existing recipe, habit or untested performance assumption is not such a reason.
- This overrides older GPT version pins and automatic Astra/Sol/Luna assignments in project instructions, skills, memory and unexecuted handoffs. Match reasoning effort to the work. Keep Claude routing and unrelated runtime configuration as recorded unless Dan changes them.

## GPT-6.2 routing (Dan, 2026-11-17)

- **Routine work:** use Codex GPT-6.2 Sol, normally Medium at Standard speed. Use High when a task needs deeper debugging or when the video rules call for High. Routine work includes scoped app fixes, approved design implementation, ops, and repeatable video production steps on Codex-owned work.
- **New design:** use Codex GPT-6.2 Astra at High. Follow the phone-first design and reference rules below.
- **Next new reaction Short:** start the next eligible, unowned reaction Short on Codex GPT-6.2 Astra at High as a one-job trial. Follow the locked Bill Maher R5 format and regular review process. Compare the actual render with the approved standard and record pacing, grading, caption placement, missed instructions, elapsed time, and revision rounds. Review that result with Dan before moving more editing off Claude. Keep in-progress edits with their current owner and apply normal routing after the trial unless Dan changes it.

## Codex can call Claude as a subagent (Dan, 2026-11-05)

For a task that mixes Claude's strengths (design, theme or site code, writing, video editing) with steps Claude can't do (payments, sign-ups, ID numbers, government forms), Codex may own the task and call Claude for its part. Claude Code runs on this Mac (`claude`, kept updated with `claude update`):

```bash
cd "/Users/danielrose/Projects/Claude/Projects/Abs By AI" && claude -p "$(cat path/to/brief.md)" --model claude-opus-5-5 --permission-mode bypassPermissions --output-format text < /dev/null > tmp/claude-run-<name>.log 2>&1
```

- Give Claude a full brief (goal, files, what done looks like). It reads CLAUDE.md and AGENTS.md itself. Run long jobs in the background and read the log when it exits.
- Claude does its part and reports any step it can't do; Codex then does that step itself.
- Signed in and tested 2026-11-06 (project folder trusted). If Claude reports a sign-in error, run `claude auth login` in Terminal; Dan approves in the browser and pastes the code.

## Claude and Codex on major business decisions (Dan, 2026-10-28)

Use `Docs/MAJOR_DECISION_COLLABORATION_TEMPLATE.md` for consequential business decisions where independent review adds value. Start with independent proposals, compare actual evidence and tradeoffs, explicitly adopt the other AI's better ideas and correct your own, then merge into one final plan with one implementation owner. Dan approved the October 2026 content-schedule collaboration as the model. Keep routine tasks lightweight, honor existing approvals, and do not start or message other tasks without the required user authorization. Memory: `claude-codex-major-decisions`.

## Context preservation

- Dan prefers a proactive handoff over automatic context compaction. Do not intentionally continue a task until it nears the model context limit.
- Codex does not expose an exact live context percentage, so use a conservative practical threshold: around half of the model's advertised context window. For the common 400k-token Codex models, treat this as about 200k tokens of effective task context, with a margin for tool-heavy work.
- For video edits, write the next-round handoff and starter prompt and stop: Dan starts every round himself (AGENTS.md, Dan 2026-12-12). For other work, at that threshold or after a major phase, suggest a handoff and obtain approval before creating a new task.
- Do not suggest a handoff merely because the threshold is reached if only a small, well-defined amount of work remains. Finish that work first, unless doing so risks approaching compaction.
- If Dan chooses a handoff, write a concise, self-contained file in `Handoffs/` recording: goal, decisions, completed work and verification, relevant file paths/URLs/IDs, current state, open risks, and the exact next action. Then continue in a fresh task using that handoff. Do not wait for quality to degrade or for compaction to occur.
- **Every handoff delivery — this workflow or the built-in `/handoff` skill — always states a ready-to-paste starter prompt and a recommended model + effort level directly in the chat message, never only inside the doc.** No exceptions, even for a small handoff (Dan's rule, reaffirmed 2026-09-14; memory: `handoff-starter-prompt-rule`).

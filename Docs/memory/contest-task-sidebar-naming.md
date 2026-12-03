---
name: contest-task-sidebar-naming
description: "Every multi-model contest task/chat renames itself <BRIEF DESCRIPTION> - <MODEL> in ALL CAPS (e.g. FUNNEL DESIGN - NEON); contests only, never regular tasks (Dan, 2026-12-03)"
metadata:
  node_type: memory
  type: feedback
  modified: 2026-12-03T15:00:00Z
---

Whenever a task or handoff explicitly says it is a contest of any kind (funnel design contest, copywriting contest, label design contest, packaging/branding/page design contest, VSL copy contest, etc.), name the conversation/task in the sidebar as:

`<BRIEF DESCRIPTION> - <MODEL>` (ALL CAPS)

Examples from Dan's pinned sidebar (2026-12-03):
- `FUNNEL DESIGN - OPUS`
- `FUNNEL DESIGN - NEON`
- `FUNNEL DESIGN - CARBON`
- `LABEL DESIGN - CARBON`
- `LABEL DESIGN - NEON`
- `VSL COPY - NEON`
- `UPSELL COPY - OPUS`

**Scope:**
- **Contests only:** Use this convention ONLY when the task or handoff explicitly identifies a multi-model contest. Do **not** apply it to regular non-contest tasks.
- **Keep existing conventions intact:** Video edits/setups keep `<Recognizable Video Title> <LFC|SFC|SFL|AD> R<n>` / `Setup` (`video-task-sidebar-naming`), editor revisions keep `<Editor> revisions`, prioritization keeps `PRIORITIES - MON D YYYY` (`prioritization-task-naming`), and ordinary non-contest tasks keep standard titles.
- **Keep it short:** Use a recognizable 2 to 4 word contest description before ` - <MODEL>` so both the task and the model name remain visible in the sidebar without clipping.
- **Coordinator tab (if separate):** Use `<BRIEF DESCRIPTION> - COORDINATOR` so it cannot be confused with contestant sessions.
- **Blind review integrity:** This title is only for Dan's local sidebar while managing parallel model sessions. Never leak model names into blind review pages, filenames, URLs, metadata, or blind summaries.

**Why:** Dan (2026-12-03) runs multiple models side by side in contests (especially pinned in Antigravity) and finds standard auto-generated Gemini/chat titles confusing when telling contestant windows apart.

**How to apply (Antigravity, Claude, Codex):**
1. **Handoffs & starter prompts:** Every contest handoff and starter prompt (including `/design-contest` and `/copy-contest`) must explicitly specify the sidebar title to set, e.g. `Name this chat "FUNNEL DESIGN - NEON".`
2. **Rename immediately at task start:**
   - **Antigravity:** call `ConversationService/UpdateConversation` (see the `conversations` skill) to set `annotations.title` on `$ANTIGRAVITY_CONVERSATION_ID` to `<BRIEF DESCRIPTION> - <MODEL>`.
   - **Claude:** call `set_session_title("self", "<BRIEF DESCRIPTION> - <MODEL>")` (or equivalent rename tool).
   - **Codex:** rename the thread if supported, and always include the exact `Name this chat "<BRIEF DESCRIPTION> - <MODEL>".` line in handoff starter prompts for sessions Dan launches manually.

Rule also in `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.claude/skills/design-contest/SKILL.md`, and `.claude/skills/copy-contest/SKILL.md`.

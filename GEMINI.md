# Antigravity Persistent Memory & Improvement Loop (Abs By AI)

This file wires Google Antigravity into the **single shared brain** already used by Claude Code and Codex for the Abs By AI workspace. Do not create separate memory silos (no separate Obsidian vault or disconnected notes).

Read `AGENTS.md` and its matching packs. Core fits natively. Hook adds MEMORY.md and overflow. If absent, read both files. For contests use `ConversationService/UpdateConversation` on `$ANTIGRAVITY_CONVERSATION_ID` per `Docs/rules/handoffs-and-models.md`.

## 2. Where Shared Memory Lives (Read Before Acting)

| Layer | Location | Purpose |
| :--- | :--- | :--- |
| **Local memory (canonical on Dan's Mac)** | `~/.claude/projects/-Users-danrrose-Projects-Claude-Projects-Abs-By-AI/memory/` (index: `MEMORY.md`) | All 360+ memory files, including private/local-only entries |
| **Repo memory mirror (PUBLIC)** | `Docs/memory/` (index: `Docs/memory/MEMORY.md`) | Public-safe mirror synced via `scripts/sync-memory-to-repo.sh` |

**Before starting work in any domain:**
1. Scan the `MEMORY.md` index injected at session start (or read it from disk) and open any memory `.md` file relevant to the task so you never repeat a past mistake.
2. Check `AI_COORDINATION.md` before modifying shared code, schedules, or active video/ad jobs so you never overwrite work owned by Claude or Codex.
3. For any video, photo, thumbnail, cover, audio, or publishing work, read `.claude/skills/_shared/VIDEO-RULES.md` first.

## 3. Continuous Improvement Loop (Write Back What You Learn)

Whenever Dan corrects you, gives a new preference or rule, approves a standard, or you discover a non-obvious trap/fix that future sessions should know, **close the loop immediately** so Antigravity, Claude, and Codex all get smarter together:

1. **Put the lesson in the right home:**
   - **Durable preference, feedback, or project fact** → Create or update a Markdown file in the local memory folder (`~/.claude/projects/-Users-danrrose-Projects-Claude-Projects-Abs-By-AI/memory/<slug>.md`) using standard YAML frontmatter (`name`, `description`, `metadata: {node_type: memory, type: feedback|project|user|reference, modified: <ISO-8601>}`) and add a concise 1-line link to `MEMORY.md`.
   - **Workflow trap, calibration, or recipe** → Update the relevant skill in `.claude/skills/<skill>/SKILL.md` (and mirror the update to `~/.gemini/config/plugins/migrated-settings/skills/<skill>/SKILL.md` if that copy exists).
   - **Open task state** → Update only your own entry in `AI_COORDINATION.md` (≤3 lines, ≤80 words, dated; delete it once finished and approved; run `scripts/board-check.sh`).
2. **Public Repo Privacy Guard (CRITICAL — `abs-by-ai` is a PUBLIC GitHub repo):**
   - Before syncing any memory entry to `Docs/memory/`, decide if it is private (Dan's personal life, health beyond public videos, money/finances, legal matters, other people's private names/emails, credentials/logins, or live product vulnerabilities).
   - **If private:** Add its slug (without `.md`) to `.repo-private` in the local memory folder so it stays on Dan's Mac only.
   - **If safe for the repo:** Run `scripts/sync-memory-to-repo.sh` (which runs the secret scanner and rebuilds `Docs/memory/`), then push with `scripts/git/safe-push.sh -m "Sync memory: <short topic>" -- Docs/memory` (plus any edited shared files like `AGENTS.md`).
3. **Confirm briefly in chat:** Tell Dan in one plain-English line what lesson was saved and whether it was kept local-only or synced for all AIs.

## 7. Core Guardrails (Always Active)

- **Protect Claude and Codex (`protect-codex-and-other-ais`):** Before any machine-level path, symlink, config, or hook change, verify it does not break Claude Code or Codex. Never turn on Codex fast mode (`service_tier="priority"`) without asking Dan first.
- **No secrets or private media in git:** Never commit personal photos, videos, credentials, or private docs to this public repository.

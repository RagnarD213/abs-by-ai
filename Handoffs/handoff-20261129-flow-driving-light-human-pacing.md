# Handoff: Restore Google Flow Driving in Chrome with Lighter, Human-Like Pacing

**Date:** 2026-11-29  
**Owner:** Claude (shared repo rules, runbooks, memory, and Claude global rules) + Codex (Codex global rules)  
**Priority:** Normal (keeps Flow production moving safely while Dan transitions Flow to a separate Google account)

## Goal

Explicitly confirm and restore **Google Flow driving in Chrome** for both **Claude** and **Codex**, while adding temporary **light, slow, human-like pacing guardrails** until Dan moves his Google AI / Flow subscription to a separate, dedicated Google account.

Keep the existing `no-google-subscription-from-third-party-apps` rule **100% intact**: Claude and Codex still must **never** invoke `agy`, `gemini` CLI, `gemini.sh`, or any Google/Antigravity OAuth proxy or wrapper.

## Exact Pacing Rule to Install

**Rule title:** `Google Flow in Chrome: light, human-like pacing until moved to a separate Google account (Dan, 2026-11-29)`

Requirements while Flow is on Dan's primary Google account:
1. **Allowed:** Claude and Codex may drive Google Flow (`flow.google.com`) in Dan's already-signed-in Chrome browser for video clips and images (`FLOW-RUNBOOK.md`, `FLOW-IMAGE-RUNBOOK.md`), preserving `veo-subscription-first`.
2. **One agent, one tab at a time:** Never run multiple parallel `flow-veo` agents or concurrent Flow browser sessions at the same time (no 3-agent parallel bursts).
3. **Human-like pacing between actions:** Wait a natural pause (roughly 8–20 seconds, varied—not robotic fixed 0-second loops) between clip submissions and between downloads. Do not fire rapid-fire back-to-back submits or bulk download bursts.
4. **Smaller batches:** Keep each Flow run small (target 5–10 clips or frames per session, or split larger jobs into smaller chunks with real breaks in between).
5. **Strict safety stops:** Never automate Google login, password entry, account settings, or billing pages. If any CAPTCHA, identity check, or unusual security prompt appears, **stop immediately** and notify Dan—never try to click through or retry around it.
6. **Temporary scope:** These pacing limits protect Dan's primary Google account (Gmail, Drive, YouTube, Google Ads). Once Dan moves Flow to a separate, dedicated Google account, he can relax these pacing limits for that account.

## Files to Update

### Part A — Claude (run first)
1. Update `AGENTS.md` and `CLAUDE.md`: add the `Google Flow in Chrome: light, human-like pacing...` rule right under `Never call Gemini or Antigravity on Dan's Google subscription from Claude or Codex` (making clear that Flow in Chrome IS allowed under these pacing rules, while `agy` / `gemini` CLI / OAuth bridging stays banned).
2. Update `.claude/skills/_shared/veo/FLOW-RUNBOOK.md` (Section 5 and Section 6: replace "Submit the next clip right away; Flow runs several at once" with the single-agent, human-paced 8–20 s spacing and 5–10 clip batch cap while on Dan's main Google account).
3. Update `.claude/skills/_shared/blind-image/FLOW-IMAGE-RUNBOOK.md` (if present) with the same single-tab, human-paced spacing note.
4. Update `.claude/agents/flow-veo.md` (if present) so the background agent follows the pacing rule and never runs concurrently with another `flow-veo` agent.
5. Update local memory (`veo-subscription-first.md` and/or `no-google-subscription-from-third-party-apps.md`) and `~/.claude/CLAUDE.md` so the rule is consistent everywhere.
6. Run `scripts/sync-memory-to-repo.sh` and push with `scripts/git/safe-push.sh`.

### Part B — Codex (run after or alongside Claude)
1. Update `~/.codex/AGENTS.md` to confirm Google Flow in Chrome is allowed with the light, human-like pacing rules above (one tab/agent at a time, 8–20 s varied pauses, small 5–10 clip batches, stop immediately on any CAPTCHA or verification prompt) while keeping `agy` / `gemini` CLI / OAuth bridging strictly banned.
2. Confirm no Codex helper or automation script runs parallel Flow submissions or rapid-fire download loops.

## Done Looks Like

- `AGENTS.md`, `CLAUDE.md`, `FLOW-RUNBOOK.md`, `FLOW-IMAGE-RUNBOOK.md`, `flow-veo.md`, memory, `~/.claude/CLAUDE.md`, and `~/.codex/AGENTS.md` all clearly allow Flow driving in Chrome under the light, slow, human-like pacing rules while keeping `agy`/`gemini` CLI strictly forbidden.
- Remove this entry from `Handoffs/README.md` OPEN once both Part A and Part B are complete.

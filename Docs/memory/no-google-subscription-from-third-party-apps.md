---
name: no-google-subscription-from-third-party-apps
description: "11-29 standing rule: Claude and Codex never run agy, gemini CLI, gemini.sh or Google OAuth tokens/proxies on Dan's consumer subscription; never auto-launch Antigravity; API key or Vertex is fine"
metadata:
  type: feedback
---

Never call Gemini or Antigravity on Dan's Google subscription from Claude or Codex (Dan, 2026-11-29).

- **Forbidden:** from Claude Code, Codex, or any script they launch, never invoke `agy` (including `agy -p`), the `gemini` CLI, or any Antigravity/Gemini consumer OAuth token, proxy or wrapper. This includes `.claude/skills/_shared/gemini-cli/gemini.sh` (it runs `agy` on Dan's account) and anything that calls it, such as the Gemini step in `client-vsl/tools/delivery_gate.py`.
- **Never auto-launch an Antigravity session for Dan.** If a task belongs in Antigravity, write the handoff and let Dan start it himself inside the official Antigravity app.
- **Allowed:** Gemini through a paid Google AI Studio API key (`GEMINI_API_KEY`) or Vertex AI; Dan running Antigravity natively himself; Google Flow in Chrome (unchanged).
- This overrides every older rule, skill, memory, receipt or handoff that says to run `agy` or `gemini.sh`, including Gemini quality review, which now goes through the API key.

**Why:** Clause 6 of Google's Antigravity Additional Terms bans reaching Antigravity or Gemini CLI through third-party software, wrappers, proxies or outside coding agents. Breaking it has disabled access (permanent on a second offense) and puts Dan's whole Google account (Gmail, Drive, YouTube, Google Ads) at risk.

**How to apply:** need a Gemini answer, use `GEMINI_API_KEY` or Vertex; need Antigravity, write the handoff and Dan starts it. See [[gemini-agy-next-longform-greenscreen]], [[never-start-handoffs-yourself]], [[veo-subscription-first]].

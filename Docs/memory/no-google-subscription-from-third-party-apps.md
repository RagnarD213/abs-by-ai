---
name: no-google-subscription-from-third-party-apps
description: "11-29 standing rule: Claude and Codex never run agy, gemini CLI, gemini.sh or Google OAuth tokens/proxies on Dan's consumer subscription; never auto-launch Antigravity; use Codex instead, no paid API"
metadata:
  type: feedback
---

Never call Gemini or Antigravity on Dan's Google subscription from Claude or Codex (Dan, 2026-11-29).

- **Forbidden:** from Claude Code, Codex, or any script they launch, never invoke `agy` (including `agy -p`), the `gemini` CLI, or any Antigravity/Gemini consumer OAuth token, proxy or wrapper. This includes `.claude/skills/_shared/gemini-cli/gemini.sh` (it runs `agy` on Dan's account) (now retired).
- **Never auto-launch an Antigravity session for Dan.** If a task belongs in Antigravity, write the handoff and let Dan start it himself inside the official Antigravity app.
- **Use Codex instead, no paid API (Dan, 2026-11-29):** work that would have gone to Gemini from Claude, Codex or their scripts, including quality review, runs on Codex on the ChatGPT subscription. Do not swap in a paid Gemini API or Vertex. Dan running Antigravity natively himself is unchanged. Google Flow in Chrome stays allowed, under the light, human-like pacing limits in [[veo-subscription-first]] (one tab, 8-20 s varied pauses, 5-10 per run, stop on any CAPTCHA) until Flow moves to a separate Google account.
- This overrides every older rule, skill, memory, receipt or handoff that says to run `agy` or `gemini.sh`, or to send a Gemini quality review.

**Why:** Clause 6 of Google's Antigravity Additional Terms bans reaching Antigravity or Gemini CLI through third-party software, wrappers, proxies or outside coding agents. Breaking it has disabled access (permanent on a second offense) and puts Dan's whole Google account (Gmail, Drive, YouTube, Google Ads) at risk.

**How to apply:** a job that used Gemini goes to Codex, never a paid API; need Antigravity, write the handoff and Dan starts it. See [[gemini-agy-next-longform-greenscreen]], [[never-start-handoffs-yourself]], [[veo-subscription-first]].

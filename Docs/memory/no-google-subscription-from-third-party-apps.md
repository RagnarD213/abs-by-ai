---
name: no-google-subscription-from-third-party-apps
description: "12-11: Dan lifted the 11-29 agy ban; Claude/Codex may run the official unmodified `agy -p` as a subagent on his main account under Google's Dec 1 terms; gemini CLI, OAuth tokens, proxies, second accounts and paid Gemini API stay banned"
metadata:
  type: feedback
---

Dan, 2026-12-11: "Let's lift the November 29th rule." This replaces the 11-29 ban on calling Gemini or Antigravity from Claude or Codex.

- **Allowed:** official, unmodified `agy -p "<task>"` from Claude Code, Codex or their scripts, on Dan's main Google account, one complete task per call (a full video review, a contest entry). Neon work no longer needs Dan to paste a packet.
- **Still banned:** the `gemini` CLI and retired `gemini.sh`; reusing Antigravity/Gemini OAuth tokens outside the official runtime; patched `agy`, proxies or wrappers that make it a raw model endpoint; tight loops of tiny calls; a second/shared Google account for automation; paid Gemini API or Vertex.
- One `agy` job at a time per Mac. Stop everything and tell Dan on any Antigravity warning or suspension notice (one appeal, then permanent).

**Why:** Google rewrote Antigravity Additional Terms clause 6 on 2026-12-01. Permitted: "calling it as a tool or subagent from another harness" and "using the Antigravity CLI in headless mode". Penalty is Antigravity-only suspension with appeal, "no impact on your broader Google account". The viral whole-account bans were fraud-signal false positives, reversed. Google's forum says concurrent accounts on one host look like pooling, so a second account is riskier, not safer.

**How to apply:** Gemini/Neon steps run via `agy -p`; interactive Antigravity handoffs still wait for Dan ([[never-start-handoffs-yourself]]). Flow pacing unchanged ([[veo-subscription-first]]). Review routing: [[cross-family-video-reviews]].

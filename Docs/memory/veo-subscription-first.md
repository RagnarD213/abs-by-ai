---
name: veo-subscription-first
description: "12-06 Option A: included Flow credits only via slow Flow Agent batching (veo.py flow-agent-prompt, 3-5 clips); metered video APIs stay blocked so $40/mo GCP developer credits pay the live Abs By AI app bill"
metadata:
  node_type: memory
  type: feedback
  modified: 2026-12-06
---

## Included Flow credits only via slow Flow Agent batching (Dan, 2026-12-06, Option A)

Standing rule for Antigravity, Claude, and Codex:
1. **Included Flow subscription credits only (`veo.py route` -> `flow`):** All AI video generation runs on Dan's existing included Google Flow credits. Always verify live visible balance and displayed credit cost before submitting; stop immediately if unclear, insufficient, or if payment/upgrade is offered.
2. **Preferred submission method: slow Flow Agent batching (3-5 clips):** Run `veo.py flow-agent-prompt JOBDIR --max 5` to build one locked batch prompt (Veo 3.1 Fast, exact START/END filenames, x1, silent video, never Quality unless `--dan-asked`), upload frames once into a fresh Flow project, pause 8-20 s, toggle Flow's built-in **Agent** ON, paste the single prompt, verify the queued tiles stay on Veo 3.1 Fast, and download slowly 1-by-1 (`veo.py collect`). Fall back to single-clip manual clicking (`FLOW-RUNBOOK.md` Section 3B) only if Flow Agent mis-pairs frames.
3. **Metered video APIs remain blocked (`ZERO_CASH_ONLY`):** Both `veo.py google-api` and `veo.py api` (Replicate) refuse closed. Dan confirmed on 2026-12-06 that his $40/month Google Developer Program GCP credits are reserved for the live **Abs By AI** app's Gemini API bill (which shares the billing account with prepaid auto-reload enabled) so video clips never drain the app's buffer or trigger a $50 card reload.

## Google AI subscription first for video and images (Dan, 2026-11-08)

Applies to both Claude and Codex, including exercise demos, editing, marketing and ad hoc generation.
- **Video:** always try Dan's existing Google AI subscription through Flow first. Check its current generation/export options and the actual result; an old note about Flow quality or resolution is not evidence that it fails now.
- **Images:** make an attempt through the Google AI subscription too. Keep required Codex subscription comparisons and blind picks; Codex's subscription remains a cost-saving alternative when needed.
- **Paid API fallback:** only after subscription generation actually fails for the requested asset, is unavailable/out of credits, or produces an output that fails the required quality checks. Save the attempt/result and specific failure before switching. A spending cap, an old API recipe, or the word "rush" alone does not skip the subscription attempt. Dan can explicitly override this rule for a particular job.
- Fallback stays within existing task/session spending limits. State the estimate, track actual spend and explain the fallback; ask only if the applicable authorization or cap does not cover it. No subscription upgrades or credit purchases are implied.
- This supersedes older Codex-only image routing, paid-1080p-first exercise recipes and rush-only API routing in skills, memory and unexecuted handoffs. Preserve required quality gates, source-blind reviews, real-photo pixels and existing approved assets. It does not change the live app's generation for visitors or narration/audio providers.


Dan, 2026-11-08: "we always use a Google AI subscription to save on costs for the video generation. We make an attempt to use it for the images and we only fall back to API if subscription generation fails ... for both Claude and Codex."

Procedure: `.claude/skills/_shared/veo/README.md`, `FLOW-RUNBOOK.md`, and `_shared/blind-image/FLOW-IMAGE-RUNBOOK.md`. Preserve START/END and motion gates, independent reviews, real-photo pixels and required blind comparison sets. Google Flow plan limits and export options must be checked live; old exercise-demo paid1080p recipes do not establish subscription failure. Live app visitor generation and narration providers stay outside this rule.

Veo Fast remains the default; use Quality only when Dan requests it by name. Keep the existing model/take comparison rules in the Veo README. This replaces the October 17/20 rush-only and ask-for-every-fallback rules; budget alone never skips subscription generation. Existing authorizations and caps still limit a paid fallback.

## Google Flow in Chrome: light, human-like pacing until moved to a separate Google account (Dan, 2026-11-29)

Standing rule for Claude and Codex. **Driving Google Flow (`flow.google.com`) in Dan's already signed-in Chrome is allowed**, for video clips and images, under the limits below. Google subscription first still applies. Flow itself remains Chrome-only. Use the official unmodified `agy -p` on Dan's main subscription for one complete task at a time per Mac (2026-12-11). Stop on any warning, suspension, verification or unusual activity on either Mac and tell Dan. No separate Gemini CLI, gemini.sh, token reuse, proxies, wrappers, tiny-call loops, alternate accounts, paid Gemini API or Vertex. Dan starts interactive handoffs.

- **One agent, one Flow tab at a time**, across Claude and Codex together. No parallel `flow-veo` agents or concurrent Flow browser sessions. If another is running, wait.
- **Human-like pacing:** pause about 8 to 20 seconds, varied (never a fixed or zero delay), between clip or image submissions and between downloads. No rapid-fire submits or bulk download bursts.
- **Small batches:** 5 to 10 clips or frames per run. Split larger jobs into chunks with real breaks between them.
- **Safety stops:** never automate Google login, password entry, account settings or billing pages. On any CAPTCHA, identity check or unusual security prompt, **stop immediately** and tell Dan. Never click through it or retry around it.
- **Temporary:** this protects Dan's primary Google account (Gmail, Drive, YouTube, Google Ads). Once Dan moves Flow to a separate, dedicated Google account, he can relax the pacing for that account.

Runbooks: `.claude/skills/_shared/veo/FLOW-RUNBOOK.md`, `.claude/skills/_shared/blind-image/FLOW-IMAGE-RUNBOOK.md`.

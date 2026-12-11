---
name: cross-family-video-reviews
description: "12-11 approved: independent video reviews run on the two model families that did NOT edit (Claude/GPT/Gemini); critical videos add Fable; one reviewer must watch+listen; replaces Fable reviewer trial"
metadata:
  type: feedback
---

Dan approved 2026-12-11: the editor's family never writes the independent review. Opus edit → Astra + Neon. Neon edit → Opus + Astra. Astra or Sol edit → Opus + Neon. Critical videos (client/SRM, VSL, upsell, website, paid ads, Dan's call) add Fable. At least one of Astra/Neon every time; short on Claude usage → drop routine Opus review first.

**Why:** Dan: same-model review, even a separate subagent, "tends to be less critical" and shares the editor's blind spots. Adding the editor's own model to "all three" costs Claude usage and creates conflicting notes for little gain.

**How to apply:** families are Claude (Opus, Fable), GPT (Sol, Astra), Gemini (Neon). Neon runs via official `agy -p` ([[no-google-subscription-from-third-party-apps]]). Tooling and a 2-video test (one long-form, one short) are in Handoffs 2026-12-11 cross-family-review build/test. Supersedes the Fable trial in [[fable-5-2-release]] and [[reviews-on-opus-5-5]] for routing.

---
name: cross-family-video-reviews
description: "12-11 approved: independent video reviews run on the two model families that did NOT edit (Claude/GPT/Gemini); critical videos add Fable; one reviewer must watch+listen; replaces Fable reviewer trial"
metadata:
  type: feedback
---

Dan approved 2026-12-11: the editor's family never writes the independent review. Opus edit → Astra + Neon. Neon edit → Opus + Astra. Astra or Sol edit → Opus + Neon. Critical videos (client/SRM, VSL, upsell, website, paid ads, Dan's call) add Fable. At least one of Astra/Neon every time; short on Claude usage → drop routine Opus review first.

**Why:** Dan: same-model review, even a separate subagent, "tends to be less critical" and shares the editor's blind spots. Adding the editor's own model to "all three" costs Claude usage and creates conflicting notes for little gain.

**How to apply:** families are Claude (Opus, Fable), GPT (Sol, Astra), Gemini (Neon). Neon runs via official `agy -p` ([[no-google-subscription-from-third-party-apps]]). Tooling and a 2-video test (one long-form, one short) are in Handoffs 2026-12-11 cross-family-review build/test. Supersedes the Fable trial in [[fable-5-2-release]] and [[reviews-on-opus-5-5]] for routing.

## December 11, 2026 blind test · results only

3 Ways To Lose Fat Without Losing Muscle (DS-51 R1) and I'm 41. If I Were 25 Again, This Is Exactly How I'd Get In Shape (RO-40 R6). All eight verdicts matched Dan's hold. Against 5 + 13 feedback issues, the approved routine pairs caught 6/18 fully, 0 partly, with 18 verified extras and 2 false alarms. Adding Fable yielded 8 full, 5 partial, 23 extras and 3 false alarms. All four yielded 8 full, 5 partial, 27 extras and 4 false alarms. Seven extras remain subjective. Individual full/partial counts were Neon 6/0, Astra 5/1, Fable 5/6, Opus 3/0. Astra and Neon both caught both spoken restarts. Only Fable flagged the silent tail.

Recommendation pending Dan's decision, no routing change. Keep critical Fable and test Fable + Neon against Opus + Neon on more GPT edits. That pair matched the full panel on Dan's feedback here, but the long-form edge was one full catch. Adding the fourth reviewer found two clicks and two subtitle timing faults beyond the critical trio. Several preferences were new or reversed the old brief. Fable read all long-form sheets but only part of the written references.

M6 scorecard http://127.0.0.1:24611/ and local evidence in each tested round under xreview/test-20261211. DS-51 and its rejected shots were explicitly named in the shared rules and Shorts checklist. The test removed that answer from private reference copies. The 679 MB long-form exceeded Astra's 512 MiB tool limit. A fresh pass used two overlapping packet-verified stream copies. Neon reported eleven sections. The four Claude passes used 2.16M tokens excluding cache reads. Compare provider figures separately.

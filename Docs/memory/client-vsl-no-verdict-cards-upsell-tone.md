---
name: client-vsl-no-verdict-cards-upsell-tone
description: "Client VSL and upsell editing (2026-12-09): ban static text-heavy verdict cards in favor of clean product shots and animated motion graphics; use positive reassuring upsell music (never solemn/eerie FE tracks); inherit exact latest FE assets and ban rejected FE clips; get micro-approval before full re-renders"
metadata:
  node_type: memory
  type: feedback
  modified: 2026-12-09T15:22:00Z
---

Lesson learned 2026-12-09 after an agency client stopped watching an Upsell 1 Draft 1 at minute 3 because it repeated issues already corrected on the front-end VSL and leaned on text-heavy static cards. Dan: "Let's do a review page for critical items like music and get micro-approval for everything before doing another re-render. Improve our editing skills so we aren't disappointing clients with our edits like this again."

**Five hard rules for every client VSL and upsell edit:**
1. **No static text-heavy "verdict cards" (AI default look):** Never turn ordinary script beats (order confirmations, shipping banners, ingredient intros, price surges, daily checklists, stockouts, guarantee summaries) into repetitive white or dark cards packed with bullet points. Clients spot this immediately as AI editing. Use clean product visuals, split screens, and real animated motion graphics (animated graphs/charts, animated calendars/meters, clean icon motion, centered blurred-background text callouts).
2. **Upsell music and tone are NOT cold-traffic VSL tone:** Never blindly inherit solemn/sad piano or eerie/ominous front-end tension music into a post-purchase upsell. Upsells play right after a buyer checks out, so the default music must feel positive, uplifting, and reassuring (with light grounded urgency on scarcity beats, never horror/ominous). Confirm upfront with the client whether they want exact front-end pacing/density or a calmer, less busy, trust-focused upsell feel.
3. **Inherit the exact LATEST front-end visual assets:** Always extract and reuse the exact latest approved spokesperson intro card, latest approved callout style (for example, centered blurred-background text, color-matched to emotion, never red on "Congratulations"), latest brand palette, and exact client product bottles/capsules (never generic unlabeled bottles or wrong-color pills).
4. **Enforce cross-deliverable rejected-clip bans:** Scan every B-roll clip on upsells and later rounds against the client's complete front-end rejection history (`rejected-sources.json` and all prior feedback rounds) so an already-rejected clip can never reappear.
5. **Micro-approval review page BEFORE full re-render:** Whenever starting an upsell or recovering after client disappointment, ship one short interactive review page with playable clips for music options, intro card, callouts, clean product shots, key animated motion graphics, and a 30-second opening pacing sample. Lock every pick before rendering full multi-version masters.

**Where updated:** `.claude/skills/client-vsl/SKILL.md` and `.claude/skills/client-vsl/reference/ROUNDS.md` (mirrored to Antigravity plugin skills).
Related: [[client-micro-approvals-for-uncertain-edits]], [[client-ledger-gates-client-work]].

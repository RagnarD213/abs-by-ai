# Handoff: Design & Locally Build Lead Magnet Capture on SixPackAbs.com and AbsByAI.com (Codex)

Written 2026-12-11 by Gemini 4 Neon (High).
**Owner:** Codex GPT-6.3 Astra, High effort, Standard speed (M6).
**Start timing:** Start AFTER Dan reviews and approves Handoff 1 (`Handoffs/handoff-20261211-90-day-six-pack-blueprint-pdf.md`).
**CRITICAL DEPLOY HOLD:** Build, design, and test everything **LOCALLY / STAGING ONLY**. Do **NOT** deploy theme changes to live `sixpackabs.com` or modify live advertised landing pages on `absbyai.com` until Dan explicitly confirms his initial Google Ads review is approved and tells you to ship live.

---

## Goal

Using Dan's approved **90-Day Six-Pack Blueprint** PDF and approved opt-in copy from Handoff 1 (`Docs/lead-magnets/90-day-six-pack-blueprint/`):
1. Decide and design where the lead magnet opt-in should sit and what it should look like on **`sixpackabs.com`** (capturing the $55/day Google Ads engagement traffic already landing there) and **`absbyai.com`** (paired with the free AI Abs Preview).
2. Present phone-first (390px) and desktop (1440px) visual mockups + placement options to Dan for approval.
3. Once Dan approves the placement and design, code up the entire capture and delivery system locally across `sixpackabs/theme/sixpackabs-child/` and `absbyai.com` (`server.js` / frontend + Resend instant PDF delivery + Postgres `subscribers` storage) and verify end-to-end locally.

---

## Standing Rules & Constraints (Read First)

- **Codex marketing-copy exclusion (Dan, 2026-12-06):** Codex must NOT write or rewrite marketing copy for Dan. Use the exact approved headlines, bullets, CTA button text, and delivery email copy from `Docs/lead-magnets/90-day-six-pack-blueprint/optin-copy-approved.md` verbatim. If any copy string is missing or needs wording changes, flag it to Dan rather than inventing marketing text.
- **Phone-first design (`Docs/rules/design.md`):** Design at **390px mobile first**, then **1440px desktop**. Read `Docs/DESIGN_QUALITY_LESSONS.md` before designing. Open reviews phone-first.
- **Google Ads review protection:** `sixpackabs.com` cleared `Compromised Site` and `Unreliable Claims` on 2026-12-02 (`Docs/SIXPACKABS_ADS_REMEDIATION_20261129.md`). Keep placement clean, non-intrusive (no spammy full-screen popups that trigger Google Ads intrusive-interstitial/destination flags), and **DO NOT deploy to live `sixpackabs.com` until Dan confirms his initial Google Ads review has passed.**
- **Existing site architecture:** Read `Docs/SIXPACKABS_SITE.md` before editing the `sixpackabs-child` theme. Note that live WordPress deploys use the theme ZIP workflow + cache purge + `sixpackabs/url-check.sh https://sixpackabs.com` (219/219 HTTP 200), and WordPress.com MCP cannot deploy theme code.
- **No ManyChat:** ManyChat was canceled 2026-12-11. Do not add ManyChat hooks or copy.
- **Git pushes:** Main folder pushes use `scripts/git/safe-push.sh` only, and never deploy live changes Dan asked to hold.

---

## Context & Existing Wiring

- **Current email list (2026-12-11):** Only 63 real external emails total (29 active `subscribers`, 39 `users`, 5 overlap). Only 12 real subscribers ever opted in from `sixpackabs.com` despite $55/day of Google Ads traffic pointing there, and only 8 from the free AI Abs Preview (`analysis`).
- **Existing backend capture (`server.js`):**
  - `POST /api/subscribe` already writes to Postgres `subscribers` (columns: `email`, `source`, `subscribed_at`, `unsubscribed`, `excluded`, etc.) with CORS open for `sixpackabs.com`.
  - Resend is already configured on Railway (`RESEND_API_KEY`, `MARKETING_FROM=Dan from Abs by AI <dan@absbyai.com>`, `WELCOME_ENABLED=true`, working 1-click `/api/unsubscribe`).
- **Inputs from Handoff 1:**
  - `Docs/lead-magnets/90-day-six-pack-blueprint/90-day-six-pack-blueprint.pdf`
  - `Docs/lead-magnets/90-day-six-pack-blueprint/optin-copy-approved.md`

---

## Execution Plan

### Phase 1: Placement & Visual Design (Wait for Dan's Approval Before Coding)
1. Inspect the current `sixpackabs/theme/sixpackabs-child/` homepage, video page (`single.html` / `spa_video`), and article templates, plus `absbyai.com` homepage and free AI Abs Preview flow.
2. Propose concrete placement for both sites:
   - **`sixpackabs.com`:** Clean above-the-fold or directly-below-hero opt-in card on the homepage (catching the $55/day ad traffic), plus a compact inline card on `spa_video` / article pages.
   - **`absbyai.com`:** Clean placement for the Blueprint opt-in and (only if Dan approves in review) an optional/gated email capture step tied to receiving the free AI Abs Preview + Blueprint PDF by email.
3. Build local HTML mockups / preview page served via `.claude/skills/_shared/review_server.py`, rendered and visually audited at **390px phone** and **1440px desktop** (checking contrast, tap targets, spacing, PDF preview mockup graphic, and zero overflow).
4. Stop and present the placement plan + phone-first & desktop preview page to Dan for approval.

### Phase 2: Local Code Implementation & End-to-End Verification (After Dan Approves Phase 1)
1. **Host the PDF & wire instant delivery on `absbyai.com` (`server.js`):**
   - Serve the approved PDF at a clean static route (e.g. `/downloads/90-day-six-pack-blueprint.pdf` or signed/tracked link).
   - Extend `POST /api/subscribe` (or add a dedicated blueprint flag/source like `source: 'sixpackabs-blueprint'` / `'absbyai-blueprint'`) so submitting the form stores the subscriber in Postgres AND immediately triggers a Resend email using the approved delivery copy from `optin-copy-approved.md` (with direct PDF link + 1-click `/api/unsubscribe` + physical address).
   - Deduplicate cleanly so re-submitting still resends the PDF link without duplicating DB rows or resetting unsubscribes improperly.
2. **Code the UI locally on both sites:**
   - Update `sixpackabs/theme/sixpackabs-child/` templates & CSS locally (matching approved 390px + 1440px design) and build the local theme ZIP ready for post-review upload.
   - Update `absbyai.com` frontend locally behind a clean feature flag (e.g. `LEAD_MAGNET_ENABLED=false` by default in prod until Dan says go live).
3. **Verify locally:**
   - Automated tests for the new endpoint + Resend delivery payload (mocked + 1 real test send to Dan's test email if approved).
   - Screenshot verification at 390px and 1440px on local dev servers for both `sixpackabs.com` templates and `absbyai.com`.
4. **Stop before live deploy:** Deliver a clear summary + ready-to-run deploy checklist (`sixpackabs-child.zip` upload + cache purge + `url-check.sh`, and flipping `LEAD_MAGNET_ENABLED=true` on Railway) so Dan can greenlight deployment as soon as his initial Google Ads review passes.

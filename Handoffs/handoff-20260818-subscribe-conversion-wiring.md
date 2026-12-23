# Handoff: Wire the Google Ads "Subscribe" conversion (trial → paid membership)

**Date:** 2026-08-18
**Project:** Abs By AI
**Business goal this serves:** Profitability / marketing performance — makes membership revenue visible to Google Ads so the live Search campaign can eventually bid toward actual sales instead of free-tier signals.

## Objective

Make Google Ads register a conversion when a member's 7-day free trial converts to a PAID membership. That moment happens **server-side, from a Stripe `customer.subscription.updated` webhook, with no browser open** — which is why the `Subscribe` conversion action has sat Inactive with zero data forever. Fix the conversion action's settings, then build the wiring so the paid event actually reaches Google. The Search campaign is now ENABLED and spending (2026-08-18), so every paid conversion that goes unreported is attribution permanently lost.

## Current State

- **The `Subscribe` conversion action exists in Ads account 342-717-0837 but is Inactive and misconfigured:** Count: Every (should be One), 30-day click window (should be 90), "use the same value" (should be "use different values"). Nothing in the product ever fires it. It appears to be an auto-created goal never wired to a tag.
- **Click-id capture is SHIPPED and live (commit `72f5697`, 2026-08-17).** The client reads `gclid`/`gbraid`/`wbraid` from the landing URL at module top level into localStorage + a 90-day cookie (`AD_CLICK_KEY = 'absbyai_ad_click'`, `public/index.html` ~3300), and sends it on **signup and membership checkout**. The server validates (`/^[A-Za-z0-9_-]{1,200}$/`) and stores **latest-wins** on `users.ads_click_id` / `ads_click_at` via `recordAdClickId()` (`server.js` ~4172; call sites ~4202 signup, ~5314 checkout). A request with no id never clears a stored one; the write fails open.
- **The trial→paid moment lands in `syncSubscriptionState(sub)`** (`server.js` ~5551), called from the Stripe webhook on `customer.subscription.updated` / `.deleted` (~line 60). It blindly UPDATEs `membership_status` + `membership_period_end` by `stripe_subscription_id` — it does not currently detect the `trialing → active` transition.
- **iOS IAP memberships arrive separately** via the RevenueCat webhook (`POST /api/revenuecat/webhook`) and `POST /api/apple/sync`, setting `membership_source`. Those are also server-side paid events with no browser.
- **The two working client-side conversions are fine, don't touch them:** Free Generation Started (label `KqDxCMzl4dkcEJvEqLNE`, once-per-browser) and Trial Signup (label `AqLTCMnl4dkcEJvEqLNE`, value $20). Both fire through `fireAdConversion(label, opts)` (`public/index.html` ~3338), conversion id `AW-18361229851`.
- **Auto-applied recommendations are OFF** (Dan, 2026-08-18). Search campaign live; Demand Gen campaign deliberately untouched (audience-growth play — settled, do not repoint).

## Key Decisions Already Made

- **The mechanism is client-fire-on-return first, offline upload later.** Recorded in AI_COORDINATION.md (2026-08-17): the server exposes a pending-paid-sale flag; the client fires the conversion once when the member next opens the site/app, deduped **per subscription, not per browser**. Reason: it needs zero Google API credentials (no developer token, no OAuth) and gtag's own `_gcl_aw` cookie handles attribution for same-browser returns. The stored `ads_click_id` exists for the eventual upgrade to **offline conversion upload** (Google Ads API), which is the only route that survives a device/browser change — that upgrade is explicitly Phase B, not this task's blocker.
- **Count: One, 90-day click-through window, "use different values."** A membership is one sale per person; the funnel (click → free gens → trial → +7 days → paid) regularly outruns 30 days.
- **Don't gate the wiring on iOS attribution quality.** App WebViews won't hold the external browser's `_gcl_aw` cookie, so app-only members attribute weakly client-side. Fire anyway; the per-subscription dedupe makes it harmless, and Phase B fixes it properly.
- **Do not touch the Demand Gen campaign or the two live conversion tags.**

## Detailed Plan

1. **Ads UI first (2 min, can be done independently):** Goals → Conversions → `Subscribe` → settings: Count **One**, click-through window **90 days**, value **"Use different values for each conversion"** (default value ~$20 if a default is required). Read and record the action's **conversion label** (the `AW-18361229851/XXXX` send_to suffix) — the client code needs it. OPEN: if the existing action looks unsalvageable (wrong category/type), create a fresh "Membership Paid" action (category: Purchase) instead and record its label; either is fine, just be consistent.
2. **Server — detect the transition.** In `syncSubscriptionState` (`server.js` ~5551): before the UPDATE, read the row's current `membership_status`. When old status is `trialing` and `sub.status` is `active`, stamp a new column `paid_conversion_pending_at` (add via the `ADD COLUMN IF NOT EXISTS` pattern in `db.js`, alongside a `paid_conversion_fired_at`). Also stamp it in the RevenueCat webhook path when an Apple trial converts to paid (`membership_source = 'apple'`). Never re-stamp if `paid_conversion_fired_at` is already set — that is the per-subscription dedupe.
3. **Server — expose + acknowledge the flag.** Add the pending flag to whatever the client already polls on session restore (`/api/auth/*` restore / membership status response — reuse an existing response, don't add a poll). Add a small authed `POST /api/ads/paid-conversion-ack` that sets `paid_conversion_fired_at = NOW()` and clears the pending stamp. Ack only after the client reports the fire attempt; a fire into an ad-blocked browser still acks (accept the loss — Phase B recovers these).
4. **Client — fire on return.** On session restore, if the membership payload carries `paidConversionPending`, call `fireAdConversion('<Subscribe label>', { value: <plan value>, currency: 'USD' })` — value $19.99 monthly / $69.99 annual from the payload — then POST the ack. Do NOT use the `once:` localStorage dedupe as the primary guard (that's per-browser; the server flag is per-subscription and authoritative).
5. **Tests, matching the house pattern:** drive the real `server.js` over HTTP with pg-mem and Stripe/node-fetch stubbed **in the require cache** (a `globalThis.fetch` patch does not reach `server.js` — it binds `node-fetch` at line 4). Assert: trialing→active stamps pending once; a second `subscription.updated` doesn't re-stamp; ack clears and fire never re-arms; `.deleted` and `past_due` never stamp; RevenueCat trial→paid stamps; webhook still 200s if the stamp write throws (fail open — attribution must never break billing sync).
6. **Live-verify on absbyai.com:** deploy, then simulate the flow (a comp/test row flipped trialing→active via direct `DATABASE_URL` access — reversible row update, covered by standing auth) and confirm the browser fires exactly one conversion to the three Google endpoints (`performance.getEntriesByType('resource')` — the Browser pane's network reader misses these) with the right label + value, and the ack persists. Verify `/health` and a normal generation afterwards.
7. **Record + close out:** update AI_COORDINATION.md, check off the Rule-8 dashboard task, note in PostHog-watch terms: `Subscribe` should leave Inactive within days of the first real trial converting.
8. **Phase B (separate future task, do not start here):** offline conversion upload via the Google Ads API using `users.ads_click_id` — needs a developer token + OAuth; recovers cross-device and ad-blocked conversions. Write its own handoff when Phase A data shows the gap is material.

## Things to Avoid / Lessons Learned

- **The webhook must stay fail-open.** `syncSubscriptionState` keeps member access in sync; a conversion-bookkeeping error must never make it throw (same principle as `recordAdClickId`).
- **Don't fire Trial Signup's label for the paid event** — they are different funnel stages; mixing them corrupts both signals.
- **The Ads web UI has repeatedly wedged in Claude-driven tabs** (stuck `material-spinner`s; worse with two extension instances connected — check `list_connected_browsers`). If it wedges, get the conversion label another way or ask Dan to read it; don't burn the session clicking.
- **Numeric fields in the Ads UI need a blur to persist** — read-back verification gives a false pass (proven on audience durations, 2026-08-18). Re-open the saved settings to confirm 90/One/different-values actually stuck.
- **A 200 from a data endpoint is not proof** — verify state by re-reading, and verify the conversion on the wire (3 pings to 3 endpoints = 1 conversion, not 3).
- Bulk/structural Ads work goes through **Google Ads Editor**, but conversion actions are web-UI-only — Editor and bulk upload cannot touch them (verified 2026-08-17).

## Relevant Files & Locations

- `server.js` — webhook (~line 60), `syncSubscriptionState` (~5551), `recordAdClickId` (~4172), RevenueCat webhook, `MEMBERSHIP_PLANS`
- `db.js` — `ADD COLUMN IF NOT EXISTS` pattern for the two new columns
- `public/index.html` — `AD_CONVERSION_ID`/`fireAdConversion` (~3281–3390), `AD_CLICK_KEY` capture (~3300), session restore path
- Google Ads account `342-717-0837` → Goals → Conversions → `Subscribe`
- AI_COORDINATION.md — "Google Ads click-id capture — SHIPPED" entry (full context + the settled plan this executes)
- Secrets: `~/.absbyai-secrets.env` / Railway CLI (`DATABASE_URL` for the live-verify row flip)

## Model & Effort Recommendation

| Scenario | Recommendation |
|---|---|
| **If Claude usage is low right now** | Claude Sonnet 5, standard thinking |
| **If Claude usage is high / approaching a limit** | Codex current flagship, medium effort |

Routine multi-file build with a well-specified plan; the tricky parts (webhook transition detection, dedupe, fail-open) are fully specified above, so flagship Claude isn't needed. Escalate to Opus/extended only if the Stripe event ordering turns out messier than expected.

## Starter Prompt for the Next Task

> Execute `Handoffs/handoff-20260818-subscribe-conversion-wiring.md` — wire the Google Ads Subscribe conversion for trial→paid memberships. Read that handoff and the "Google Ads click-id capture — SHIPPED (72f5697)" entry in AI_COORDINATION.md first; the mechanism (server pending-flag + client fire-on-return, per-subscription dedupe) is settled — do not relitigate it. Start with step 1 (fix the Subscribe action settings in the Ads UI and read its conversion label), then implement steps 2–6 with the stubbed-provider HTTP tests before any deploy. Do NOT start Phase B (offline upload).

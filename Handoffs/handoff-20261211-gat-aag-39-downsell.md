# $39 one-unit downsell for Great Again T and All American Greens

December 11, 2026. Dan starts this in Codex on M6. Use GPT-6.3 Astra, High effort, Standard speed, or the newest available Astra at High. Project root is `/Users/danrrose/Projects/Claude/Projects/Abs By AI`.

## Dan's request

> Okay now give me a handoff to implement the $39 downsell for both Great Again T and All American Greens when someone declines the first upsell.

When Dan starts this handoff, implement and verify both funnels. No work has been implemented by the handoff author. This is independent of the Greens quiz schedule.

## Buyer experience

- Preserve Upsell 1 exactly, including 3 for $177, 6 for $199 and 9 for $299 and the current renewal choices. Anyone who accepts a pack continues directly to Upsell 2.
- Only after the buyer explicitly declines Upsell 1, show one short additional offer on the existing post-purchase screen. Great Again T buyers can add one extra Great Again T bottle. All American Greens buyers can add one extra All American Greens tub. Apply to both trial and single-purchase buyers already eligible for upsells. No offer before checkout, after other declines, on a failed card charge alone, or after the buyer has moved on.
- $39 USD once for one additional unit. Follow the existing upgrade tax and shipping treatment. Show the actual additional charge, quantity and one-time nature before the buyer accepts. No subscription checkbox or second checkout. Do not start, cancel, postpone, extend or otherwise change monthly shipments or the original order.
- Use the existing phone-first design and matching product assets. Keep the offer compact, with an explicit paid action and a clear decline. Reuse existing controls and factual order details. No new marketing copy, videos, scripts, contests or creative production.
- Confirmed purchase or explicit decline leads to Upsell 2, Eternal Burn AM + PM. Leave Upsells 2 through 4 and both base offers alone. On payment failure, preserve the original purchase, allow retry or decline, and reconcile any uncertain charge before accepting another payment. Preserve the final receipt and show the accepted item and amount exactly once.

## Implementation notes verified against the December 11 checkout code

1. Read AGENTS.md and the applicable project rules. Inspect Git and AI_COORDINATION.md. Check other owners' changes before editing. `gat-checkout.js` already had unrelated uncommitted changes. Preserve them. Use zero editing and rendering slots. Keep both Macs free of heavy work. Use hosted resources for substantial work and lightweight targeted text changes and checks on M6. No M2, external drives, video jobs or helper sessions.
2. Both `gat-offers.js` and `aag-offers.js` currently advance through 1, 2, 3, 4 and use 5 for completion. Both also have special subscription cancellation logic for a paid step 1. Keep the pack decline and downsell decision separate. A quantity-one option added to the pack selector would expose the discount too early and could cancel refills. Use a distinct persisted decision with its own identifier, separate from ordinary step numbers, and a server-controlled pending state. Return that state on status, refresh and retries. Preserve the existing flow for earlier orders, old clients and in-progress sessions. Never reopen a completed or bypassed offer.
3. Validate a paid base order, correct funnel, current session, explicit prior decline and eligibility on the server. Enforce the product, quantity one and 3900 cents there. Keep the existing session expiry, order locks and saved-card flow. Reuse existing Stripe invoice, authentication, tax and Shopify order handling. Give the downsell a stable purchase identity across double taps, timeouts and webhook retries. Verify paid amounts. A successful invoice must never produce a second charge or shipment. Use the correct single-unit Shopify variant, never a bundle or a test item in production.
4. Great Again T uses `gat-checkout.js`, `gat-offers.js`, `scripts/gat/build-upgrades.js` and `.claude/skills/design-sales-page/reference/gat-letter/live/gat-upgrades.js` plus its CSS. Check the embedded thank-you flow, preview, history, tax and receipt. Its UI currently treats a same-step response as still processing.
5. Greens uses `aag-checkout.js`, `aag-offers.js`, `scripts/greens-funnel/build_live.py`, `scripts/greens-funnel/live/aag-upgrades.js` and `live/aag-pay.js` under that same folder. Handle the pending decision before numeric step redirects, including preview and reload. Check the receipt totals, order emails, and purchase tracking. Preserve the separate quiz work. No changes to the locked prototype.
6. Track views, explicit declines and confirmed paid purchases separately for each downsell using existing analytics. Include the paid amount once in customer revenue without counting another new buyer. Keep these events distinct from acceptance of the original pack.

## Verification and delivery

For each funnel, exercise both types of base order. Test pack accepted, pack declined then $39 accepted, and both declined. Confirm each reaches Upsell 2 and the remaining flow finishes. Also cover a failed card and retry, additional authentication, duplicate submit, refresh, Back, stale requests, invalid quantity or amount, expired session and replayed payment notifications. Check exactly one additional unit, one $39 subtotal, correct tax and total, unchanged refill schedule, correct receipt and no shipment on decline. Verify the phone layout first at 390 px, then desktop at 1440 px.

Start with isolated tests. Inspect `scripts/gat/proof-upgrades.js` and `scripts/greens-funnel/test-aag-backend.js`. Use Stripe test mode and isolated Shopify fulfillment for transaction checks. The December 11 [Greens test report](/Users/danrrose/Projects/Codex/2026-12-11/greens-transaction-tests/Results.md) recorded a Shopify test order marked fulfilled and missing product mappings. Recheck current status. The existing Greens Stripe proof can write real Shopify orders. Isolate that path before running it. No real customer charges, supplier requests, shipments, customer emails or paid tests.

Preserve each funnel's current test/live mode and existing release controls. Implement in both even if one is still in test mode. Do not turn on a checkout, enable a disabled offer sequence, or activate missing fulfillment to ship this change. Verify single-unit mappings before exposing any live paid path. Follow the project delivery rules for scoped source changes, Railway and Shopify, with a rollback path. Verify the actual deployed versions without making a live purchase. If a dependency blocks one funnel, finish the other and report the exact gap.

Return separate results for both funnels, including working preview or verification links, what was tested, what is live or test-only, any unverified steps and the rollback method. Retire only this handoff's OPEN entry once executed.

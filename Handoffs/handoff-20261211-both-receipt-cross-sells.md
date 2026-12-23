# 5. Reciprocal cross-sells on both order confirmation pages

December 11, 2026. Dan starts this in Codex on M6. Use GPT-6.3 Astra, High effort, Standard speed, or the newest available Astra at High. Work in `/Users/danrrose/Projects/Claude/Projects/Abs By AI`.

Read AGENTS.md and applicable handoff, design, copy and deployment rules. Inspect Git and AI_COORDINATION.md before editing. The Great Again T checkout, offer logic and client files have concurrent edits. Preserve them. Coordinate with [the $39 downsell](handoff-20261211-gat-aag-39-downsell.md) and preserve the [scheduled Greens quiz](handoff-20261211-aag-quiz.md). Do not overwrite or deploy either task's staged work. Keep both Macs free of heavy work. Zero edit or render slots. Use lightweight text operations on M6 and hosted tools for substantial checks. No M2 work, external drives, local builds, Mac browser automation, parallel jobs, or media processing.

This is implementation only. Reuse approved assets, existing controls, factual product and order details. No new marketing writing, contests, video production or changes to campaigns. Preserve each funnel's current test and live settings.

## Dan's instruction

> For number 5 have it make cross-sells on all or both confirmation pages: the greens and the Great Again T

Implement both directions. Start after [handoff 4](handoff-20261211-gat-upsell4-greens.md) has finished its code changes so the two sessions do not edit the same receipt files concurrently. If activation of the Greens upsell is still waiting on product availability, proceed with the receipt work using the actual product identity available in each mode. This task does not own the fourth upsell.

## Placement and destination

| Confirmed order on shop.sixpackabs.com | Optional cross-sell | Existing sales presentation |
| --- | --- | --- |
| All American Greens at `/pages/greens-thank-you` | Great Again T | https://shop.sixpackabs.com/pages/great-again-t |
| Great Again T at `/pages/great-again-t-thank-you` | All American Greens | https://shop.sixpackabs.com/pages/greens |

Use the existing presentation and normal offer for the opposite product, as discussed for the Greens receipt. No new price was selected for these placements. The one-time $39 tub belongs to Great Again T Upsell 4. Do not copy that price onto a link to a different offer. Verify both actual routes and current offer availability. Do not bypass the presentation or force the purchase section open.

- On each successful final receipt, add one prominent, optional product block immediately below the confirmed order summary. Keep confirmation, amount paid, order details, support and account access clear and usable. Use approved product imagery, product name and existing presentation controls, phone first. No extra required step, forced redirect, popup or automatic video.
- A click opens the opposite product’s existing sales presentation. It must never charge a saved card or enroll anyone. Only the destination’s own explicit checkout can start a separate purchase. The original receipt must remain accessible, with no automatic return loop.
- Show the offer to eligible buyers including those who declined Upsell 4. Suppress it when that product has already been bought in the same purchase journey. On the Great Again T receipt use the real paid Greens item from handoff 4. A legacy Abs By AI purchase in position 4 is not a Greens purchase. Preserve access to the app for those buyers. If a cross-sell leads to another purchase, avoid immediately pitching the product the customer just came from. Use existing verified order history where available and a minimal same-session marker for the return path. Never transfer payment tokens, customer details or order IDs in destination URLs.
- Show only after payment confirmation and completion of any active upsell path. Cover buyers who see a receipt without going through offers. Never show on waiting, invalid, failed or missing-order screens, or over an active upsell. A broken or unavailable target must leave the original receipt usable. Stage and test both directions, but expose a public offer only when the destination can take and fulfill real orders. Release the two directions independently as ready.

## Source and verification

1. Great Again T embeds the upsells and receipt on one page. Inspect `.claude/skills/design-sales-page/reference/gat-letter/onepage.py`, `build_live.py`, `live/gat-pay.js`, `live/gat-upgrades.js` (especially `showReceipt()`), `scripts/gat/build-upgrades.js`, `gat-checkout.js` and `gat-offers.js`. Ensure the card never flashes before the offer flow has resolved and is not duplicated by redraws.
2. Greens has a separate thank-you page. Inspect `scripts/greens-funnel/build_live.py`, `scripts/greens-funnel/live/aag-pay.js` (paid receipt rendering), `aag-checkout.js` and `aag-offers.js`. Put the card in the confirmed receipt only. Change the maintained sources, preserve generated-page workflows and do not edit the locked prototype.
3. Track impressions, clicks and resulting paid purchases by direction through existing analytics. Preserve original ad attribution. Count a click only as a click. Deduplicate purchases on reload. Avoid changing Google Ads bidding, original order totals, subscriptions or purchase events.
4. Test both directions for trial and single orders, with offers accepted and skipped, including the $39 pack downsell when present. Specifically verify Greens accepted at Great Again T Upsell 4 hides the second pitch, Greens declined shows it, legacy app access still works, and back/reload cannot duplicate the card or charge. Verify no cross-sell on an invalid receipt. Check actual links, phone at 390 px first, desktop at 1440 px, and the return path after a separate purchase.

The [December 11 Greens checkout report](/Users/danrrose/Projects/Codex/2026-12-11/greens-transaction-tests/Results.md) recorded missing Greens product mapping and an automatically fulfilled Shopify test order. Verify the current state. Isolate test payments, Shopify orders, emails and supplier fulfillment. Do not charge real cards, contact customers, order inventory, trigger shipments or enable a test checkout for live payment.

Use the project’s scoped delivery rules. Preserve unrelated changes and back up the live files being changed. Verify main, any applicable Railway deployment, and the actual Shopify pages in their permitted modes. Avoid broad theme pushes and restore only your own changes if a live check fails. Complete every independent step if one part is blocked. Report working preview or verified page links, test results, what is live, what remains staged and why, and how to roll back. Remove only this handoff’s OPEN entry when complete.

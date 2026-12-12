# Great Again T fourth offer, December 12, 2026

The one-tub All American Greens offer is staged. Keep the current membership active. Shopify and Railway agree on the physical variant (68915171754306, ROC937, 1 tub). Shopify reports zero units available, no online sale and no fulfillment service at the only inventory location. The checkout app can check product availability, but only the store admin connection could inspect supplier locations. An automatically fulfilled test order did not establish supplier routing.

## Receipt integration

Both the GAT order summary and the offer status return paid items in history. Use this check to suppress a repeat offer, including when the buyer reopens the receipt without an offer token.

```js
const boughtGreens = order.history?.some(item =>
  item.state === 'done' && item.product_id === 'all-american-greens'
);
```

Use charged_cents for the actual USD amount including sales_tax_cents. Quantity is one. The original acquisition amount is unchanged. The separate browser event gat_greens_upgrade_paid carries only the incremental charge. The legacy fourth product is abs-by-ai-lifetime. Historical fourth-step records without a product are lifetime access.

## Activation and rollback

**Release hold.** Apply [Supplement upsells](rules/design.md#supplement-upsells-dan-2026-12-12) first. The original single-card preview is obsolete. Keep the membership in place until the long-form Greens page and its dedicated long-form video are in the buyer flow and verified. Only then can the other activation checks below qualify the replacement.

1. Verify positive online stock and Rocktomic fulfillment of ROC937 to the original US delivery address. Check the store's automatic fulfillment setting and supplier routing independently of the checkout. Keep tests isolated.
2. Verify live Stripe automatic tax setup and the supplement code for GAT_TAX_CODE_SUPPLEMENT. Test fixtures use a synthetic code.
3. Coordinate with the separate downsell owner before installing the thank-you section and upgrade script and stylesheet. The current builder includes their controls. Back up the current files and preserve concurrent changes. Verify the new page before enabling.
4. Only after those checks, GAT_GREENS_UPSELL=live:Rocktomic:ROC937 authorizes new presentations. The checkout checks sellability and the single tub mapping at presentation and before releasing a payment secret. The existing GAT mode and upsell switch still apply.
5. Roll back by unsetting GAT_GREENS_UPSELL. Leave settlement and receipt support deployed. Already bound products stay bound, outstanding paid invoices still reconcile and a buyer with an unavailable pending offer can decline. Reconcile uncertain Shopify orders by Stripe invoice tag before clearing a dispatch claim.

## Proof

Run scripts/gat/proof-upgrades.js and scripts/checkout/proof-extra-unit.js with Node and isolated pg-mem adapters. Run scripts/gat/proof-greens-ui.js with Playwright and Chrome on a hosted runner. The preview uses the approved Shopify image, no payment session and no supplier calls. The 390 and 1440 pixel screenshots use synthetic tax.

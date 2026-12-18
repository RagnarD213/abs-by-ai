# All American Greens checkout verification, December 16, 2026

Keep Greens in test mode. Advertising remains off. Rocktomic billing is confirmed. Unified Follow-ups owns the Shopify connection.

## Current installation

Application changes aa5c3766 and ee7a43e4 reached main and Railway. Shopify theme 196663869762 uses the three Greens scripts recorded in sixpackabs-shop-theme 047fe00 and 34f4b9b. Preserve the approved $47 offer after the pack decline. Shopify interprets the query key view as a template selector. Always exercise the compact aag_view links against actual storefront URLs, both order options and order summary. The earlier checkout report predates these changes.

Google Ads action 7948474222, All American Greens Purchase, is enabled as secondary. Dynamic USD amount equals the captured total today, with the order ID as transaction ID. No test revenue, campaign activation or bidding changes. Keep the launch flag false through final media tests.

The M6 evidence folder is /Users/danrrose/Projects/Codex/2026-12-16/greens-launch. See Results.md and proof/reconciliation.json. The deployed test orders were isolated from Shopify. See the December 17 receipt update below for the active storefront behavior.

## Physical iPhone passes, December 16

Safari 26.5 passed all four paths in an isolated checkout with real Stripe test invoices and automated payment methods. With Reader off the trial plus three tubs replaced monthly billing at $186.99, and the one-time order plus $47 totaled $144. With Reader on the $186.99 path retained the $67 plan, and declining every extra left the one-time purchase at $97. All four interrupted payments recovered without a duplicate. Seven invoices matched, both test subscriptions ended and all cards were detached. See iPhone.md in the M6 evidence folder. Reader was restored. The later receipt redesign in 51b4538e remains separate.

## Remaining work

* Rocktomic must supply the working Shopify route and stock. ROC937 and ROC930 singles, triples and sixes are at zero with no supplier service. Verify nine as six plus three, additional tubs, renewal routing, shelf life and automatic requests without dispatch. Eternal Burn AM and PM are at Supliful with inventory untracked. Shopify sellability alone cannot confirm available units.
* Verify the five final installed video paths, CTA timings, both plan choices and receipts on the two phones and four browsers. Keep All American Greens Upsell 1: Pre-Paid Packs in its authorized preview until released. The captioned instructions at 7:25 to 7:48 apply to subscribers. See DAN_DECISIONS.md.
* Only after launch authorization configure the Greens live keys and dedicated webhook, enable live offers, release the matched storefront build and check the public payment mode. Keep advertising separately gated. See the M6 report for the event list and launch checks.

## Automatic $47 receipt offers at launch, December 17

Dan chose two linked order numbers, a single updated confirmation and the original card and address. No further design review is needed. The linked offers are part of the checkout launch. The code checks stock on each eligible receipt and again on acceptance. A sold-out item hides until restocked. A buyer who already took Greens at step four must never see a second Greens pitch. Keep the original $47 single-product downsell and the $39 offers separate.

On December 17 Dan approved the [short receipt exception](rules/design.md#supplement-upsells-dan-2026-12-12). The active Shopify theme 196663869762 now has the tested aag-pay.js, gat-pay.js and gat-upgrades.js. All three downloaded files matched the release. [Hosted checks](https://github.com/RagnarD213/sixpackabs-shop-theme/actions/runs/50152773776) exercise both stock transitions and checkout launch conditions. The M6 backups, scoped installer and verification records are in /Users/danrrose/Projects/Codex/2026-12-17/receipt-activation. Only roll back from those assets if the current files match the installed release.

Railway production has AAG_RECEIPT_ADDON=live:gat:4700:DANIE-MV-6013 and GAT_RECEIPT_ADDON=live:aag:4700:ROC937. Leave these in place through the normal launch. No separate activation or pinned chat is needed. Remove the corresponding setting to pause one direction without losing paid receipts. Both checkout builders include the new receipt code. Preserve it when installing the live-mode checkout. Verify the supplier connection, automatic fulfillment routing, variant mapping, live keys, dedicated webhooks and open upsells as part of the normal launch. Greens remains in test mode until that launch. The stock check uses Shopify sellability for the untracked Great Again T bottle and requires a positive tracked count for the Greens tub.

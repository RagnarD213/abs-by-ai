# Abs By AI — Analytics Dashboard Handoff (June 10, 2026)

## What Was Built

A live analytics dashboard at **absbyai.com/analytics** that queries PostHog via a Railway-hosted Node proxy and displays business metrics in a single-screen layout.

## Stack

| Layer | Details |
|---|---|
| Hosting | Railway (project: `invigorating-liberation`, service: `abs-by-ai`) |
| Repo | `github.com/RagnarD213/abs-by-ai` — branch `main` auto-deploys to Railway |
| Analytics file | `analytics.html` in repo root |
| Proxy | `server.js` — Express app that proxies PostHog HogQL queries via `/api/posthog-query` and serves `analytics.html` at `/analytics` |

## Current Dashboard State

### Layout (single screen, `height: 100vh; overflow: hidden`)
1. **Header** — title, date range selector (7/30/90 days), refresh button
2. **Revenue & Performance row** (6 KPI cards): Visitors, Generations, Locked In, Lock-In Rate, Revenue, Profit
3. **Cost Breakdown row** (5 KPI cards): Generation Cost, Payment Processing, Product Cost, Shipping Cost, Total Cost
4. **Charts row 1**: Daily Visitors & Generations (bar), Lock-In Rate % (line)
5. **Charts row 2**: Daily Revenue & Profit (bar), Daily Cost Breakdown (stacked bar)

### PostHog Events Tracked — Current Status

| Event | Properties | Status |
|---|---|---|
| `$pageview` | — | ✅ Working — 10+ events in PostHog |
| `generation_created` | `cost_usd: 0.06` | ✅ Working — 8+ events, cost populates correctly |
| `generation_locked_in` | — | ✅ Working — fires when user clicks "Lock in this goal" |
| `purchase_completed` | `revenue`, `product_cost`, `shipping_cost` | ⚠️ Partially working — see below |

### Cost Calculation Logic

- **Generation cost** — `sum(cost_usd)` from `generation_created` events ✅
- **Payment processing** — auto-calculated in JS: `revenue × 0.029 + purchase_count × 0.30` (Stripe standard rate) ✅
- **Product cost** — `sum(product_cost)` from `purchase_completed` events ⚠️ See status below
- **Shipping cost** — `sum(shipping_cost)` from `purchase_completed` events ⚠️ See status below
- **Total Cost** — sum of all four above
- **Profit** — `Revenue − Total Cost`

---

## Unresolved Issue: Printify Cost Data Returns Zero

### What was done
`server.js` was updated so that the `purchase_completed` PostHog event is fired **after** Printify order creation, using `printifyData.total_price` and `printifyData.total_shipping` from the API response. Fallback also checks `printifyData.line_items[0].cost` and `line_items[0].shipping_cost`.

### What's happening
Printify's order creation endpoint returns `total_price: 0` and `total_shipping: 0` when the order is first created (status = `on-hold`/`pending`). Costs are apparently not calculated until the order is submitted to production. A test purchase of a $9 keychain confirmed this — the PostHog event received `product_cost: 0.0`, `shipping_cost: 0.0`.

**Logging is in place**: Railway logs now print `Printify order full response: {...}` on every purchase. To diagnose:
1. Place a test order
2. Check Railway logs → find `Printify order full response:`
3. Look for non-zero cost fields (any field names mentioning price, cost, shipping)

### Recommended fix options

**Option A (Simplest): Hardcode known costs in PRODUCT_CONFIG**

Add `printifyCost` and `printifyShipping` to each variant in `server.js`. These are fixed per Printify's catalog and rarely change. Get exact values from your Printify dashboard → Orders → any fulfilled order → cost breakdown.

```js
'acrylic_small': { blueprintId: 2675, printProviderId: 332, variantId: 147952, price: 900, printifyCost: 350, printifyShipping: 399 },
```

Then in the webhook handler, use these instead of the API response:
```js
const productCostUsd  = (variant.printifyCost    || 0) / 100;
const shippingCostUsd = (variant.printifyShipping || 0) / 100;
```

**Option B: Fetch order costs after a delay**

After Printify order creation, set a timeout (e.g. 30 seconds) and then GET `https://api.printify.com/v1/shops/{shop_id}/orders/{order_id}.json` to retrieve actual costs. Fire PostHog then. Requires storing the order ID and re-querying asynchronously.

**Option C: Use Printify's shipping estimate endpoint**

`POST /v1/shops/{shop_id}/orders/shipping.json` — can be called with address and line items to get a shipping cost estimate before order creation. Add this call in the webhook flow before firing PostHog.

Option A is the fastest to implement.

---

## Bug Fixed This Session: "More Dramatic" Button Not Clickable

**Root cause**: `adjustIntensity()` updated `state.effectiveIntensity` before making the API call. If the call failed (e.g. during Railway restart), the state still advanced. After 3 failed clicks, intensity reached 'max' and the function silently exited on the `newIdx === currentIdx` check.

**Fix applied** (in `index.html`):
- On API failure, `state.effectiveIntensity` reverts to its previous value
- `updateIntensityButtons()` disables "More dramatic" at max intensity and "More subtle" at min intensity — gives clear feedback instead of silent no-ops
- Buttons re-enable correctly after every attempt (success or failure)

---

## How to Deploy Changes

Edit files in the GitHub repo → push to `main` → Railway auto-deploys (~1-2 min).

**Via GitHub API** (if git lock files are stuck — known issue in this environment):
```bash
SHA=$(curl -s -H "Authorization: Bearer <TOKEN>" \
  "https://api.github.com/repos/RagnarD213/abs-by-ai/contents/<file>" | python3 -c "import sys,json; print(json.load(sys.stdin)['sha'])")

CONTENT=$(base64 -w 0 <file>)

curl -X PUT \
  -H "Authorization: Bearer <TOKEN>" \
  -H "Content-Type: application/json" \
  "https://api.github.com/repos/RagnarD213/abs-by-ai/contents/<file>" \
  -d "{\"message\":\"<commit message>\",\"content\":\"$CONTENT\",\"sha\":\"$SHA\"}"
```

Token is stored in memory: `abs-by-ai-github.md`

**Hard refresh after deploy**: Cmd+Shift+R — browser caches the HTML aggressively.

---

## Known Technical Notes

- **PostHog HogQL syntax**: use `toFloat(coalesce(properties.X, 0))` — not `toFloat64OrZero` or `toFloatOrZero`. `properties.revenue` is a reserved PostHog materialized Float64 column; custom properties are Strings.
- **Chart.js**: `maintainAspectRatio: false` + `.chart-wrap { flex: 1; position: relative; min-height: 0 }` is required for charts to fill flex containers.
- **Layout**: `height: 100vh; overflow: hidden` with flexbox. Adding new rows requires reducing `flex` weights on chart rows or removing a section.
- **Git lock files**: `.git/HEAD.lock` and `.git/index.lock` can get stuck in this dev environment. Use the GitHub API approach above to push without git CLI.

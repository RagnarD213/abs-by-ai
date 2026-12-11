# Handoff: Fix Great Again T Live Order Form Rate-Limit Bug & Audit All American Greens

**Date:** 2026-12-10
**Project:** Abs By AI / sixpackabs.com (`gat-checkout.js`, `aag-checkout.js`, Railway `abs-by-ai`)
**Business goal this serves:** Profitability & technical excellence (prevent paid ad traffic on Great Again T from hitting a site-wide 20-orders-per-10-minutes lock-out, and verify All American Greens is completely immune)

---

## Objective

Fix the production rate-limiter bug in `gat-checkout.js` where `express-rate-limit` runs behind Railway's reverse proxy with Express `trust proxy` intentionally disabled, causing all visitors to share **one global IP bucket** (locking out real buyers after 20 order attempts in 10 minutes across the entire site) and logging `ERR_ERL_UNEXPECTED_X_FORWARDED_FOR` `ValidationError` warnings. Audit `aag-checkout.js` and Railway production logs at the same time to confirm All American Greens has zero shared-bucket or `X-Forwarded-For` rate-limit issues.

---

## Current State

- **Bug confirmed in `gat-checkout.js` (live on Railway, taking real money):**
  - In `server.js`, global `app.set('trust proxy', ...)` is intentionally OFF (documented at `server.js:4190` and `server.js:6969`, because enabling it globally would alter other existing rate limiters).
  - In `gat-checkout.js` (line ~713 locally; around line 646 on `origin/main` commit `3201e815`), `limiter` is defined without a `keyGenerator`:
    ```js
    const limiter = (max, minutes) => rateLimit({ windowMs: minutes * 60000, max, standardHeaders: true, legacyHeaders: false,
      message: { error: 'Too many tries. Please wait a few minutes and try again.' } });
    ```
  - Because `trust proxy` is false, `req.ip` is Railway's internal proxy IP for every visitor, so **every buyer shares one bucket**:
    - `POST /api/gat/order`: `20` requests / `10` min site-wide!
    - `POST /api/gat/order/:id/offers`: `120` / `10` min site-wide
    - `GET /api/gat/order/:id`: `60` / `10` min site-wide
    - `POST /api/gat/order/:id/tracked`: `60` / `10` min site-wide
    - `GET /api/gat/account/:id`: `60` / `10` min site-wide
    - `POST /api/gat/account/:id/:action`: `20` / `10` min site-wide
  - Additionally, `createOrder` in `gat-checkout.js` currently records `{ ip: req.ip, ... }` (which saves Railway's proxy IP instead of the buyer's real IP in `gat_orders.ip`).
  - Railway production logs (`railway logs --service abs-by-ai`) actively emit `ValidationError: The 'X-Forwarded-For' header is set but the Express 'trust proxy' setting is false (default)` on requests hitting `gat-checkout.js`.
- **All American Greens (`aag-checkout.js`, commit `493ad374` on `origin/main`):**
  - Already patched during the initial build (lines 643-648 and line 681) with:
    ```js
    const clientIp = req => { const xff = String(req.headers['x-forwarded-for'] || '').split(',')[0].trim(); return xff || req.socket?.remoteAddress || req.ip || 'unknown'; };
    const limiter = (max, minutes) => rateLimit({ windowMs: minutes * 60000, max, standardHeaders: true, legacyHeaders: false,
      keyGenerator: clientIp, validate: false,
      message: { error: 'Too many tries. Please wait a few minutes and try again.' } });
    ```
    and passes `ip: clientIp(req)` to `createOrder`.
  - Still needs a full verification audit (all routes, unit test with multiple `X-Forwarded-For` IPs, and production Railway log check) per Dan's explicit instruction.
- **CRITICAL WORKING-TREE TRAP ON LOCAL DISK:**
  - Local `/Users/danrrose/Projects/Claude/Projects/Abs By AI/gat-checkout.js`, `gat-offers.js`, and untracked `gat-invoice-tax.js` currently contain **uncommitted Stripe Automatic Tax (`GAT_TEST_INVOICE_TAX`) edits from another session** (modified Dec 2 and Dec 10 16:53).
  - `origin/main` does NOT have those unfinished tax edits (`origin/main` has commit `3201e815`, `Brand Great Again T card updates as sixpackabs.com`).
  - **DO NOT accidentally commit or deploy the uncommitted `GAT_TEST_INVOICE_TAX` edits, and DO NOT discard/overwrite them on disk.**

---

## Key Decisions Already Made

- **Keep global `trust proxy` OFF in `server.js`:** Match the established pattern already used by `cartLimiter` in `server.js:6969` and `aag-checkout.js:645` (`keyGenerator: clientIp, validate: false`) instead of flipping Express `trust proxy` globally.
- **Also store real buyer IP in `gat_orders.ip`:** Pass `ip: clientIp(req)` into `createOrder` in `gat-checkout.js` so fraud/dispute logs record the buyer's forwarded IP instead of Railway's proxy IP.
- **Isolate the production push from local uncommitted tax work:** Apply the exact rate-limit fix cleanly on top of `origin/main` using a temporary detached git worktree so only the rate-limit fix + test deploy to Railway, AND cleanly apply the same small hunk to the local working tree `gat-checkout.js` (preserving the local tax diff intact) so local disk stays in sync.

---

## Detailed Plan

### Step 1: Audit Both Modules & Production Logs (Read-Only First)
1. Inspect `origin/main:gat-checkout.js` around `limiter` and `POST /api/gat/order`, and compare against local `gat-checkout.js` and `aag-checkout.js`.
2. Check every `rateLimit(...)` call in `gat-checkout.js`, `aag-checkout.js`, and any other checkout-adjacent route in `server.js` to confirm whether any other checkout endpoint lacks `keyGenerator: clientIp, validate: false`.
3. Capture current `railway logs --service abs-by-ai` showing the baseline `ERR_ERL_UNEXPECTED_X_FORWARDED_FOR` warnings.

### Step 2: Patch `gat-checkout.js` Safely (Preserving Uncommitted Local Tax Work)
1. In a clean detached git worktree checked out from `origin/main` (e.g., `/tmp/gat-ratelimit-fix`), edit `gat-checkout.js`:
   - Add `clientIp` helper:
     ```js
     // `trust proxy` is off app-wide, so the default key would be Railway's proxy and every buyer would share one bucket.
     // Key on the visitor's own forwarded address instead (same approach as cartLimiter in server.js and aag-checkout.js).
     const clientIp = req => { const xff = String(req.headers['x-forwarded-for'] || '').split(',')[0].trim(); return xff || req.socket?.remoteAddress || req.ip || 'unknown'; };
     ```
   - Update `limiter`:
     ```js
     const limiter = (max, minutes) => rateLimit({ windowMs: minutes * 60000, max, standardHeaders: true, legacyHeaders: false,
       keyGenerator: clientIp, validate: false,
       message: { error: 'Too many tries. Please wait a few minutes and try again.' } });
     ```
   - Update `POST /api/gat/order` handler from `{ ip: req.ip, ... }` to `{ ip: clientIp(req), ... }`.
2. Double-check `aag-checkout.js` in the same worktree:
   - Confirm `clientIp` handles multi-hop `X-Forwarded-For` (`"client, proxy1, proxy2"` -> first IP trimmed), missing header fallback, and is wired to every single `limiter(...)` route and `createOrder`.
   - Fix anything missing if found (none expected, since `493ad374` already added it).

### Step 3: Write & Run Automated Multi-IP Rate-Limit Regression Test
1. Add a focused, zero-network Node test (e.g. `scripts/gat/test-rate-limits.js`) that mounts BOTH `createGatCheckout(...).router()` and `createAagCheckout(...).router()` on an Express app (with `trust proxy` false, matching `server.js`) and verifies:
   - Sending 20 requests to `POST /api/gat/order` (or `GET /api/gat/account/test`) with `X-Forwarded-For: 203.0.113.10, 10.0.0.1` hits `429` on request #21 for `203.0.113.10`.
   - Request #1 from a second IP (`X-Forwarded-For: 198.51.100.20, 10.0.0.1`) is **NOT** rate-limited (returns non-429, proving separate per-visitor buckets).
   - Same exact multi-IP isolation check passes on `/api/aag/*`.
   - Zero `ValidationError` / `ERR_ERL_UNEXPECTED_X_FORWARDED_FOR` warnings emitted to stderr.
2. Also run existing offline unit proofs (`node scripts/greens-funnel/test-aag-backend.js`, `node --check server.js gat-checkout.js aag-checkout.js`) to confirm zero regressions.

### Step 4: Deploy to Railway & Verify Production Health
1. From the clean worktree, commit ONLY `gat-checkout.js` (plus `scripts/gat/test-rate-limits.js`, and `aag-checkout.js` only if any gap was found) and push `HEAD:main`. Clean up the temporary worktree.
2. Apply the same small `clientIp` + `keyGenerator` hunk cleanly to the local working tree `gat-checkout.js` without reverting or disturbing the existing uncommitted `GAT_TEST_INVOICE_TAX` edits.
3. Wait for Railway deployment (`railway deployment list --service abs-by-ai`) to show `SUCCESS`.
4. Verify live production endpoints:
   - `GET https://absbyai.com/api/gat/config` returns `mode: "live"`, `open: true` (do **NOT** submit a test card to live GAT!).
   - `GET https://absbyai.com/api/aag/config` returns `mode: "test"`, `open: true`, `upsells: true`.
   - Hit a safe read-only endpoint (`GET /api/gat/order/000000000000000000000000` -> 404, `GET /api/aag/order/000000000000000000000000` -> 404) and inspect `railway logs --service abs-by-ai` to confirm **zero** new `ERR_ERL_UNEXPECTED_X_FORWARDED_FOR` warnings appear after the deploy.

---

## Things to Avoid / Lessons Learned

- **NEVER submit a test card to Great Again T live checkout** (`/api/gat/order` is in Stripe LIVE mode!). Only run read-only `GET /api/gat/config` or invalid-ID `404` checks against production GAT, and run multi-request rate-limit proofs locally in Node.
- **NEVER commit or discard the uncommitted `GAT_TEST_INVOICE_TAX` edits** sitting on local disk in `gat-checkout.js`, `gat-offers.js`, and `gat-invoice-tax.js`.
- **NEVER enable global `app.set('trust proxy', 1)` in `server.js`**, because `server.js` deliberately keeps it off to avoid changing unrelated limiters.
- **Never run `git add -A`, `git pull --rebase`, or `git stash`** in `/Users/danrrose/Projects/Claude/Projects/Abs By AI`.

---

## Relevant Files & Locations

- **Great Again T backend:** `/Users/danrrose/Projects/Claude/Projects/Abs By AI/gat-checkout.js`
- **All American Greens backend:** `/Users/danrrose/Projects/Claude/Projects/Abs By AI/aag-checkout.js` (lines 643-648 & 681)
- **Server reference pattern:** `/Users/danrrose/Projects/Claude/Projects/Abs By AI/server.js` (`clientIp` at line 4195, `cartLimiter` at line 6971)
- **Existing AAG proof:** `/Users/danrrose/Projects/Claude/Projects/Abs By AI/scripts/greens-funnel/test-aag-backend.js`
- **Railway service:** `abs-by-ai` (`https://absbyai.com`)

---

## Model & Effort Recommendation

| Scenario | Recommendation |
|---|---|
| **Assigned by Dan (explicit)** | **Codex (current flagship model), medium effort** |
| **If Claude usage is low right now** | Codex (current flagship model), medium effort (surgical backend fix + multi-IP unit test + Railway deploy verification) |
| **If Claude usage is high / approaching a limit** | **Codex (current flagship model), medium effort** |

---

## Starter Prompt for the Next Task

> Read and execute `/Users/danrrose/Projects/Claude/Projects/Abs By AI/Handoffs/handoff-20261210-gat-aag-order-rate-limit-fix.md`.
>
> Fix the shared-bucket rate-limit bug in `gat-checkout.js` (where `express-rate-limit` runs with Express `trust proxy` off behind Railway, sharing 20 orders/10 min across all visitors) by keying limiters and order IP logging on `clientIp(req)` (`keyGenerator: clientIp, validate: false`), and audit `aag-checkout.js` to confirm All American Greens has no shared-bucket or `X-Forwarded-For` limiter bug.
>
> IMPORTANT: Local `gat-checkout.js` has another session's uncommitted `GAT_TEST_INVOICE_TAX` edits that are NOT on `origin/main`. Deploy cleanly from a detached git worktree off `origin/main` so you never commit unfinished tax work or lose local edits. Add a local multi-IP `X-Forwarded-For` unit test proving both `/api/gat/*` and `/api/aag/*` isolate visitors cleanly with zero `ERR_ERL_UNEXPECTED_X_FORWARDED_FOR` errors, deploy to Railway, and verify live logs and `/api/gat/config` + `/api/aag/config` (never submit a test card to live Great Again T).

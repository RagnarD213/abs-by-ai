# Resend Integration Blueprint (Rev 2): Great Again T + All American Greens Retention & Cart Recovery

Status: **LOCAL BLUEPRINT ONLY (GATED OFF, NOTHING DEPLOYED, NOTHING LIVE, NOTHING SENT)**
Date: 2026-12-27 (Rev 2: removed Day 23 billing reminder and all pre-bill reminder copy; expanded to 7 value/video post-purchase emails + 3 abandoned-checkout emails per brand = 20 emails total)
Scope: Backend architecture for automating the **7-email 30-day post-purchase value & stick-rate sequences** and **3-email abandoned-checkout recovery sequences** for **Great Again T (`gat`)** and **All American Greens (`aag`)** using the existing Railway Node/Postgres app (`server.js`, `gat-checkout.js`, `aag-checkout.js`, `member-emails.js`) and our verified Resend sending domain (`sixpackabs.com`).

---

## 1. Zero Billing Reminders Rule (Dan, 2026-12-27)

Per Dan's revision direction:
- **Zero billing reminders anywhere in this 20-email package.** The Day 23 pre-bill reminder email has been completely removed, and all pre-bill reminder wording, upcoming charge countdowns, and `{{first_charge_date}}` notices have been stripped from every post-purchase and abandoned-checkout email.
- **Note on existing checkout code (untouched today):** `gat-checkout.js` and `aag-checkout.js` currently contain an older built-in `reminderEmail()` sweep (`first_charge_at <= now + interval '8 days'`) from the Nov/Dec checkout builds. Nothing in those live files was modified. When Dan authorizes implementation of this package, he should confirm whether to also turn off that legacy `reminderEmail()` sweep (`GAT_LEGACY_BILLING_REMINDER_ENABLED=false` / `AAG_LEGACY_BILLING_REMINDER_ENABLED=false`) or keep it separate from this value sequence.

---

## 2. Safety Gates (All Default OFF)

No automated email may fire until Dan approves the revised copy, signs off on code implementation, and explicitly flips the environment flags on Railway.

| Railway Env Var | Default | What It Controls |
|---|---|---|
| `GAT_RETENTION_EMAILS_ENABLED` | `false` | Enables Great Again T 7-email post-purchase value & stick-rate sequence (Days 0, 3, 6, 10, 14, 20, 27). |
| `GAT_CART_RECOVERY_ENABLED` | `false` | Enables Great Again T abandoned-checkout capture + recovery (+1h, +24h, +72h). |
| `AAG_RETENTION_EMAILS_ENABLED` | `false` | Enables All American Greens 7-email post-purchase value & stick-rate sequence (Days 0, 3, 6, 10, 14, 20, 27). |
| `AAG_CART_RECOVERY_ENABLED` | `false` | Enables All American Greens abandoned-checkout capture + recovery (+1h, +24h, +72h). |
| `FUNNEL_EMAIL_ALLOWLIST` | `""` (empty) | Optional comma-separated list of test emails (for example `dan@sixpackabs.com,support@sixpackabs.com`). When non-empty, ONLY allowlisted addresses receive sends; all others log `dry_run_skipped`. |
| `FUNNEL_EMAIL_DRY_RUN` | `true` | When `true`, renders payloads and logs delivery plans without calling `https://api.resend.com/emails`. |

Existing test-mode protection from `aag-checkout.js` stays mandatory across both brands:
- If Stripe `MODE === 'test'` and not running a local fixture, any recipient other than `delivered@resend.dev` (or `+tag@resend.dev`) is suppressed and never hits Resend.
- No live Resend API calls happen if `GAT_RESEND_API_KEY` / `AAG_RESEND_API_KEY` is unset.

---

## 3. Verified Sender, Headers, and Compliance

The sending domain `sixpackabs.com` is already verified in Resend (`us-east-1`, verified 2026-11-19) with key `gat-orders-sixpackabs` stored in Railway `GAT_RESEND_API_KEY` (and used as fallback by `AAG_RESEND_API_KEY`).

- **From**: `Dan Rose | SixPackAbs.com <orders@sixpackabs.com>` (overrideable via `GAT_FROM` / `AAG_FROM`).
- **Reply-To**: `support@sixpackabs.com` (real monitored inbox; customer replies improve deliverability).
- **Physical Address Footer (CAN-SPAM, required on all emails)**:
  `SixPackAbs.com is owned and operated by Rose Digital Holdings LLC, 3520 Cavu Rd, Georgetown, TX 78628.`
- **Unsubscribe & Transactional Boundary**:
  - **Transactional (always sent on order)**: Day 0 Order Confirmation (`gat-post-1` / `aag-post-1`), plus existing Renewal, Cancel, Failed-Payment, and Upgrade receipts.
  - **Value / Coaching & Cart Recovery (honor one-click unsubscribe + `funnel_email_suppressions`)**: Days 3, 6, 10, 14, 20, 27 value & video emails (soft "Stop tips and videos (order notices continue)" link) and all 3 Abandoned-Checkout Recovery emails (full `List-Unsubscribe` + `List-Unsubscribe-Post: List-Unsubscribe=One-Click` headers and footer link).
- **Privacy Guard (Google Ads Health Policy)**: Never include quiz answers, health conditions, or PII in URL query strings, UTM parameters, or Resend tags.

---

## 4. Collision Prevention & Suppression Rules

1. **Day 0 (`gat-post-1` / `aag-post-1`)**: When `*_RETENTION_EMAILS_ENABLED=true`, upgrade `confirmationEmail()` in place inside `gat-checkout.js` / `aag-checkout.js` using the existing atomic `email_sent_at` claim so buyers receive ONE clean Day 0 order confirmation (never two).
2. **Days 3, 6, 10, 14, 20, 27 (`*-post-2` through `*-post-7`)**: Driven by the new durable sequence module (`funnel-emails.js`) using the Postgres ledger below, running on a 10-minute sweep loop in `server.js`.
3. **Who receives the value & video sequence (Days 3 through 27)**:
   - **Trial buyers (`option = 'trial'`)**: Receive all 7 emails unless cancelled or unsubscribed.
   - **One-time `$97` buyers (`option = 'single'`)** and **Upsell 1 Prepaid Pack buyers**: Because there are ZERO billing reminders in Days 3 through 27, these buyers can ALSO receive Days 3 through 27 value tips & videos so they take their supplement consistently and get great results (Day 0 swaps only the receipt total line from `$9.99` to `$97.00`).
   - **Early cancellations (`canceled_at IS NOT NULL` without `replaced_at`)**: Suppress remaining post-purchase coaching emails.
   - **AAG Backorder Mode (`AAG_BACKORDER_DELAY` set or `AAG_TRIAL_DAYS > 30`)**: Day 0 injects the exact backorder shipping notice via `{{shipping_eta_note}}`. Days 3 through 27 anchor off fulfillment/shipment confirmation (or `first_charge_at - 27d` etc.) so we never send Day 3 "your tub is landing" before the batch ships.
4. **Abandoned Cart Suppression (`+1h`, `+24h`, `+72h`)**:
   - Before every send, verify zero `status = 'paid'` orders exist for `lower(email)` in `{brand}_orders` since `cart.created_at - 1 hour`. If paid, mark `status = 'recovered'` and stop immediately.
   - Dedupe same `(brand, lower(email))` within 14 days so repeat checkout visitors are never spammed.
   - Suppress any address in `funnel_email_suppressions` (unsubscribed, bounced, complained).

---

## 5. Proposed Postgres Schema (Additive, Isolated Tables)

Modeled directly on `member-emails.js` (5-minute lease + Resend `Idempotency-Key` + 23-hour dedupe safety ceiling):

```sql
-- 1. Abandoned checkout lead capture (populated only when *_CART_RECOVERY_ENABLED=true)
CREATE TABLE IF NOT EXISTS funnel_abandoned_carts (
  id TEXT PRIMARY KEY,
  brand TEXT NOT NULL CHECK (brand IN ('gat', 'aag')),
  mode TEXT NOT NULL CHECK (mode IN ('test', 'live')),
  email TEXT NOT NULL,
  first_name TEXT,
  option TEXT NOT NULL DEFAULT 'trial',
  resume_url TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'open' CHECK (status IN ('open', 'recovered', 'completed', 'unsubscribed', 'expired')),
  step INTEGER NOT NULL DEFAULT 0, -- 0=+1h, 1=+24h, 2=+72h, 3=done
  next_at TIMESTAMPTZ NOT NULL,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE INDEX IF NOT EXISTS funnel_abandoned_carts_due
  ON funnel_abandoned_carts (brand, mode, status, next_at);
CREATE INDEX IF NOT EXISTS funnel_abandoned_carts_email
  ON funnel_abandoned_carts (brand, lower(email), created_at DESC);

-- 2. Durable send ledger (covers Days 3/6/10/14/20/27 post-purchase AND +1h/+24h/+72h cart recovery)
CREATE TABLE IF NOT EXISTS funnel_email_deliveries (
  send_key TEXT PRIMARY KEY,        -- e.g. "gat/post/day10/<order_id>" or "aag/cart/h24/<cart_id>"
  brand TEXT NOT NULL CHECK (brand IN ('gat', 'aag')),
  sequence TEXT NOT NULL CHECK (sequence IN ('post_purchase', 'abandoned_cart')),
  step_id TEXT NOT NULL,            -- e.g. "gat-post-4", "aag-cart-1"
  recipient_email TEXT NOT NULL,
  ref_id TEXT NOT NULL,             -- order_id or cart_id
  payload JSONB NOT NULL,           -- frozen payload for Resend Idempotency-Key retries
  lease_until TIMESTAMPTZ,
  first_attempt_at TIMESTAMPTZ,
  sent_at TIMESTAMPTZ,
  provider_id TEXT,
  blocked BOOLEAN NOT NULL DEFAULT false,
  last_error TEXT,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE INDEX IF NOT EXISTS funnel_email_deliveries_ref
  ON funnel_email_deliveries (brand, ref_id);

-- 3. Global opt-out and Resend webhook bounce/complaint suppression list
CREATE TABLE IF NOT EXISTS funnel_email_suppressions (
  email_lower TEXT PRIMARY KEY,
  reason TEXT NOT NULL,             -- 'unsubscribe_cart' | 'unsubscribe_tips' | 'bounce' | 'complaint'
  brand TEXT,                       -- NULL = all brands
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
```

---

## 6. Abandoned-Checkout Capture Hook (Frontend + API)

Today, `gat-pay.js` and `aag-pay.js` only POST to `/api/{gat|aag}/order` on form submit. When Dan approves turning on cart recovery:
1. **Frontend (`gat-pay.js` / `aag-pay.js`)**: On `blur` of `#op-email` (once regex-valid), send one non-blocking `POST /api/{gat|aag}/checkout-lead` with `{ email, firstName, option }` (never phone, address, card data, or quiz answers). Also automatically enroll `status = 'pending'` rows in `gat_orders` / `aag_orders` after 60 minutes if still unpaid.
2. **Backend Endpoints (`funnel-emails.js`, mounted in `server.js`)**:
   - `POST /api/:brand/checkout-lead`: Origin-checked (`shop.sixpackabs.com`), rate-limited (10/10 min per IP). No-op when `*_CART_RECOVERY_ENABLED !== 'true'`.
   - `GET / POST /api/funnel-emails/unsubscribe?e=<b64>&scope=<cart|tips>&k=<hmac>`: HMAC-signed one-click unsubscribe (RFC 8058).
   - `POST /api/funnel-emails/resend-webhook` (optional Phase 2): Auto-suppresses bounces and complaints.

---

## 7. Exact Timing Schedule (20 Emails Total)

| Sequence | Step ID | Timing | Trigger Logic |
|---|---|---|---|
| Post-Purchase | `*-post-1` | Day 0 (Immediate) | Fires inside `sendOrderEmail()` on `invoice.paid` (`kind = 'first'` or `'single'`). |
| Post-Purchase | `*-post-2` | Day 3 | `paid_at + interval '3 days'` (7-second daily routine + consistency trick). |
| Post-Purchase | `*-post-3` | Day 6 | `paid_at + interval '6 days'` (GAT: Whole Eggs swap; AAG: `$4` Daily Salad video). |
| Post-Purchase | `*-post-4` | Day 10 | `paid_at + interval '10 days'` (GAT: Sleep & Cortisol video; AAG: Salad Dressing + Corvette video). |
| Post-Purchase | `*-post-5` | Day 14 | `paid_at + interval '14 days'` (GAT: Low-Carb Trap + 5x Zinc; AAG: 2 p.m. Slump + BPA swap). |
| Post-Purchase | `*-post-6` | Day 20 | `paid_at + interval '20 days'` (GAT: Over-40 Lifting video; AAG: Sleep & Energy video). |
| Post-Purchase | `*-post-7` | Day 27 | `paid_at + interval '27 days'` (GAT & AAG: Months 2 to 3 compounding + 5-Minute Daily Habit video). |
| Cart Recovery | `*-cart-1` | +1 Hour | `created_at + interval '1 hour'` if still unpaid and not suppressed. |
| Cart Recovery | `*-cart-2` | +24 Hours | `created_at + interval '24 hours'` if still unpaid. |
| Cart Recovery | `*-cart-3` | +72 Hours | `created_at + interval '72 hours'` if still unpaid. |

---

## 8. Rollout & Verification Checklist (Only After Dan Approves)

1. **Copy approval**: Dan reviews the 20 revised emails in the visual summary artifact and confirms whether to also disable the legacy 7-day `reminderEmail()` sweep in `gat-checkout.js` / `aag-checkout.js`.
2. **Code PR (still gated OFF)**: Implement `funnel-emails.js`, wire into `gat-checkout.js`, `aag-checkout.js`, and `server.js` with all flags defaulting to `false`, plus unit tests proving flag-off no-op, paid-order cart suppression, idempotency across retries, zero billing-reminder copy, and zero em/en dashes.
3. **Allowlist inbox QA**: Deploy with `FUNNEL_EMAIL_ALLOWLIST=dan@sixpackabs.com`, send all 20 test emails, verify in Gmail desktop + iPhone Mail.
4. **Live flip**: Clear allowlist, set `FUNNEL_EMAIL_DRY_RUN=false`, flip `GAT_*` / `AAG_*` flags to `true` when each funnel is ready.
5. **Instant Rollback**: Set any `*_ENABLED=false` in Railway; sweeps immediately stop with zero code redeploy.

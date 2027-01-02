// All American Greens one-page order form (shop.sixpackabs.com/pages/greens-order) and its post-purchase offers.
//
// Modeled on the Great Again T order form, but fully separate: its own Railway settings (AAG_*), its own Stripe
// webhook (/api/aag/stripe-webhook), its own tables (aag_*), its own Stripe prices (lookup keys aag_*). Unset Stripe
// keys switch it off. It never reads or writes anything belonging to Great Again T or Abs By AI members, except the
// lifetime-access grant that server.js hands in for Upsell 4.
//
//   free month  = a Stripe subscription at $67 every 30 days with a 30-day trial, plus a $9.99 shipping line on the
//                 first invoice. Charged today: $9.99. First $67 charge: 30 days later.
//   one tub     = a single $97 invoice, card saved for the one-click offers.
//
// Every charge goes through a Stripe invoice so the card statement reads SIXPACKABS.COM. Live invoices create Shopify
// orders. Test invoices stay inside the checkout database and cannot reach the warehouse.
//
// Configuration (Railway variables):
//   AAG_STRIPE_SECRET_KEY, AAG_STRIPE_PUBLISHABLE_KEY, AAG_STRIPE_WEBHOOK_SECRET   test keys = test mode
//   AAG_SHOPIFY_SHOP / _CLIENT_ID / _CLIENT_SECRET   (fall back to the GAT_SHOPIFY_* app "gat-order-sync")
//   AAG_SHOPIFY_VARIANT_ID         All American Greens, one tub (required before live)
//   AAG_UPSELL_EB_AM_VARIANT_ID, AAG_UPSELL_EB_PM_VARIANT_ID, AAG_UPSELL_ACV_VARIANT_ID   single units (required before live)
//   AAG_PACK_VARIANTS              optional JSON {"1:6":["<6-tub pack variant>"],"2:3":["<AM 3>","<PM 3>"],...}
//   AAG_RESEND_API_KEY (falls back to GAT_RESEND_API_KEY, RESEND_API_KEY), AAG_FROM, AAG_ALERT_FROM
//   AAG_LINK_SECRET                signs account-page links and offer tokens
//   AAG_UPSELLS_OPEN               live mode only: "1" opens the one-click offers
//   AAG_TEST_KEY                   test mode only: lets proof scripts attach a Stripe test clock and run the sweep
//   AAG_ALLOWED_ORIGINS            comma list, default https://shop.sixpackabs.com
'use strict';
const crypto = require('crypto');
const { createOffers, offers: OFFERS, itemsFor, variantsReady, schema: offerSchema } = require('./aag-offers');

const PRICE = { single: 9700, ship: 999, monthly: 6700 };
// Gross profit per item in cents (revenue minus COGS, fulfillment, shipping, and Stripe fees; Dan 2026-12-18).
const GROSS_PROFIT = {
  trialActive: 5000,     // $50 projected gross profit on active Free First Month ($67/mo) subscription
  trialReplaced: -1800,  // -$18 Day-0 tub 1 cost when Upsell 1 Prepaid Pack cancels monthly delivery
  single: 6800,          // $68 gross profit on $97 one-time tub (no subscription projection)
  extraUnit: 2100,       // $21 gross profit on $47 single extra tub downsell
  receiptUnit: 3000,     // $30 gross profit on $47 Great Again T receipt add-on
  offers: {
    1: { 3: 10200, 6: 6800, 9: 10200 },
    2: { 1: 6800, 3: 8000, 6: 12000 },
    3: { 1: 1800, 3: 3600, 6: 5400 },
    4: { 1: 6500 },
  },
};
function computeGrossProfit({ option, monthlyReplaced = false, offers = [], addonDone = false, receiptUnitDone = false }) {
  const initialGpCents = option === 'single' ? GROSS_PROFIT.single : GROSS_PROFIT.trialActive;
  let total = option === 'single'
    ? GROSS_PROFIT.single
    : (monthlyReplaced ? GROSS_PROFIT.trialReplaced : GROSS_PROFIT.trialActive);
  for (const r of offers) {
    const step = Number(r.step);
    const qty = Number(r.quantity);
    if (GROSS_PROFIT.offers[step] && GROSS_PROFIT.offers[step][qty] != null) {
      total += GROSS_PROFIT.offers[step][qty];
    }
  }
  if (addonDone) total += GROSS_PROFIT.extraUnit;
  if (receiptUnitDone) total += GROSS_PROFIT.receiptUnit;
  return { initialGpCents, finalGpCents: Math.max(100, total) };
}
const GOOGLE_ADS_CID = '3427170837';
const GOOGLE_ADS_AAG_ACTION = `customers/${GOOGLE_ADS_CID}/conversionActions/7948474222`;
const TRIAL_DAYS = 30;
const CYCLE_DAYS = 30;
const DESCRIPTOR = 'SIXPACKABS.COM';
const SUPPORT = 'support@sixpackabs.com';
const SHOP_URL = 'https://shop.sixpackabs.com';
const PAGES = {
  order: SHOP_URL + '/pages/greens-order',
  account: SHOP_URL + '/pages/greens-account',
  terms: SHOP_URL + '/pages/greens-terms',
  privacy: SHOP_URL + '/pages/greens-privacy-policy',
  returns: SHOP_URL + '/pages/greens-shipping-and-returns',
};
const STATES = ('AL AK AZ AR CA CO CT DE DC FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD '
  + 'TN TX UT VT VA WA WV WI WY').split(' ');
const TERMS_VERSION = 'aag-free-trial-2026-12-09';
const API_VERSION_SHOPIFY = '2026-10';
const HOW_TO_USE = 'Mix 1 scoop into 8 to 12 ounces of cold water, stir or shake until dissolved, and drink.';

const money = c => '$' + (c / 100).toFixed(2);
const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, ch => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[ch]));
const clean = (v, max) => String(v == null ? '' : v).replace(/[\u0000-\u001f\u007f]/g, ' ').replace(/\s+/g, ' ').trim().slice(0, max);
const longDate = d => new Date(d).toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric', timeZone: 'America/Chicago' });

class AagError extends Error {
  constructor(status, message, field) { super(message); this.status = status; this.field = field; }
}

function createAagCheckout({ db, dbReady, express, rateLimit, env = process.env, fetchImpl = fetch, log = console, stripeFactory, grantLifetime, eligibleLifetime, funnelEmails }) {
  const SK = env.AAG_STRIPE_SECRET_KEY || '';
  const PK = env.AAG_STRIPE_PUBLISHABLE_KEY || '';
  const WH = env.AAG_STRIPE_WEBHOOK_SECRET || '';
  const MODE = SK.startsWith('sk_live_') ? 'live' : SK.startsWith('sk_test_') ? 'test' : 'off';
  const SHOP = env.AAG_SHOPIFY_SHOP || env.GAT_SHOPIFY_SHOP || '';
  const SHOP_ID = env.AAG_SHOPIFY_CLIENT_ID || env.GAT_SHOPIFY_CLIENT_ID || '';
  const SHOP_SECRET = env.AAG_SHOPIFY_CLIENT_SECRET || env.GAT_SHOPIFY_CLIENT_SECRET || '';
  const fixture = fetchImpl !== fetch && /[.](invalid|example)$/.test(SHOP);
  let packs = {};
  try { packs = env.AAG_PACK_VARIANTS ? JSON.parse(env.AAG_PACK_VARIANTS) : {}; } catch { log.error('AAG_PACK_VARIANTS is not valid JSON; ignored'); }
  const VARIANTS = { greens: env.AAG_SHOPIFY_VARIANT_ID || '', ebAm: env.AAG_UPSELL_EB_AM_VARIANT_ID || '', ebPm: env.AAG_UPSELL_EB_PM_VARIANT_ID || '',
    acv: env.AAG_UPSELL_ACV_VARIANT_ID || '', packs };
  // Live charges need a real Shopify variant for the base tub; without one the order form stays closed in live mode.
  const LIVE_READY = MODE !== 'live' || /^\d{6,}$/.test(VARIANTS.greens);
  const ORIGINS = (env.AAG_ALLOWED_ORIGINS || SHOP_URL).split(',').map(s => s.trim()).filter(Boolean);
  const RESEND = env.AAG_RESEND_API_KEY || env.GAT_RESEND_API_KEY || env.RESEND_API_KEY || '';
  const FROM = env.AAG_FROM || env.GAT_FROM || 'SixPackAbs.com <orders@sixpackabs.com>';
  const ALERT_FROM = env.AAG_ALERT_FROM || env.GAT_ALERT_FROM || env.RESET_FROM || FROM;
  const LINK_SECRET = env.AAG_LINK_SECRET || (WH ? crypto.createHash('sha256').update('aag-link:' + WH).digest('hex') : '');
  const TEST_KEY = MODE === 'test' ? (env.AAG_TEST_KEY || '') : '';
  const TRIAL_DAYS_LIVE = Math.max(30, Number(env.AAG_TRIAL_DAYS) || TRIAL_DAYS);
  const PAUSED = env.AAG_SALES_PAUSED === '1' || env.AAG_SALES_PAUSED === 'true';
  const BACKORDER_DELAY = PAUSED ? '' : clean(env.AAG_BACKORDER_DELAY || '', 80);
  const BACKORDER_MODE = !PAUSED && (env.AAG_BACKORDER_MODE === '1' || !!BACKORDER_DELAY);
  const IMMEDIATE_VARIANTS = new Set(['68049477796162', VARIANTS.ebAm, VARIANTS.ebPm, ...(packs['2:1'] || []), ...(packs['2:3'] || []), ...(packs['2:6'] || [])]
    .filter(Boolean).map(id => 'gid://shopify/ProductVariant/' + id));

  let stripeClient = null;
  const stripe = () => {
    if (!SK) throw new AagError(503, 'Ordering is not open yet.');
    if (!stripeClient) stripeClient = (stripeFactory || require('stripe'))(SK);
    return stripeClient;
  };

  // ------------------------------------------------------------------ database
  let tablesReady = null;
  function ready() {
    if (!db) return Promise.reject(new AagError(503, 'Ordering is not available right now.'));
    if (!tablesReady) {
      tablesReady = Promise.resolve(dbReady).then(() => db.query(`
        CREATE TABLE IF NOT EXISTS aag_orders (
          id TEXT PRIMARY KEY, mode TEXT NOT NULL, option TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'pending',
          email TEXT NOT NULL, first_name TEXT NOT NULL, last_name TEXT NOT NULL, phone TEXT, sms_opt_in BOOLEAN NOT NULL DEFAULT false,
          ship JSONB NOT NULL, bill JSONB, agreed_at TIMESTAMPTZ, agreed_terms TEXT, ip TEXT, user_agent TEXT, attribution JSONB,
          stripe_customer_id TEXT, stripe_subscription_id TEXT, stripe_invoice_id TEXT, stripe_payment_intent_id TEXT,
          amount_cents INTEGER NOT NULL, tracked_at TIMESTAMPTZ, paid_at TIMESTAMPTZ, created_at TIMESTAMPTZ NOT NULL DEFAULT now());
        CREATE TABLE IF NOT EXISTS aag_attempts (
          digest TEXT PRIMARY KEY, order_id TEXT NOT NULL, created_at TIMESTAMPTZ NOT NULL DEFAULT now());
        CREATE TABLE IF NOT EXISTS aag_dispatch (
          invoice_id TEXT PRIMARY KEY, created_at TIMESTAMPTZ NOT NULL DEFAULT now());
        CREATE TABLE IF NOT EXISTS aag_subscriptions (
          stripe_subscription_id TEXT PRIMARY KEY, order_id TEXT NOT NULL, mode TEXT NOT NULL, status TEXT NOT NULL,
          first_charge_at TIMESTAMPTZ, next_charge_at TIMESTAMPTZ, reminder_sent_at TIMESTAMPTZ, canceled_at TIMESTAMPTZ,
          cancel_email_sent_at TIMESTAMPTZ, failed_email_invoice TEXT, replaced_at TIMESTAMPTZ, created_at TIMESTAMPTZ NOT NULL DEFAULT now());
        CREATE TABLE IF NOT EXISTS aag_charges (
          stripe_invoice_id TEXT PRIMARY KEY, order_id TEXT NOT NULL, kind TEXT NOT NULL, amount_cents INTEGER NOT NULL,
          state TEXT NOT NULL DEFAULT 'creating', shopify_order_id TEXT, shopify_order_name TEXT, email_sent_at TIMESTAMPTZ,
          last_error TEXT, created_at TIMESTAMPTZ NOT NULL DEFAULT now(), updated_at TIMESTAMPTZ NOT NULL DEFAULT now());
        ALTER TABLE aag_orders ADD COLUMN IF NOT EXISTS addon_eligible BOOLEAN;
        ALTER TABLE aag_orders ADD COLUMN IF NOT EXISTS ads_restated_cents INTEGER;
        ALTER TABLE aag_orders ADD COLUMN IF NOT EXISTS ads_restated_at TIMESTAMPTZ;
        ${offerSchema};
        CREATE INDEX IF NOT EXISTS aag_orders_sub ON aag_orders (stripe_subscription_id);
        CREATE INDEX IF NOT EXISTS aag_orders_invoice ON aag_orders (stripe_invoice_id);
      `)).catch(e => { tablesReady = null; throw e; });
    }
    return tablesReady;
  }
  const one = async (sql, args) => (await db.query(sql, args)).rows[0] || null;

  // ------------------------------------------------------------------ Stripe catalog (found or made once per mode)
  let catalog = null;
  async function prices() {
    if (catalog) return catalog;
    const s = stripe();
    const find = async key => (await s.prices.list({ lookup_keys: [key], active: true, limit: 1, expand: ['data.product'] })).data[0];
    let monthly = await find('aag_monthly_6700');
    let single = await find('aag_single_9700');
    let ship = await find('aag_ship_999');
    if (!monthly || !single) {
      const product = (monthly && monthly.product.id) || (single && single.product.id)
        || (await s.products.create({ name: 'All American Greens', statement_descriptor: DESCRIPTOR, metadata: { funnel: 'aag' } })).id;
      if (!monthly) monthly = await s.prices.create({ product, currency: 'usd', unit_amount: PRICE.monthly, lookup_key: 'aag_monthly_6700',
        nickname: 'All American Greens monthly tub, shipping included', recurring: { interval: 'day', interval_count: CYCLE_DAYS } });
      if (!single) single = await s.prices.create({ product, currency: 'usd', unit_amount: PRICE.single, lookup_key: 'aag_single_9700', nickname: 'One tub, one time' });
    }
    if (!ship) {
      const product = (await s.products.create({ name: 'Shipping and handling', statement_descriptor: DESCRIPTOR, metadata: { funnel: 'aag' } })).id;
      ship = await s.prices.create({ product, currency: 'usd', unit_amount: PRICE.ship, lookup_key: 'aag_ship_999' });
    }
    if (monthly.unit_amount !== PRICE.monthly || single.unit_amount !== PRICE.single || ship.unit_amount !== PRICE.ship) throw new Error('AAG price mismatch at Stripe');
    catalog = { monthly: monthly.id, single: single.id, ship: ship.id };
    return catalog;
  }

  // ------------------------------------------------------------------ input
  function address(a, what) {
    if (a && a.country && String(a.country).toUpperCase() !== 'US')
      throw new AagError(400, 'Please enter a United States address.', what + '.address1');
    const out = {
      address1: clean(a && a.address1, 120), address2: clean(a && a.address2, 120), city: clean(a && a.city, 80),
      state: clean(a && a.state, 2).toUpperCase(), zip: clean(a && a.zip, 32), country: 'US',
    };
    if (out.address1.length < 3) throw new AagError(400, `Please enter your ${what} address.`, what + '.address1');
    if (out.city.length < 2) throw new AagError(400, `Please enter your ${what} city.`, what + '.city');
    if (!STATES.includes(out.state)) throw new AagError(400, `Please choose your ${what} state.`, what + '.state');
    if (!/^\d{5}(-\d{4})?$/.test(out.zip)) throw new AagError(400, `Please enter a valid ${what} ZIP code.`, what + '.zip');
    return out;
  }
  function parse(body) {
    const b = body || {};
    const option = b.option === 'single' ? 'single' : b.option === 'trial' ? 'trial' : null;
    if (!option) throw new AagError(400, 'Please choose an option.', 'option');
    const firstName = clean(b.firstName, 60), lastName = clean(b.lastName, 60);
    const email = clean(b.email, 160).toLowerCase(), phone = clean(b.phone, 30);
    if (!firstName) throw new AagError(400, 'Please enter your first name.', 'firstName');
    if (!lastName) throw new AagError(400, 'Please enter your last name.', 'lastName');
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) throw new AagError(400, 'Please enter a valid email address.', 'email');
    if (phone.replace(/\D/g, '').length < 10) throw new AagError(400, 'Please enter your phone number.', 'phone');
    const ship = address(b.shipping, 'shipping');
    const bill = b.billing ? Object.assign(address(b.billing, 'billing'), {
      firstName: clean(b.billing.firstName, 60) || firstName, lastName: clean(b.billing.lastName, 60) || lastName }) : null;
    if (option === 'trial' && b.agree !== true) throw new AagError(400, 'Please tick the box to agree to the terms of the offer.', 'agree');
    const at = b.attribution && typeof b.attribution === 'object' ? b.attribution : {};
    const attribution = {};
    for (const k of ['ph', 'gclid', 'gbraid', 'wbraid', 'utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term']) if (at[k]) attribution[k] = clean(at[k], 200);
    return { option, firstName, lastName, email, phone, ship, bill, agree: b.agree === true, sms: b.sms === true, attribution, orderId: clean(b.orderId, 40) };
  }
  const stripeAddress = a => ({ line1: a.address1, line2: a.address2 || undefined, city: a.city, state: a.state, postal_code: a.zip, country: 'US' });

  // ------------------------------------------------------------------ create (or reuse) the order and its first payment
  async function createOrder(body, meta) {
    await ready();
    const s = stripe();
    const attempt = body && body.checkoutAttempt;
    if (PAUSED) {
      const reqOrderId = clean(body && body.orderId, 40);
      const validAttempt = typeof attempt === 'string' && /^[a-f0-9]{64}$/.test(attempt);
      const pausedDigest = validAttempt ? crypto.createHash('sha256').update(MODE + ':' + attempt).digest('hex') : null;
      const existingId = pausedDigest
        ? (await one('SELECT order_id FROM aag_attempts WHERE digest=$1', [pausedDigest]))?.order_id
        : reqOrderId;
      if (!existingId || (reqOrderId && reqOrderId !== existingId))
        throw new AagError(409, 'All American Greens is currently sold out.');
      const paidRow = await one('SELECT * FROM aag_orders WHERE id=$1 AND mode=$2', [existingId, MODE]);
      if (!paidRow) throw new AagError(409, 'All American Greens is currently sold out.');
      const pi = await s.paymentIntents.retrieve(paidRow.stripe_payment_intent_id);
      if (!pi || pi.customer !== paidRow.stripe_customer_id ||
          !(paidRow.status === 'paid' || ['succeeded', 'processing', 'requires_capture'].includes(pi.status)))
        throw new AagError(409, 'All American Greens is currently sold out.');
      const pPaid = parse(body);
      if (!pausedDigest || paidRow.email !== pPaid.email) throw new AagError(409, 'Please return to your order confirmation.');
      const initialGpCents = paidRow.option === 'single' ? GROSS_PROFIT.single : GROSS_PROFIT.trialActive;
      return { orderId: existingId, mode: MODE, resume: true, option: paidRow.option, initialGrossProfitCents: initialGpCents,
        processing: paidRow.status !== 'paid' && pi.status !== 'succeeded', ...upgrades.session(existingId) };
    }
    const p = parse(body);
    // The browser creates the secret before its first POST. Store only its digest.
    // Lock through invoice creation, including across workers. A retry after a
    // rolled-back transaction uses the same provider keys and order identity.
    if (MODE === 'live' && !attempt)
      throw new AagError(409, 'Please reload checkout before paying.');
    if (attempt != null && (typeof attempt !== 'string' || !/^[a-f0-9]{64}$/.test(attempt)))
      throw new AagError(400, 'Invalid checkout session.');
    if (!attempt && !p.orderId) return prepare(db, crypto.randomBytes(12).toString('hex'));
    const digest = attempt && crypto.createHash('sha256').update(MODE + ':' + attempt).digest('hex');
    const c = await db.connect();
    try {
      await c.query('BEGIN');
      let id = p.orderId;
      if (digest) {
        const initial = crypto.createHash('sha256').update('order:' + digest).digest('hex').slice(0,24);
        await c.query('INSERT INTO aag_attempts(digest,order_id) VALUES($1,$2) ON CONFLICT DO NOTHING',[digest,initial]);
        id = (await c.query('SELECT order_id FROM aag_attempts WHERE digest=$1 FOR UPDATE',[digest])).rows[0].order_id;
        if (p.orderId && p.orderId !== id) throw new AagError(409,'Please reload your order.');
      }
      const row = (await c.query('SELECT * FROM aag_orders WHERE id=$1 AND mode=$2 FOR UPDATE',[id,MODE])).rows[0];
      let result;
      if (!row && (!digest || p.orderId)) throw new AagError(409,'Order unavailable.');
      if (row) {
        const pi = await s.paymentIntents.retrieve(row.stripe_payment_intent_id);
        if (!pi || pi.customer !== row.stripe_customer_id) throw new AagError(409,'Payment unavailable.');
        if (!digest && (await c.query('SELECT 1 FROM aag_attempts WHERE order_id=$1',[id])).rowCount)
          throw new AagError(409,'Please return to your original checkout.');
        if (row.status === 'paid' || ['succeeded','processing','requires_capture'].includes(pi.status)) {
          // A public receipt ID alone never confers a new one-click credential.
          if (!digest || row.email !== p.email) throw new AagError(409,'Please return to your order confirmation.');
          const initialGpCents = row.option === 'single' ? GROSS_PROFIT.single : GROSS_PROFIT.trialActive;
          result = { orderId:id, mode:MODE, resume:true, option:row.option, initialGrossProfitCents: initialGpCents,
            processing:row.status !== 'paid' && pi.status !== 'succeeded', ...upgrades.session(id) };
        } else if (row.status !== 'pending' || !['requires_payment_method','requires_confirmation','requires_action','canceled'].includes(pi.status)) {
          throw new AagError(409,'This checkout session has ended.');
        } else if (row.option !== p.option) {
          if (!digest || !['requires_payment_method','canceled'].includes(pi.status)) throw new AagError(409,'Please check your original payment.');
          const previous = await s.invoices.retrieve(row.stripe_invoice_id);
          if (previous.customer !== row.stripe_customer_id) throw new AagError(409,'Payment unavailable.');
          if (previous.status === 'open') await s.invoices.voidInvoice(previous.id);
          if ((await s.invoices.retrieve(previous.id)).status !== 'void') throw new AagError(409,'Please check your original payment.');
          if (row.stripe_subscription_id) {
            const sub = await s.subscriptions.retrieve(row.stripe_subscription_id);
            if (sub.customer !== row.stripe_customer_id || !['incomplete','incomplete_expired','trialing','canceled'].includes(sub.status))
              throw new AagError(409,'Please check your original payment.');
            if (['incomplete','trialing'].includes(sub.status)) await s.subscriptions.cancel(sub.id,{invoice_now:false,prorate:false});
          }
          await c.query("UPDATE aag_orders SET status='expired' WHERE id=$1",[id]);
          id = crypto.createHash('sha256').update(digest + ':' + id).digest('hex').slice(0,24);
          await c.query('UPDATE aag_attempts SET order_id=$2 WHERE digest=$1',[digest,id]);
        } else {
          if (pi.status === 'canceled' || (!digest && row.email !== p.email)) throw new AagError(409,'Please reload your order.');
          result = await prepare(c, id, {row,pi});
        }
      }
      if (!result) result = await prepare(c,id);
      await c.query('COMMIT');
      return result;
    } catch (e) { await c.query('ROLLBACK').catch(() => {}); throw e; }
    finally { c.release(); }

    async function prepare(conn, id, retry) {
      const key = stage => ({idempotencyKey:'aag-' + id + '-' + stage});
      const name = `${p.firstName} ${p.lastName}`;
      await available(0,1);
      const customerFields = {
        email: p.email, name, phone: p.phone,
        shipping: { name, phone: p.phone, address: stripeAddress(p.ship) },
        address: stripeAddress(p.bill || p.ship),
      };
      const amount = p.option === 'trial' ? PRICE.ship : PRICE.single;

      const initialGpCents = p.option === 'single' ? GROSS_PROFIT.single : GROSS_PROFIT.trialActive;
      if (retry) {
        const {row,pi} = retry;
        await s.customers.update(row.stripe_customer_id, customerFields);
        await conn.query(`UPDATE aag_orders SET email=$2, first_name=$3, last_name=$4, phone=$5, sms_opt_in=$6, ship=$7, bill=$8,
          agreed_at = CASE WHEN $9 THEN now() ELSE agreed_at END WHERE id=$1`,
          [id, p.email, p.firstName, p.lastName, p.phone, p.sms, p.ship, p.bill, p.agree]);
        return {orderId:id, clientSecret:pi.client_secret, amount, initialGrossProfitCents: initialGpCents, mode:MODE, ...upgrades.session(id)};
      }

      const cat = await prices();
      const md = { funnel: 'aag', aag_order: id, aag_option: p.option };
      const clock = TEST_KEY && meta.testKey === TEST_KEY && body.testClock ? clean(body.testClock, 60) : undefined;
      const customer = await s.customers.create(Object.assign({ metadata: md, test_clock: clock }, customerFields),key('customer'));
      let subId = null, invoice;
      if (p.option === 'trial') {
        const sub = await s.subscriptions.create({
          customer: customer.id,
          items: [{ price: cat.monthly }],
          trial_period_days: TRIAL_DAYS_LIVE,
          add_invoice_items: [{ price: cat.ship }],
          payment_behavior: 'default_incomplete',
          payment_settings: { save_default_payment_method: 'on_subscription', payment_method_types: ['card'] },
          metadata: md,
          expand: ['latest_invoice.payment_intent'],
        }, key('trial'));
        // save_default_payment_method keeps the card on the subscription; the one-click offers reuse the paid
        // intent's payment method, confirmed by the buyer on the offer page.
        subId = sub.id; invoice = sub.latest_invoice;
      } else {
        const draft = await s.invoices.create({
          customer: customer.id, collection_method: 'charge_automatically', auto_advance: false, statement_descriptor: DESCRIPTOR,
          pending_invoice_items_behavior: 'exclude', payment_settings: { payment_method_types: ['card'] }, metadata: md,
        }, key('invoice'));
        await s.invoiceItems.create({ customer: customer.id, invoice: draft.id, price: cat.single }, key('item'));
        invoice = await s.invoices.finalizeInvoice(draft.id, { auto_advance: false, expand: ['payment_intent'] }, key('final'));
        await s.paymentIntents.update(invoice.payment_intent.id, { setup_future_usage: 'off_session' });
      }
      const pi = invoice.payment_intent;
      if (!pi || pi.amount !== amount) throw new Error('Invoice payment intent mismatch');
      await conn.query(`INSERT INTO aag_orders (id, mode, option, email, first_name, last_name, phone, sms_opt_in, ship, bill, agreed_at, agreed_terms,
          ip, user_agent, attribution, stripe_customer_id, stripe_subscription_id, stripe_invoice_id, stripe_payment_intent_id, amount_cents, addon_eligible)
        VALUES ($1,$2,$3,$4,$5,$6,$7,$8,$9,$10, CASE WHEN $11 THEN now() END, $12,$13,$14,$15,$16,$17,$18,$19,$20,true)`,
        [id, MODE, p.option, p.email, p.firstName, p.lastName, p.phone, p.sms, p.ship, p.bill, p.agree, p.agree ? TERMS_VERSION : null,
          clean(meta.ip, 60), clean(meta.ua, 300), p.attribution, customer.id, subId, invoice.id, pi.id, amount]);
      return { orderId: id, clientSecret: pi.client_secret, amount, initialGrossProfitCents: initialGpCents, mode: MODE, ...upgrades.session(id) };
    }
  }

  // ------------------------------------------------------------------ Shopify
  let shopToken = null;
  async function shopifyToken(force) {
    if (!force && shopToken && shopToken.until > Date.now()) return shopToken.value;
    if (!SHOP || !SHOP_ID || !SHOP_SECRET) throw new Error('Shopify app is not configured');
    const r = await fetchImpl(`https://${SHOP}/admin/oauth/access_token`, {
      method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
      body: new URLSearchParams({ grant_type: 'client_credentials', client_id: SHOP_ID, client_secret: SHOP_SECRET }),
    });
    if (!r.ok) throw new Error('Shopify token ' + r.status);
    const j = await r.json();
    shopToken = { value: j.access_token, until: Date.now() + Math.max(60, (j.expires_in || 3600) - 600) * 1000 };
    return shopToken.value;
  }
  async function shopify(query, variables, retried) {
    const r = await fetchImpl(`https://${SHOP}/admin/api/${API_VERSION_SHOPIFY}/graphql.json`, {
      method: 'POST', headers: { 'Content-Type': 'application/json', 'X-Shopify-Access-Token': await shopifyToken(retried) },
      body: JSON.stringify({ query, variables }),
    });
    if (r.status === 401 && !retried) return shopify(query, variables, true);
    const j = await r.json().catch(() => ({}));
    if (!r.ok || j.errors) throw new Error('Shopify ' + r.status + ' ' + JSON.stringify(j.errors || j).slice(0, 400));
    return j.data;
  }
  const usd = cents => ({ shopMoney: { amount: (cents / 100).toFixed(2), currencyCode: 'USD' } });

  // Stripe checkout bypasses the store cart. Check the actual pack variants
  // before issuing a payable secret. Shopify also enforces inventory on write.
  async function available(step, quantity) {
    if (PAUSED && (step === 0 || step === 1 || step === 'extra-unit'))
      throw new AagError(409, 'All American Greens is currently sold out.');
    if (MODE !== 'live' || fixture || step === 4) return;
    const lines = step === 0 || step === 'extra-unit'
      ? [{variantId:'gid://shopify/ProductVariant/' + VARIANTS.greens, quantity:1}]
      : itemsFor(step,quantity,false,VARIANTS);
    const needed = new Map();
    for (const line of lines) needed.set(line.variantId, (needed.get(line.variantId)||0)+line.quantity);
    const ids = [...needed.keys()];
    const data = await shopify(`query($ids:[ID!]!){nodes(ids:$ids){... on ProductVariant {
      id availableForSale inventoryQuantity inventoryPolicy inventoryItem { tracked requiresShipping } product { status }
    }}}`,{ids});
    const backorderOk = !PAUSED && BACKORDER_MODE && (step === 0 || step === 1 || step === 3 || step === 'extra-unit');
    for (const id of ids) {
      const v = data.nodes.find(item=>item?.id===id);
      if (!v || !v.inventoryItem?.requiresShipping || v.product?.status !== 'ACTIVE')
        throw new AagError(409,'This item is currently unavailable.');
      if (!backorderOk && (!v.availableForSale ||
          (v.inventoryItem.tracked && v.inventoryPolicy === 'DENY' && !(v.inventoryQuantity >= needed.get(id)))))
        throw new AagError(409,'This item is currently unavailable.');
    }
  }

  async function createShopifyOrder(order, kind, invoice, upgrade) {
    const tag = 'aag-inv-' + invoice.id;
    // Never write storefront test records into a merchant shop. Offline QA
    // injects an order collector at a reserved, non-routable fixture domain.
    const capture = MODE === 'test' && !fixture;
    if (order.mode !== MODE || invoice.customer !== order.stripe_customer_id ||
        invoice.status !== 'paid' || invoice.currency !== 'usd' ||
        (invoice.livemode != null && invoice.livemode !== (MODE === 'live')))
      throw new Error('Invoice does not match this order');
    const found = capture ? {orders:{nodes:[]}} : await shopify('query($q: String!) { orders(first: 1, query: $q) { nodes { id name } } }', { q: `tag:'${tag}'` });
    if (found.orders.nodes[0]) return found.orders.nodes[0];     // made on an earlier attempt whose database write failed
    const ship = order.ship, bill = order.bill;
    const product = upgrade ? upgrade.lines.reduce((sum, l) => sum + Math.round(Number(l.priceSet.shopMoney.amount) * 100) * l.quantity, 0)
      : kind === 'first' ? 0 : kind === 'renewal' ? PRICE.monthly : PRICE.single;
    const shipping = kind === 'first' ? PRICE.ship : 0;
    const total = product + shipping;
    if (total !== invoice.amount_paid) throw new Error(`invoice ${invoice.id} paid ${invoice.amount_paid}, order would be ${total}`);
    const testOrder = MODE !== 'live';
    const line = testOrder
      ? { title: 'All American Greens (TEST ORDER, do not ship)', quantity: 1, priceSet: usd(product), requiresShipping: false }
      : { variantId: 'gid://shopify/ProductVariant/' + VARIANTS.greens, quantity: 1, priceSet: usd(product) };
    const addr = (a, first, last) => ({ firstName: first, lastName: last, address1: a.address1, address2: a.address2 || null, city: a.city,
      provinceCode: a.state, countryCode: 'US', zip: a.zip, phone: order.phone || null });
    const label = upgrade ? upgrade.title : { first: 'Free month (first order)', renewal: 'Monthly refill', single: 'One tub, one time' }[kind];
    const orderLines = upgrade ? upgrade.lines : [line];
    const isBackorder = !testOrder && BACKORDER_MODE && orderLines.some(l => l.variantId && !IMMEDIATE_VARIANTS.has(l.variantId));
    const input = {
      email: order.email,
      customer: { toUpsert: { email: order.email, firstName: order.first_name, lastName: order.last_name } },
      lineItems: orderLines,
      shippingAddress: addr(ship, order.first_name, order.last_name),
      billingAddress: bill ? addr(bill, bill.firstName || order.first_name, bill.lastName || order.last_name) : addr(ship, order.first_name, order.last_name),
      shippingLines: [{ title: shipping ? 'Standard' : 'Standard (free)', code: 'Standard', priceSet: usd(shipping) }],
      transactions: [{ kind: 'SALE', status: 'SUCCESS', gateway: 'Stripe (one-page order form)', amountSet: usd(total), test: testOrder }],
      financialStatus: 'PAID',
      currency: 'USD',
      test: testOrder,
      tags: ['All American Greens', 'aag-one-page', 'aag-' + kind, tag].concat(
        testOrder ? ['aag-test'] : [],
        isBackorder ? ['aag-backorder'] : [],
        (kind === 'first' || kind === 'renewal') ? ['Subscription'] : []
      ),
      note: `${label}. Paid on the All American Greens one-page order form through Stripe.`
        + (testOrder ? ' TEST MODE: no real money, do not ship.' : '')
        + (isBackorder ? ` Temporary backorder (${BACKORDER_DELAY || '4 to 6 weeks'} shipping delay notice shown). Ship once stock is live.` : ''),
      customAttributes: [
        ...(upgrade?.receiptParent ? [{key:'Original Shopify order',value:upgrade.receiptParent}] : []),
        { key: 'Order form', value: label }, { key: 'Stripe invoice', value: invoice.id },
        { key: 'Stripe customer', value: order.stripe_customer_id || '' }, { key: 'Order form id', value: order.id },
        { key: 'Text updates', value: order.sms_opt_in ? 'yes' : 'no' },
      ],
    };
    if (capture) {
      if (input.lineItems.some(l => l.variantId || l.requiresShipping)) throw new Error('Unsafe test line');
      return {id:'test-' + invoice.id, name:'#TEST-' + invoice.id};
    }
    if (upgrade?.beforeCreate) await upgrade.beforeCreate();
    else if (MODE === 'live' && !fixture) {
      // A lost response or a lagging tag index must not dispatch another parcel.
      const claimed = await db.query('INSERT INTO aag_dispatch(invoice_id) VALUES($1) ON CONFLICT DO NOTHING RETURNING invoice_id',[invoice.id]);
      if (!claimed.rowCount) throw new Error('Awaiting Shopify invoice reconciliation');
    }
    const data = await shopify(`mutation($order: OrderCreateOrderInput!, $options: OrderCreateOptionsInput) {
      orderCreate(order: $order, options: $options) { order { id name } userErrors { field message } } }`,
      { order: input, options: { sendReceipt: false, sendFulfillmentReceipt: false,
        inventoryBehaviour: testOrder ? 'BYPASS' : (isBackorder ? 'DECREMENT_IGNORING_POLICY' : 'DECREMENT_OBEYING_POLICY') } });
    const res = data.orderCreate;
    if (res.userErrors && res.userErrors.length) throw new Error('Shopify orderCreate: ' + JSON.stringify(res.userErrors).slice(0, 400));
    return res.order;
  }

  // ------------------------------------------------------------------ email
  async function send(to, subject, html, from, dedup, text) {
    if (MODE === 'test' && !fixture && !/^delivered(?:[+][a-z0-9._-]+)?@resend[.]dev$/i.test(to)) return true; // Deliberately suppressed. Do not enqueue another delivery.
    if (!RESEND) { log.warn('AAG email skipped (no key):', subject); return false; }
    const r = await fetchImpl('https://api.resend.com/emails', {
      method: 'POST', headers: { Authorization: 'Bearer ' + RESEND, 'Content-Type': 'application/json', ...(dedup ? {'Idempotency-Key':dedup} : {}) },
      body: JSON.stringify({ from: from || FROM, to: [to], reply_to: SUPPORT, subject: (MODE === 'test' ? '[TEST] ' : '') + subject, html, ...(text ? { text } : {}) }),
    });
    if (!r.ok) { log.error('AAG email failed:', r.status, (await r.text()).slice(0, 200)); return false; }
    return true;
  }
  const alert = (subject, text) => send(SUPPORT, 'All American Greens order alert: ' + subject, `<p>${esc(text)}</p>`, ALERT_FROM).catch(() => false);

  const sign = id => crypto.createHmac('sha256', LINK_SECRET).update('aag-acct:' + id).digest('hex').slice(0, 32);
  const accountLink = id => `${PAGES.account}?o=${id}&k=${sign(id)}`;
  const linkOk = (id, k) => !!LINK_SECRET && typeof k === 'string' && k.length === 32 && crypto.timingSafeEqual(Buffer.from(k), Buffer.from(sign(id)));

  function shell(title, inner) {
    return `<div style="font-family:Arial,Helvetica,sans-serif;font-size:16px;line-height:1.55;color:#14201a;max-width:560px;margin:0 auto;padding:8px 4px">
<p style="font-size:13px;letter-spacing:.08em;font-weight:700;color:#9a7d3a;margin:0 0 14px">SIXPACKABS.COM</p>
<h1 style="font-size:22px;line-height:1.3;margin:0 0 14px;color:#061E14">${title}</h1>${inner}
<p style="margin-top:26px;font-size:13px;color:#69706c;border-top:1px solid #e3e5df;padding-top:14px">Questions? Reply to this email or write to ${SUPPORT}.<br>
SixPackAbs.com is owned and operated by Rose Digital Holdings LLC, 3520 Cavu Rd, Georgetown, TX 78628.</p></div>`;
  }
  const button = (href, text) => `<p style="margin:20px 0"><a href="${href}" style="display:inline-block;background:#061E14;color:#ffffff;text-decoration:none;font-weight:700;padding:13px 22px;border-radius:6px">${text}</a></p>`;
  const shipTo = o => `${esc(o.first_name)} ${esc(o.last_name)}<br>${esc(o.ship.address1)}${o.ship.address2 ? ', ' + esc(o.ship.address2) : ''}<br>${esc(o.ship.city)}, ${esc(o.ship.state)} ${esc(o.ship.zip)}`;
  const rows = list => '<table style="width:100%;border-collapse:collapse;margin:14px 0">' + list.map(([a, b, bold]) =>
    `<tr><td style="padding:7px 0;border-bottom:1px solid #e3e5df${bold ? ';font-weight:700' : ''}">${a}</td><td style="padding:7px 0;border-bottom:1px solid #e3e5df;text-align:right${bold ? ';font-weight:700' : ''}">${b}</td></tr>`).join('') + '</table>';
  const arrival = `<h2 style="font-size:18px;margin:22px 0 8px;color:#061E14">When your order will arrive</h2>
<p>Your order ships within 2 to 5 business days and usually arrives 5 to 10 business days after you order. We will email you a live tracking link as soon as it leaves our warehouse.</p>`;
  const arrivalDelayed = BACKORDER_DELAY
    ? `<h2 style="font-size:18px;margin:22px 0 8px;color:#061E14">When your order will arrive</h2>
<p>Shipping is temporarily delayed due to high demand. Please expect to receive your order in <b>${esc(BACKORDER_DELAY)}</b>. Your order is confirmed and reserved, and it will ship out automatically as soon as our next batch is back in stock. We will email you a live tracking link the moment it leaves our warehouse.</p>`
    : arrival;
  const howTo = `<h2 style="font-size:18px;margin:22px 0 8px;color:#061E14">How to use All American Greens</h2><p>${HOW_TO_USE}</p>`;

  function confirmationEmail(o, kind, orderName, firstCharge) {
    const link = accountLink(o.id);
    if (kind === 'single') {
      return ['Your All American Greens order ' + orderName, shell(`Thank you, ${esc(o.first_name)}. Your order is confirmed.`,
        `<p>Order ${esc(orderName)}</p>` + rows([['All American Greens, one tub', money(PRICE.single)], ['Shipping and handling', '$0.00'], ['Total charged today', money(PRICE.single), true]])
        + `<p>This is a one time order. There are no monthly shipments and you will not be charged again.</p>
<p><b>Shipping to</b><br>${shipTo(o)}</p>` + arrivalDelayed + howTo + `
<p>The charge appears on your statement as ${DESCRIPTOR}.</p>
<p>You are covered by our one year money back guarantee. Details: <a href="${PAGES.returns}">Shipping and Returns</a>.</p>`)];
    }
    const trialCopy = TRIAL_DAYS_LIVE > 30
      ? `Because of the temporary shipping delay, we have extended your free first month window to ${TRIAL_DAYS_LIVE} days so you are not billed before your first tub arrives. If you continue after that, we ship you a fresh tub every 30 days and charge your card ${money(PRICE.monthly)} per tub, shipping included, until you cancel.`
      : `You have 30 days to try All American Greens. If you continue, we ship you a fresh tub every 30 days and charge your card ${money(PRICE.monthly)} per tub, shipping included, until you cancel.`;
    return ['Your free tub of All American Greens is confirmed (order ' + orderName + ')', shell(`Thank you, ${esc(o.first_name)}. Your free tub is confirmed.`,
      `<p>Order ${esc(orderName)}</p>` + rows([['All American Greens, free month’s supply (one tub)', '$0.00'], ['Shipping and handling', money(PRICE.ship)], ['Total charged today', money(PRICE.ship), true]])
      + `<p><b>Shipping to</b><br>${shipTo(o)}</p>` + arrivalDelayed + howTo + `
<h2 style="font-size:18px;margin:22px 0 8px;color:#061E14">How your monthly delivery works</h2>
<p>${trialCopy}</p>
<p><b>Your first ${money(PRICE.monthly)} charge is on ${longDate(firstCharge)}.</b>${env.AAG_LEGACY_BILLING_REMINDER_ENABLED === 'false' ? '' : ' We will email you a reminder at least 7 days before it.'}</p>
<p>You can cancel, skip a month or update your card at any time on your account page. If you cancel before ${longDate(firstCharge)}, you keep your free tub and you are not billed again.</p>`
      + button(link, 'Open My Account Page')
      + `<p>You can also cancel by emailing ${SUPPORT}. Charges appear on your statement as ${DESCRIPTOR}. Full terms: <a href="${PAGES.terms}">Terms and Conditions</a>.</p>`)];
  }
  function reminderEmail(o, chargeAt) {
    return [`Reminder: your first ${money(PRICE.monthly)} All American Greens refill is on ${longDate(chargeAt)}`, shell(`${esc(o.first_name)}, your first monthly refill is coming up.`,
      `<p>On <b>${longDate(chargeAt)}</b> we will charge your card <b>${money(PRICE.monthly)}</b>, shipping included, and ship your next tub of All American Greens.</p>
<p>After that, a fresh tub ships every 30 days at ${money(PRICE.monthly)} until you cancel. There is no minimum number of months and no cancellation fee.</p>
<p><b>Want to keep going?</b> You do not need to do anything.</p>
<p><b>Want to cancel or skip a month?</b> Use your account page before ${longDate(chargeAt)} and you will not be charged. You keep your free tub.</p>`
      + button(accountLink(o.id), 'Cancel, Skip Or Update My Card')
      + `<p>You can also cancel by emailing ${SUPPORT}. The charge will appear on your statement as ${DESCRIPTOR}.</p>`)];
  }
  function renewalEmail(o, orderName, nextAt) {
    return ['Your All American Greens refill is on the way (order ' + orderName + ')', shell(`${esc(o.first_name)}, your next tub is on the way.`,
      `<p>Order ${esc(orderName)}</p>` + rows([['All American Greens, monthly tub', money(PRICE.monthly)], ['Shipping and handling', 'Included'], ['Total charged today', money(PRICE.monthly), true]])
      + `<p><b>Shipping to</b><br>${shipTo(o)}</p>` + arrival
      + (nextAt ? `<p>Your next refill is on ${longDate(nextAt)}. You can cancel, skip a month or update your card at any time.</p>` : '')
      + button(accountLink(o.id), 'Open My Account Page') + `<p>The charge appears on your statement as ${DESCRIPTOR}.</p>`)];
  }
  function cancelEmail(o) {
    return ['Your All American Greens monthly delivery is cancelled', shell(`${esc(o.first_name)}, your monthly delivery is cancelled.`,
      `<p>This confirms that your All American Greens monthly delivery is cancelled. You will not be charged again and no more tubs will ship.</p>
<p>Any order that was already charged will still ship, and it is covered by our one year money back guarantee.</p>
<p>If you did not ask for this, or you want to start again, reply to this email.</p>`)];
  }
  function failedEmail(o) {
    return ['Action needed: we could not charge your card for All American Greens', shell(`${esc(o.first_name)}, your card was declined.`,
      `<p>We tried to charge ${money(PRICE.monthly)} for your next tub of All American Greens and the payment did not go through. Your tub has not shipped.</p>
<p>We will try again over the next few days. To avoid a delay, update your card on your account page.</p>`
      + button(accountLink(o.id), 'Update My Card') + `<p>If you would rather stop your monthly delivery, you can cancel on the same page.</p>`)];
  }
  function upgradeEmail(o, row, invoice, shop) {
    const offer = row.product || OFFERS[row.step];
    const replaced = row.step === 1 && o.option === 'trial' && !row.keep_monthly;
    if (row.step === 4) {
      return ['Your Abs By AI lifetime access is ready', shell(`${esc(o.first_name)}, your Abs By AI lifetime access is ready.`,
        rows([['Abs By AI lifetime access', money(invoice.amount_paid)], ['Total charged', money(invoice.amount_paid), true]])
        + `<p>This is a single payment. You will never be charged for Abs By AI again.</p>
<p>To get started, open Abs By AI and log in with this email address (${esc(o.email)}). On your first visit, tap <b>Forgot password</b> to set your password.</p>`
        + button('https://absbyai.com/', 'Open Abs By AI')
        + `<p>The charge appears on your statement as ${DESCRIPTOR}.</p>`)];
    }
    const upgradeArrival = (row.step === 1 || row.step === 3 || row.step === 'extra-unit') ? arrivalDelayed : arrival;
    return [`Added to your order: ${offer.title} (order ${shop.name})`, shell(`${esc(o.first_name)}, your upgrade is confirmed.`,
      `<p>Order ${esc(shop.name)}</p>` + rows([[`${offer.title}, ${row.quantity} ${offer.unit}${row.quantity > 1 ? 's' : ''}`, money(invoice.amount_paid)], ['Shipping and handling', '$0.00'], ['Total charged', money(invoice.amount_paid), true]])
      + (replaced ? `<p><b>Your prepaid pack replaces your monthly delivery.</b> You have no further monthly charges.</p>` : '')
      + `<p><b>Shipping to</b><br>${shipTo(o)}</p>` + upgradeArrival
      + `<p>The charge appears on your statement as ${DESCRIPTOR}.</p>`)];
  }
  async function sendUpgradeEmail(o, row, invoice, shop) {
    const mail = upgradeEmail(o, row, invoice, shop);
    if (row.product) return send(o.email, mail[0], mail[1], null, 'aag-extra-'+invoice.id);
    return send(o.email, mail[0], mail[1], null, 'aag-upgrade-'+invoice.id);
  }

  // ------------------------------------------------------------------ a paid invoice becomes a Shopify order (once)
  async function orderForInvoice(invoice) {
    const md = invoice.metadata || {}, smd = (invoice.subscription_details && invoice.subscription_details.metadata) || {};
    const id = md.aag_order || smd.aag_order;
    if (id) return one('SELECT * FROM aag_orders WHERE id = $1 AND mode = $2', [id, MODE]);
    const subId = invoiceSubId(invoice);
    if (subId) return one('SELECT * FROM aag_orders WHERE stripe_subscription_id = $1 AND mode = $2', [subId, MODE]);
    return one('SELECT * FROM aag_orders WHERE stripe_invoice_id = $1 AND mode = $2', [invoice.id, MODE]);
  }

  async function processPaidInvoice(invoice) {
    await ready();
    if (invoice.metadata && invoice.metadata.funnel === 'aag-upgrade') return upgrades.paid(invoice);
    const order = await orderForInvoice(invoice);
    if (!order) return { skipped: 'not an All American Greens invoice' };
    if (!(invoice.amount_paid > 0)) return { skipped: 'nothing paid' };
    if (invoice.status !== 'paid' || invoice.customer !== order.stripe_customer_id ||
        invoice.currency !== 'usd' || (invoice.livemode != null && invoice.livemode !== (MODE === 'live')) ||
        (invoice.id !== order.stripe_invoice_id && (!order.stripe_subscription_id ||
         invoiceSubId(invoice) !== order.stripe_subscription_id || invoice.billing_reason !== 'subscription_cycle')))
      throw new Error('Unexpected checkout invoice');
    const kind = order.option === 'single' ? 'single' : invoice.id === order.stripe_invoice_id ? 'first' : 'renewal';
    if (invoice.amount_paid !== (kind === 'renewal' ? PRICE.monthly : order.amount_cents))
      throw new Error('Unexpected checkout amount');
    const claim = await db.query(`INSERT INTO aag_charges (stripe_invoice_id, order_id, kind, amount_cents) VALUES ($1,$2,$3,$4)
      ON CONFLICT (stripe_invoice_id) DO UPDATE SET state='creating', updated_at=now()
        WHERE aag_charges.state='error' OR (aag_charges.state='creating' AND aag_charges.updated_at < now() - interval '3 minutes')
      RETURNING stripe_invoice_id`, [invoice.id, order.id, kind, invoice.amount_paid]);
    if (!claim.rowCount) return { duplicate: true, charge: await one('SELECT * FROM aag_charges WHERE stripe_invoice_id=$1', [invoice.id]) };
    try {
      if (order.stripe_subscription_id) {
        const sub = await stripe().subscriptions.retrieve(order.stripe_subscription_id);
        const next = sub.status === 'canceled' ? null : new Date((sub.trial_end && sub.status === 'trialing' ? sub.trial_end : sub.current_period_end) * 1000);
        await db.query(`INSERT INTO aag_subscriptions (stripe_subscription_id, order_id, mode, status, first_charge_at, next_charge_at)
          VALUES ($1,$2,$3,$4,$5,$6) ON CONFLICT (stripe_subscription_id) DO UPDATE SET status=$4, next_charge_at=$6`,
          [sub.id, order.id, MODE, sub.status, sub.trial_end ? new Date(sub.trial_end * 1000) : next, next]);
      }
      if (kind !== 'renewal') await db.query(`UPDATE aag_orders SET status='paid', paid_at=COALESCE(paid_at, now()) WHERE id=$1`, [order.id]);
      const made = await createShopifyOrder(order, kind, invoice);
      await db.query(`UPDATE aag_charges SET state='done', shopify_order_id=$2, shopify_order_name=$3, last_error=NULL, updated_at=now() WHERE stripe_invoice_id=$1`,
        [invoice.id, made.id, made.name]);
      await sendOrderEmail(invoice.id).catch(e => log.error('AAG order email failed:', e.message));
      return { ok: true, kind, shopify: made };
    } catch (e) {
      await db.query(`UPDATE aag_charges SET state='error', last_error=$2, updated_at=now() WHERE stripe_invoice_id=$1`, [invoice.id, String(e.message).slice(0, 500)]).catch(() => {});
      alert('a paid order was not created in Shopify', `Stripe invoice ${invoice.id} (${money(invoice.amount_paid)}, ${MODE} mode) is paid but the Shopify order failed: ${e.message}. Stripe will retry the webhook; if this repeats, create the order by hand.`);
      throw e;
    }
  }

  async function sendOrderEmail(invoiceId) {
    const charge = await one('SELECT * FROM aag_charges WHERE stripe_invoice_id=$1', [invoiceId]);
    if (!charge || charge.state !== 'done' || charge.email_sent_at) return false;
    const order = await one('SELECT * FROM aag_orders WHERE id=$1', [charge.order_id]);
    const sub = order.stripe_subscription_id ? await one('SELECT * FROM aag_subscriptions WHERE stripe_subscription_id=$1', [order.stripe_subscription_id]) : null;
    const customDay0 = charge.kind !== 'renewal' && funnelEmails?.day0Email
      ? funnelEmails.day0Email('aag', order, charge.kind, charge.shopify_order_name, { accountUrl: accountLink(order.id), shippingToHtml: shipTo(order), backorderDelay: BACKORDER_DELAY || null })
      : null;
    const mail = charge.kind === 'renewal' ? renewalEmail(order, charge.shopify_order_name, sub && !sub.canceled_at ? sub.next_charge_at : null)
      : customDay0 ? [customDay0.subject, customDay0.html, customDay0.text]
      : confirmationEmail(order, charge.kind, charge.shopify_order_name, sub && sub.first_charge_at);
    const claim = await db.query('UPDATE aag_charges SET email_sent_at=now() WHERE stripe_invoice_id=$1 AND email_sent_at IS NULL RETURNING order_id', [invoiceId]);
    if (!claim.rowCount) return false;
    if (await send(order.email, mail[0], mail[1], customDay0 ? (env.AAG_FUNNEL_FROM || env.GAT_FUNNEL_FROM || 'Dan Rose | SixPackAbs.com <orders@sixpackabs.com>') : undefined, undefined, mail[2])) return true;
    await db.query('UPDATE aag_charges SET email_sent_at=NULL WHERE stripe_invoice_id=$1', [invoiceId]);
    return false;
  }

  // ------------------------------------------------------------------ reminder, 7 days before the first $67 charge
  async function sendReminder(subId, chargeAt) {
    if (env.AAG_LEGACY_BILLING_REMINDER_ENABLED === 'false') return false;
    const claim = await db.query(`UPDATE aag_subscriptions SET reminder_sent_at=now() WHERE stripe_subscription_id=$1 AND reminder_sent_at IS NULL
      AND canceled_at IS NULL RETURNING order_id`, [subId]);
    if (!claim.rowCount) return false;
    const order = await one('SELECT * FROM aag_orders WHERE id=$1', [claim.rows[0].order_id]);
    const mail = reminderEmail(order, chargeAt);
    if (await send(order.email, mail[0], mail[1])) return true;
    await db.query('UPDATE aag_subscriptions SET reminder_sent_at=NULL WHERE stripe_subscription_id=$1', [subId]);
    return false;
  }
  // Runs from the server's hourly timer. `now` can be passed in by the proof scripts (Stripe test clocks live in the future).
  async function sweep(now = new Date()) {
    if (MODE === 'off' || !db) return { skipped: true };
    await ready();
    const due = await db.query(`SELECT stripe_subscription_id, first_charge_at FROM aag_subscriptions WHERE mode=$1 AND status='trialing'
      AND reminder_sent_at IS NULL AND canceled_at IS NULL AND first_charge_at > $2 AND first_charge_at <= $2::timestamptz + interval '8 days'`, [MODE, now]);
    let sent = 0;
    for (const r of due.rows) {
      try {
        const sub = await stripe().subscriptions.retrieve(r.stripe_subscription_id);
        if (sub.status !== 'trialing' || sub.cancel_at_period_end) { await syncSubscription(sub); continue; }
        if (await sendReminder(sub.id, new Date(sub.trial_end * 1000))) sent++;
      } catch (e) { log.error('AAG reminder failed:', r.stripe_subscription_id, e.message); }
    }
    const unsent = await db.query(`SELECT c.stripe_invoice_id FROM aag_charges c JOIN aag_orders o ON o.id = c.order_id
      WHERE o.mode=$1 AND c.state='done' AND c.email_sent_at IS NULL AND c.created_at > now() - interval '3 days' LIMIT 20`, [MODE]);
    let resent = 0;
    for (const r of unsent.rows) {
      try { if (await sendOrderEmail(r.stripe_invoice_id)) resent++; } catch (e) { log.error('AAG order email retry failed:', e.message); }
    }
    // NULL on earlier numeric offers means sent before receipt tracking was installed.
    const missing = await db.query(`SELECT x.invoice_id FROM aag_offer_choices x JOIN aag_orders o ON o.id=x.order_id
      WHERE o.mode=$1 AND x.state='done' AND x.receipt_sent=false
      UNION ALL SELECT x.invoice_id FROM aag_addon x JOIN aag_orders o ON o.id=x.order_id
      WHERE o.mode=$1 AND x.state='done' AND x.receipt_sent IS NOT TRUE
      UNION ALL SELECT x.invoice_id FROM aag_receipt_units x JOIN aag_orders o ON o.id=x.order_id
      WHERE o.mode=$1 AND x.shop_order IS NOT NULL AND x.receipt_sent=false LIMIT 20`,[MODE]);
    for (const item of missing.rows) {
      try { await upgrades.paid(await stripe().invoices.retrieve(item.invoice_id)); }
      catch(e) { log.error('AAG upgrade receipt retry failed',item.invoice_id,e.message); }
    }
    // A one-tub invoice that was never paid stays open at Stripe for ever unless it is voided.
    const stale = await db.query(`UPDATE aag_orders SET status='expired' WHERE mode=$1 AND status='pending' AND created_at < now() - interval '24 hours'
      RETURNING option, stripe_invoice_id`, [MODE]);
    for (const r of stale.rows) {
      if (r.option === 'single') await stripe().invoices.voidInvoice(r.stripe_invoice_id).catch(() => {});
    }
    // Restate Google Ads conversion value to final Gross Profit once the 2-hour upsell window closes (live mode only).
    const restated = await restateGoogleAdsGrossProfit(now).catch(e => { log.error('AAG Google Ads restatement sweep failed:', e.message); return 0; });
    return { due: due.rowCount, sent, resent, expired: stale.rowCount, restated };
  }

  async function restateGoogleAdsGrossProfit(now = new Date()) {
    if (MODE !== 'live' || !env.GOOGLE_CLIENT_ID || !env.GOOGLE_CLIENT_SECRET || !env.GOOGLE_ADS_REFRESH_TOKEN) return 0;
    const candidates = await db.query(`
      SELECT id, option, paid_at, stripe_subscription_id, ads_restated_cents, ads_restated_at
      FROM aag_orders
      WHERE mode = 'live' AND status = 'paid' AND paid_at IS NOT NULL
        AND paid_at <= $1::timestamptz - interval '3 hours'
        AND paid_at > $1::timestamptz - interval '55 days'
        AND (ads_restated_at IS NULL OR paid_at > $1::timestamptz - interval '14 days')
      ORDER BY paid_at DESC LIMIT 25`, [now]);
    if (!candidates.rowCount) return 0;

    let accessToken = null;
    async function getAdsToken() {
      if (accessToken) return accessToken;
      const tr = await fetchImpl('https://oauth2.googleapis.com/token', {
        method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
        body: new URLSearchParams({
          client_id: env.GOOGLE_CLIENT_ID, client_secret: env.GOOGLE_CLIENT_SECRET,
          refresh_token: env.GOOGLE_ADS_REFRESH_TOKEN, grant_type: 'refresh_token',
        }),
      });
      const tj = await tr.json();
      if (!tr.ok || !tj.access_token) throw new Error('Google Ads OAuth token failed');
      accessToken = tj.access_token;
      return accessToken;
    }

    let updated = 0;
    for (const o of candidates.rows) {
      const sub = o.stripe_subscription_id
        ? await one('SELECT replaced_at FROM aag_subscriptions WHERE stripe_subscription_id=$1', [o.stripe_subscription_id])
        : null;
      const { rows: doneOffers } = await db.query(`SELECT step, quantity FROM aag_offer_choices WHERE order_id=$1 AND state='done'`, [o.id]);
      const addonRow = await one(`SELECT state FROM aag_addon WHERE order_id=$1`, [o.id]);
      const receiptRow = await one(`SELECT shop_order FROM aag_receipt_units WHERE order_id=$1`, [o.id]).catch(() => null);
      const gp = computeGrossProfit({
        option: o.option,
        monthlyReplaced: Boolean(sub && sub.replaced_at),
        offers: doneOffers,
        addonDone: Boolean(addonRow && addonRow.state === 'done'),
        receiptUnitDone: Boolean(receiptRow && receiptRow.shop_order),
      });
      if (o.ads_restated_cents === gp.finalGpCents) continue;
      // If no upsell/replacement changed the initial value sent at checkout, mark synced with no API call.
      if (o.ads_restated_cents == null && gp.finalGpCents === gp.initialGpCents) {
        await db.query('UPDATE aag_orders SET ads_restated_cents=$2, ads_restated_at=$3 WHERE id=$1', [o.id, gp.finalGpCents, now]);
        continue;
      }
      const token = await getAdsToken();
      const headers = { Authorization: 'Bearer ' + token, 'Content-Type': 'application/json', 'login-customer-id': GOOGLE_ADS_CID };
      if (env.GOOGLE_ADS_DEVELOPER_TOKEN) headers['developer-token'] = env.GOOGLE_ADS_DEVELOPER_TOKEN;
      const adjTime = new Date(now).toISOString().replace('T', ' ').slice(0, 19) + '+00:00';
      const body = {
        conversionAdjustments: [{
          conversionAction: GOOGLE_ADS_AAG_ACTION,
          adjustmentType: 'RESTATEMENT',
          orderId: o.id,
          adjustmentDateTime: adjTime,
          restatementValue: { adjustedValue: Number((gp.finalGpCents / 100).toFixed(2)), currencyCode: 'USD' },
        }],
        partialFailure: true,
      };
      const r = await fetchImpl(`https://googleads.googleapis.com/v25/customers/${GOOGLE_ADS_CID}:uploadConversionAdjustments`, {
        method: 'POST', headers, body: JSON.stringify(body),
      });
      const j = await r.json().catch(() => ({}));
      if (!r.ok) { log.error('AAG Google Ads restatement HTTP', r.status, o.id, JSON.stringify(j).slice(0, 200)); continue; }
      const pf = j.partialFailureError;
      if (!pf) {
        await db.query('UPDATE aag_orders SET ads_restated_cents=$2, ads_restated_at=$3 WHERE id=$1', [o.id, gp.finalGpCents, now]);
        updated++;
      } else {
        const msg = JSON.stringify(pf);
        const ageHours = (new Date(now).getTime() - new Date(o.paid_at).getTime()) / 3600000;
        if (msg.includes('CONVERSION_NOT_FOUND') && ageHours >= 48) {
          // Non-Google-Ads buyer (or never clicked an ad): stop retrying after 48h.
          await db.query('UPDATE aag_orders SET ads_restated_cents=$2, ads_restated_at=$3 WHERE id=$1', [o.id, gp.finalGpCents, now]);
        } else {
          log.warn('AAG Google Ads restatement deferred', o.id, msg.slice(0, 240));
        }
      }
    }
    return updated;
  }

  async function syncSubscription(sub) {
    const row = await one('SELECT * FROM aag_subscriptions WHERE stripe_subscription_id=$1', [sub.id]);
    if (!row) return false;
    const gone = sub.status === 'canceled' || sub.status === 'incomplete_expired' || sub.cancel_at_period_end === true;
    const next = gone ? null : new Date((sub.status === 'trialing' && sub.trial_end ? sub.trial_end : sub.current_period_end) * 1000);
    const renewed = Boolean(await one(`SELECT 1 FROM aag_charges WHERE order_id=$1 AND kind='renewal' LIMIT 1`, [row.order_id]));
    await db.query(`UPDATE aag_subscriptions SET status=$2, next_charge_at=$3, canceled_at = CASE WHEN $4 THEN COALESCE(canceled_at, now()) ELSE NULL END,
      first_charge_at = CASE WHEN reminder_sent_at IS NULL AND $5::timestamptz IS NOT NULL AND $6::boolean = false THEN $5 ELSE first_charge_at END
      WHERE stripe_subscription_id=$1`, [sub.id, sub.status, next, gone, !gone && sub.status === 'trialing' && sub.trial_end ? new Date(sub.trial_end * 1000) : null, renewed]);
    // A plan replaced by the Upsell 1 prepaid pack gets no "cancelled" email: the upgrade email already explains it.
    if (gone && !row.cancel_email_sent_at && !row.replaced_at) {
      const claim = await db.query('UPDATE aag_subscriptions SET cancel_email_sent_at=now() WHERE stripe_subscription_id=$1 AND cancel_email_sent_at IS NULL RETURNING order_id', [sub.id]);
      if (claim.rowCount) {
        const order = await one('SELECT * FROM aag_orders WHERE id=$1', [row.order_id]);
        const mail = cancelEmail(order);
        if (!await send(order.email, mail[0], mail[1])) {
          await db.query('UPDATE aag_subscriptions SET cancel_email_sent_at=NULL WHERE stripe_subscription_id=$1', [sub.id]);
        }
      }
    }
    return true;
  }

  // Only ids are taken from the event; the invoice or subscription itself is read again from Stripe.
  function invoiceSubId(inv) {
    return (typeof inv.subscription === 'string' && inv.subscription) || (inv.subscription && inv.subscription.id)
      || (inv.parent && inv.parent.subscription_details && inv.parent.subscription_details.subscription) || null;
  }
  async function handleEvent(event) {
    const obj = event.data.object, s = stripe();
    await ready();
    if (event.type === 'invoice.paid') return processPaidInvoice(await s.invoices.retrieve(obj.id));
    if (event.type === 'customer.subscription.updated' || event.type === 'customer.subscription.deleted') {
      if (!await one('SELECT 1 FROM aag_subscriptions WHERE stripe_subscription_id=$1', [obj.id])) return false;
      return syncSubscription(await s.subscriptions.retrieve(obj.id));
    }
    if (event.type === 'invoice.upcoming') {
      const subId = invoiceSubId(obj);
      const row = subId && await one('SELECT * FROM aag_subscriptions WHERE stripe_subscription_id=$1', [subId]);
      if (!row || row.reminder_sent_at) return false;
      const sub = await s.subscriptions.retrieve(subId);
      if (sub.status === 'trialing' && !sub.cancel_at_period_end && new Date(sub.trial_end * 1000).getTime() === new Date(row.first_charge_at).getTime()) {
        return sendReminder(subId, new Date(sub.trial_end * 1000));
      }
      return false;
    }
    if (event.type === 'invoice.payment_failed') {
      const inv = await s.invoices.retrieve(obj.id);
      const subId = invoiceSubId(inv);
      const row = subId && await one('SELECT * FROM aag_subscriptions WHERE stripe_subscription_id=$1', [subId]);
      if (!row || inv.status !== 'open' || inv.paid || inv.billing_reason !== 'subscription_cycle') return false;
      const claim = await db.query(`UPDATE aag_subscriptions SET failed_email_invoice=$2 WHERE stripe_subscription_id=$1
        AND failed_email_invoice IS DISTINCT FROM $2 RETURNING order_id`, [subId, inv.id]);
      if (!claim.rowCount) return false;
      const order = await one('SELECT * FROM aag_orders WHERE id=$1', [row.order_id]);
      const mail = failedEmail(order);
      return send(order.email, mail[0], mail[1]);
    }
    return false;
  }

  // ------------------------------------------------------------------ what the thank-you and account pages show
  async function summary(id, allowFinish) {
    await ready();
    let order = await one('SELECT * FROM aag_orders WHERE id=$1 AND mode=$2', [id, MODE]);
    if (!order) throw new AagError(404, 'We could not find that order.');
    let charge = await one(`SELECT * FROM aag_charges WHERE stripe_invoice_id=$1`, [order.stripe_invoice_id]);
    let awaitingPayment = false;
    // The webhook normally gets here first. If it is late, the thank-you page finishes the order itself.
    if (allowFinish && (!charge || charge.state !== 'done')) {
      const inv = await stripe().invoices.retrieve(order.stripe_invoice_id,{expand:['payment_intent']});
      awaitingPayment = ['processing','requires_capture','succeeded'].includes(inv.payment_intent?.status);
      if (inv.status === 'paid') {
        try { await processPaidInvoice(inv); } catch (e) { log.error('AAG finish on return failed:', e.message); }
        order = await one('SELECT * FROM aag_orders WHERE id=$1', [id]);
        charge = await one(`SELECT * FROM aag_charges WHERE stripe_invoice_id=$1`, [order.stripe_invoice_id]);
      }
    }
    let pending = (awaitingPayment || order.status === 'paid') && (!charge || charge.state !== 'done');
    // A browser return may outrun a webhook. Never draw or track a partial total.
    const open = await db.query("SELECT invoice_id FROM aag_offer_choices WHERE order_id=$1 AND state='open' UNION ALL SELECT invoice_id FROM aag_addon WHERE order_id=$1 AND state='open'",[id]);
    for (const item of open.rows) {
      if (!allowFinish) { pending = true; break; }
      const inv = await stripe().invoices.retrieve(item.invoice_id,{expand:['payment_intent']});
      if (inv.status === 'paid') {
        try { await upgrades.paid(inv); }
        catch (e) { pending=true; log.error('AAG upgrade reconciliation', e.message); }
      } else if (inv.status !== 'void' && inv.payment_intent?.status !== 'requires_payment_method') pending=true;
    }
    if (pending) return {mode:MODE,status:'processing',option:order.option};
    const sub = order.stripe_subscription_id ? await one('SELECT * FROM aag_subscriptions WHERE stripe_subscription_id=$1', [order.stripe_subscription_id]) : null;
    const { rows: done } = await db.query(`SELECT step, quantity, keep_monthly, charged_cents, shop_order FROM aag_offer_choices
      WHERE order_id=$1 AND state='done' ORDER BY step`, [id]);
    const offers = done.map(r => ({ step: r.step, title: OFFERS[r.step].title, quantity: r.quantity, unit: OFFERS[r.step].unit,
      chargedCents: r.charged_cents, keepMonthly: r.keep_monthly, orderName: r.shop_order || null }));
    const receiptUnit = await upgrades.receiptUnit.receipt(id);
    const addon = await upgrades.addon.receipt(id);
    if (addon) offers.unshift(addon);
    const monthlyReplaced = Boolean(sub && sub.replaced_at);
    const gp = computeGrossProfit({
      option: order.option,
      monthlyReplaced,
      offers: done,
      addonDone: Boolean(addon),
      receiptUnitDone: Boolean(receiptUnit),
    });
    return {
      mode: MODE, status: order.status, option: order.option, total: order.amount_cents / 100, currency: 'USD', firstName: order.first_name,
      ...(receiptUnit ? {receiptUnit} : {}),
      orderName: charge && charge.shopify_order_name || null, tracked: !!order.tracked_at,
      subscriptionCanceled: Boolean(sub && sub.canceled_at), monthlyReplaced,
      firstCharge: sub && !sub.canceled_at && sub.first_charge_at ? longDate(sub.first_charge_at) : null,
      monthly: order.option === 'trial' && !(sub && sub.canceled_at) ? PRICE.monthly / 100 : null,
      offers, chargedTodayCents: order.amount_cents + offers.reduce((sum, o) => sum + (o.chargedCents || 0), 0),
      initialGrossProfitCents: gp.initialGpCents, grossProfitCents: gp.finalGpCents,
      descriptor: DESCRIPTOR, trialDays: TRIAL_DAYS_LIVE, backorderDelay: BACKORDER_DELAY || null,
    };
  }

  async function account(id) {
    const order = await one('SELECT * FROM aag_orders WHERE id=$1 AND mode=$2', [id, MODE]);
    if (!order) throw new AagError(404, 'We could not find that order.');
    const out = { mode: MODE, firstName: order.first_name, option: order.option, monthly: PRICE.monthly / 100, active: false, canSkip: false, nextCharge: null, status: 'none', replaced: false };
    if (!order.stripe_subscription_id) return { order, out };
    const sub = await stripe().subscriptions.retrieve(order.stripe_subscription_id);
    await syncSubscription(sub).catch(() => {});
    const row = await one('SELECT replaced_at FROM aag_subscriptions WHERE stripe_subscription_id=$1', [sub.id]);
    out.replaced = Boolean(row && row.replaced_at);
    const live = ['trialing', 'active', 'past_due'].includes(sub.status) && !sub.cancel_at_period_end;
    out.status = live ? sub.status : 'cancelled';
    out.active = live;
    if (live) {
      const at = (sub.status === 'trialing' && sub.trial_end ? sub.trial_end : sub.current_period_end) * 1000;
      out.nextCharge = longDate(at);
      out.nextChargeIfSkipped = longDate(at + CYCLE_DAYS * 86400000);
      out.canSkip = sub.status !== 'past_due';
    }
    return { order, sub, out };
  }

  let portalId = null;
  async function portalConfig() {
    if (portalId) return portalId;
    const s = stripe();
    const list = await s.billingPortal.configurations.list({ limit: 100 });
    const mine = list.data.find(c => c.metadata && c.metadata.funnel === 'aag' && c.active);
    portalId = mine ? mine.id : (await s.billingPortal.configurations.create({
      metadata: { funnel: 'aag' },
      business_profile: { headline: 'Update the card for your All American Greens delivery', privacy_policy_url: PAGES.privacy, terms_of_service_url: PAGES.terms },
      features: { payment_method_update: { enabled: true }, invoice_history: { enabled: true }, customer_update: { enabled: false },
        subscription_cancel: { enabled: false } },
    })).id;
    return portalId;
  }

  // ------------------------------------------------------------------ routes
  const upgrades = createOffers({ db, stripe, shopify, env, mode: MODE, key: LINK_SECRET, ready, available, greensPaused: PAUSED, makeOrder: createShopifyOrder,
    grant: grantLifetime || (async () => { throw new Error('Lifetime grant is not wired'); }),
    eligible: eligibleLifetime || (async () => false), onPaid: sendUpgradeEmail, variants: VARIANTS, AagError, log });

  function router() {
    const r = express.Router();
    const json = express.json({ limit: '20kb' });
    // `trust proxy` is off app-wide, so the default key would be Railway's proxy and every buyer would share one bucket.
    // Key on the visitor's own forwarded address instead (same approach as the Abs By AI cart limiter).
    const clientIp = req => { const xff = String(req.headers['x-forwarded-for'] || '').split(',')[0].trim(); return xff || req.socket?.remoteAddress || req.ip || 'unknown'; };
    const limiter = (max, minutes) => rateLimit({ windowMs: minutes * 60000, max, standardHeaders: true, legacyHeaders: false,
      keyGenerator: clientIp, validate: false,
      message: { error: 'Too many tries. Please wait a few minutes and try again.' } });
    const origin = (req, res, next) => {
      const o = req.headers.origin;
      if (o && !ORIGINS.includes(o)) return res.status(403).json({ error: 'Not allowed.' });
      next();
    };
    const fail = (res, e, what) => {
      if (e instanceof AagError) return res.status(e.status).json({ error: e.message, field: e.field });
      if (e && e.type === 'StripeCardError') return res.status(402).json({ error: e.message });
      log.error(`AAG ${what} failed:`, e && e.message);
      res.status(500).json({ error: `Something went wrong and your order was not placed. Please try again, or email ${SUPPORT}.` });
    };
    const open = () => !PAUSED && MODE !== 'off' && !!PK && LIVE_READY;

    r.post('/api/aag/stripe-webhook', express.raw({ type: 'application/json' }), async (req, res) => {
      if (MODE === 'off' || !WH) return res.status(503).send('not configured');
      let event;
      try { event = stripe().webhooks.constructEvent(req.body, req.headers['stripe-signature'], WH); }
      catch (e) { return res.status(400).send('bad signature'); }
      try { await handleEvent(event); res.json({ received: true }); }
      catch (e) { log.error('AAG webhook', event.type, e.message); res.status(500).send('retry'); }
    });

    r.get('/api/aag/config', (req, res) => {
      res.set('Cache-Control', 'no-store');
      res.json({ mode: MODE, checkoutVersion: 3, offerVersion: 2, open: open(), paused: PAUSED, soldOut: PAUSED, publishableKey: PK || null, upsells: upgrades.enabled(),
        trialDays: TRIAL_DAYS_LIVE, backorderDelay: BACKORDER_DELAY || null,
        prices: { single: PRICE.single, shipping: PRICE.ship, monthly: PRICE.monthly },
        offers: Object.fromEntries(Object.entries(OFFERS).map(([k, o]) => [k, { title: o.title, packages: o.packages }])), states: STATES });
    });

    r.post('/api/aag/order', origin, limiter(20, 10), json, async (req, res) => {
      try {
        if (PAUSED && !(req.body && (req.body.checkoutAttempt || req.body.orderId)))
          throw new AagError(409, 'All American Greens is currently sold out.');
        if (!PAUSED && !open()) throw new AagError(503, `Ordering is not open yet. Please email ${SUPPORT} and we will let you know when it is.`);
        if (PAUSED && (MODE === 'off' || !PK || !LIVE_READY))
          throw new AagError(409, 'All American Greens is currently sold out.');
        res.json(await createOrder(req.body, { ip: clientIp(req), ua: req.headers['user-agent'], testKey: req.headers['x-aag-test-key'] }));
      } catch (e) { fail(res, e, 'order'); }
    });

    const offerRoute = async (req, res) => {
      res.set('Cache-Control', 'no-store');
      try { res.json(await upgrades.action(clean(req.params.id, 40), req.body || {})); }
      catch (e) {
        if (e instanceof AagError) return res.status(e.status).json({ error: e.message });
        if (e && e.type === 'StripeCardError') return res.status(402).json({ error: e.message });
        log.error('AAG upgrade failed:', e && e.message);
        res.status(503).json({ error: 'We could not confirm this upgrade. Retry to check its status. Your original order is safe.' });
      }
    };
    r.post('/api/aag/order/:id/offers', origin, limiter(120, 10), json, offerRoute);
    r.post('/api/aag/order/:id/upgrade', origin, limiter(120, 10), json, offerRoute);

    r.get('/api/aag/order/:id', limiter(60, 10), async (req, res) => {
      try { res.set('Cache-Control', 'no-store'); res.json(await summary(clean(req.params.id, 40), true)); }
      catch (e) { fail(res, e, 'summary'); }
    });

    // The thank-you page asks before it reports the sale, so a reload or a second device never counts it twice.
    r.post('/api/aag/order/:id/tracked', origin, limiter(60, 10), async (req, res) => {
      try {
        await ready();
        const final = await summary(clean(req.params.id,40),true);
        if (final.status !== 'paid' || !final.orderName) return res.json({first:false});
        const q = await db.query(`UPDATE aag_orders SET tracked_at=now() WHERE id=$1 AND mode=$2 AND status='paid' AND tracked_at IS NULL RETURNING id`,
          [clean(req.params.id, 40), MODE]);
        res.json({ first: q.rowCount === 1, chargedTodayCents:final.chargedTodayCents, grossProfitCents: final.grossProfitCents, initialGrossProfitCents: final.initialGrossProfitCents });
      } catch (e) { fail(res, e, 'tracked'); }
    });

    const guard = (req, res) => {
      const id = clean(req.params.id, 40), k = String(req.query.k || (req.body && req.body.k) || '');
      if (!linkOk(id, k)) { res.status(403).json({ error: 'This link is not valid. Please use the link in your order email.' }); return null; }
      return id;
    };
    r.get('/api/aag/account/:id', limiter(60, 10), async (req, res) => {
      try { await ready(); const id = guard(req, res); if (!id) return; res.set('Cache-Control', 'no-store'); res.json((await account(id)).out); }
      catch (e) { fail(res, e, 'account'); }
    });
    r.post('/api/aag/account/:id/:action', origin, limiter(20, 10), json, async (req, res) => {
      try {
        await ready();
        const id = guard(req, res); if (!id) return;
        const { order, sub, out } = await account(id);
        const action = req.params.action;
        if (action === 'card') {
          const configuration = await portalConfig().catch(e => { log.error('AAG portal settings failed:', e.message); return undefined; });
          const portal = await stripe().billingPortal.sessions.create({ customer: order.stripe_customer_id, return_url: accountLink(id), configuration,
            flow_data: { type: 'payment_method_update' } }).catch(() => stripe().billingPortal.sessions.create({ customer: order.stripe_customer_id, return_url: accountLink(id), configuration }));
          return res.json({ url: portal.url });
        }
        if (!sub || !out.active) throw new AagError(400, 'Your monthly delivery is already cancelled.');
        if (action === 'cancel') {
          const done = await stripe().subscriptions.cancel(sub.id);
          await syncSubscription(done);
        } else if (action === 'skip') {
          if (!out.canSkip) throw new AagError(400, 'Please update your card first.');
          const base = sub.status === 'trialing' && sub.trial_end ? sub.trial_end : sub.current_period_end;
          const moved = await stripe().subscriptions.update(sub.id, { trial_end: base + CYCLE_DAYS * 86400, proration_behavior: 'none' });
          await syncSubscription(moved);
        } else throw new AagError(404, 'Not found.');
        res.json((await account(id)).out);
      } catch (e) { fail(res, e, 'account action'); }
    });

    // Test mode only: the proof scripts run the reminder sweep at a Stripe test clock's date.
    r.post('/api/aag/test/sweep', json, async (req, res) => {
      if (!TEST_KEY || req.headers['x-aag-test-key'] !== TEST_KEY) return res.status(404).end();
      try { res.json(await sweep(new Date(req.body && req.body.now ? req.body.now : Date.now()))); } catch (e) { fail(res, e, 'sweep'); }
    });
    return r;
  }

  function startStoreNotices() {
    if (MODE !== 'live' || !db || !RESEND || SHOP !== '1yar3v-ie.myshopify.com' ||
        !BACKORDER_DELAY || VARIANTS.greens !== '68915171754306') return;
    const check = require('./shopify-greens-notice').createStoreNotices({
      db, shopify, log,
      deliver: (order, key) => send(order.email, 'Shipping update for order ' + order.name,
        shell('All American Greens shipping update',
          '<p>The All American Greens in order <b>' + esc(order.name) + '</b> is on backorder. ' +
          'Please expect a shipping delay of <b>' + esc(BACKORDER_DELAY) + '</b>.</p>' +
          '<p>This delay applies only to All American Greens.</p>'), FROM, key)
    });
    const run = () => check().catch(() => log.error('Shopify Greens backorder check failed. Will retry.'));
    setTimeout(run, 15000).unref();
    setInterval(run, 120000).unref();
  }

  return { router, sweep, startStoreNotices, mode: MODE, internals: { createOrder, processPaidInvoice, handleEvent, summary, account, accountLink, prices, createShopifyOrder,
    confirmationEmail, reminderEmail, renewalEmail, cancelEmail, failedEmail, upgradeEmail, upgrades, restateGoogleAdsGrossProfit, computeGrossProfit,
    variantsReady: () => variantsReady(VARIANTS) } };
}

module.exports = { createAagCheckout, PRICE, GROSS_PROFIT, computeGrossProfit, STATES, PAGES };

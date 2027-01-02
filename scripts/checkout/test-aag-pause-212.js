// Unified #212 pause verification: isolated tests for All American Greens sales pause
// across front-end trial/single, stale checkout sessions, upsell 1 bundles (3/6/9),
// extra-unit downsell, GAT step-4 Greens upsell, GAT receipt Greens add-on, and cart recovery.
// Zero live network calls, zero live charges or orders.
'use strict';
const assert = require('node:assert/strict');
const crypto = require('node:crypto');
const http = require('node:http');
const { newDb } = require('pg-mem');
const express = require('express');
const rateLimit = require('express-rate-limit');

const { createAagCheckout } = require('../../aag-checkout');
const { createGatCheckout } = require('../../gat-checkout');
const { createFunnelEmails } = require('../../funnel-emails');

function fakeStripe() {
  let seq = 1;
  const customers = new Map();
  const invoices = new Map();
  const pis = new Map();
  const subs = new Map();
  const prices = [
    { id: 'price_m', lookup_key: 'aag_monthly_6700', unit_amount: 6700, active: true, product: { id: 'prod_aag' } },
    { id: 'price_s', lookup_key: 'aag_single_9700', unit_amount: 9700, active: true, product: { id: 'prod_aag' } },
    { id: 'price_sh', lookup_key: 'aag_ship_999', unit_amount: 999, active: true, product: { id: 'prod_ship' } },
    { id: 'price_gm', lookup_key: 'gat_monthly_6700', unit_amount: 6700, active: true, product: { id: 'prod_gat' } },
    { id: 'price_gs', lookup_key: 'gat_single_9700', unit_amount: 9700, active: true, product: { id: 'prod_gat' } },
    { id: 'price_gsh', lookup_key: 'gat_ship_999', unit_amount: 999, active: true, product: { id: 'prod_gship' } },
  ];
  let writes = 0;
  const api = {
    stats: () => ({ writes, invoices: invoices.size, customers: customers.size, subs: subs.size }),
    markPaid(invId) {
      const inv = invoices.get(invId);
      inv.status = 'paid';
      inv.amount_paid = inv.amount_due;
      inv.payment_intent.status = 'succeeded';
      inv.payment_intent.amount_received = inv.amount_due;
      inv.payment_intent.payment_method = 'pm_test_1';
      pis.set(inv.payment_intent.id, inv.payment_intent);
    },
    prices: {
      list: async ({ lookup_keys }) => ({ data: prices.filter(p => lookup_keys.includes(p.lookup_key)) }),
    },
    customers: {
      create: async (p) => { writes++; const c = { id: 'cus_' + seq++, ...p }; customers.set(c.id, c); return c; },
      update: async (id, p) => { writes++; const c = { ...(customers.get(id) || { id }), ...p }; customers.set(id, c); return c; },
    },
    invoices: {
      create: async (p) => {
        writes++;
        const id = 'in_' + seq++;
        const inv = { id, status: 'draft', currency: 'usd', livemode: true, customer: p.customer, metadata: p.metadata || {}, default_payment_method: p.default_payment_method, amount_due: 0, amount_paid: 0, subtotal: 0, total: 0 };
        invoices.set(id, inv);
        return inv;
      },
      finalizeInvoice: async (id) => {
        writes++;
        const inv = invoices.get(id);
        inv.status = 'open';
        const pi = { id: 'pi_' + seq++, client_secret: 'sec_' + id, amount: inv.amount_due, currency: 'usd', customer: inv.customer, invoice: id, status: 'requires_payment_method', livemode: true, payment_method: inv.default_payment_method || null };
        pis.set(pi.id, pi);
        inv.payment_intent = pi;
        return inv;
      },
      retrieve: async (id) => invoices.get(id),
      voidInvoice: async (id) => { writes++; const inv = invoices.get(id); inv.status = 'void'; return inv; },
    },
    invoiceItems: {
      create: async (p) => {
        writes++;
        const inv = invoices.get(p.invoice);
        const amt = p.amount != null ? p.amount : (prices.find(x => x.id === p.price)?.unit_amount || 0);
        inv.amount_due += amt;
        inv.subtotal += amt;
        inv.total += amt;
        return { id: 'ii_' + seq++ };
      },
    },
    subscriptions: {
      create: async (p) => {
        writes++;
        const invId = 'in_' + seq++;
        const pi = { id: 'pi_' + seq++, client_secret: 'sec_' + invId, amount: 999, currency: 'usd', customer: p.customer, invoice: invId, status: 'requires_payment_method', livemode: true, payment_method: null };
        pis.set(pi.id, pi);
        const inv = { id: invId, status: 'open', currency: 'usd', livemode: true, customer: p.customer, metadata: p.metadata || {}, amount_due: 999, amount_paid: 0, subtotal: 999, total: 999, payment_intent: pi };
        invoices.set(invId, inv);
        const nowSec = Math.floor(Date.now() / 1000);
        const sub = { id: 'sub_' + seq++, customer: p.customer, status: 'trialing', trial_end: nowSec + 30 * 86400, current_period_end: nowSec + 30 * 86400, cancel_at_period_end: false, latest_invoice: inv };
        subs.set(sub.id, sub);
        inv.subscription = sub.id;
        return sub;
      },
      retrieve: async (id) => subs.get(id),
      cancel: async (id) => { writes++; const s = subs.get(id); s.status = 'canceled'; return s; },
      update: async (id, p) => { writes++; const s = subs.get(id); Object.assign(s, p); return s; },
    },
    paymentIntents: {
      retrieve: async (id) => pis.get(id),
      update: async (id, p) => { writes++; const pi = pis.get(id); Object.assign(pi, p); return pi; },
    },
    billingPortal: {
      configurations: { list: async () => ({ data: [{ id: 'bpc_1', active: true, metadata: { funnel: 'aag' } }] }) },
      sessions: { create: async () => ({ url: 'https://billing.stripe.test/session' }) },
    },
    webhooks: {
      constructEvent: () => { throw new Error('bad sig'); },
    },
  };
  return api;
}

function makeFakeFetch({ greensQty = 25, greensPolicy = 'CONTINUE', greensAvailable = true } = {}) {
  let orderSeq = 2000;
  return async (url, opts) => {
    if (String(url).includes('/admin/oauth/access_token')) {
      return { ok: true, status: 200, json: async () => ({ access_token: 'tok_test', expires_in: 3600 }) };
    }
    if (String(url).includes('/graphql.json')) {
      const body = JSON.parse(opts.body);
      const q = body.query || '';
      if (q.includes('nodes(ids:$ids)')) {
        const nodes = (body.variables.ids || []).map(id => {
          const isGreens = /68915171754306|68915171787074|68915171819842/.test(id);
          return {
            id,
            availableForSale: isGreens ? greensAvailable : true,
            inventoryQuantity: isGreens ? greensQty : 10,
            inventoryPolicy: isGreens ? greensPolicy : 'CONTINUE',
            inventoryItem: { tracked: isGreens, requiresShipping: true },
            product: { status: 'ACTIVE' },
          };
        });
        return { ok: true, status: 200, json: async () => ({ data: { nodes } }) };
      }
      if (q.includes('productVariant(id:')) {
        const id = body.variables?.id || 'gid://shopify/ProductVariant/68915171754306';
        const isGreens = id.includes('68915171754306');
        return {
          ok: true, status: 200,
          json: async () => ({
            data: {
              productVariant: isGreens
                ? { title: '1 tub', sku: 'ROC937', product: { title: 'All American Greens', status: 'ACTIVE' }, availableForSale: greensAvailable, sellableOnlineQuantity: greensQty, inventoryItem: { requiresShipping: true, tracked: true } }
                : { title: 'Default Title', sku: 'DANIE-MV-6013', product: { title: 'Great Again T', status: 'ACTIVE' }, availableForSale: true, sellableOnlineQuantity: 10, inventoryItem: { requiresShipping: true, tracked: false } },
            },
          }),
        };
      }
      if (q.includes('orders(first: 1')) {
        return { ok: true, status: 200, json: async () => ({ data: { orders: { nodes: [] } } }) };
      }
      if (q.includes('orderCreate')) {
        orderSeq++;
        return { ok: true, status: 200, json: async () => ({ data: { orderCreate: { order: { id: 'gid://shopify/Order/' + orderSeq, name: '#' + orderSeq }, userErrors: [] } } }) };
      }
    }
    if (String(url).includes('api.resend.com')) {
      return { ok: true, status: 200, json: async () => ({ id: 'em_test_1' }), text: async () => 'ok' };
    }
    throw new Error('Unexpected fetch URL: ' + url);
  };
}

function makePool() {
  const mem = newDb({ autoCreateForeignKeyIndices: true });
  const pg = mem.adapters.createPg();
  const pool = new pg.Pool();
  const seenDdl = new Set();
  const origQuery = pool.query.bind(pool);
  pool.query = async (sql, args) => {
    if (typeof sql === 'string' && sql.includes('CREATE TABLE IF NOT EXISTS')) {
      if (seenDdl.has(sql)) return { rows: [], rowCount: 0 };
      seenDdl.add(sql);
    }
    return origQuery(sql, args);
  };
  return pool;
}

const VALID_BUYER = {
  firstName: 'Test',
  lastName: 'Buyer',
  email: 'buyer@example.com',
  phone: '5125550199',
  shipping: { address1: '100 Main St', city: 'Austin', state: 'TX', zip: '78701', country: 'US' },
  agree: true,
};

async function reqJson(server, method, path, body) {
  const port = server.address().port;
  const r = await fetch(`http://127.0.0.1:${port}${path}`, {
    method,
    headers: { 'Content-Type': 'application/json', Origin: 'https://shop.sixpackabs.com' },
    body: body === undefined ? undefined : JSON.stringify(body),
  });
  const json = await r.json().catch(() => ({}));
  return { status: r.status, body: json };
}

(async () => {
  const pool = makePool();
  const st = fakeStripe();
  // Deliberately simulate live Shopify stock > 0 with CONTINUE to prove PAUSED still blocks without falsifying inventory!
  const fetchInStock = makeFakeFetch({ greensQty: 25, greensPolicy: 'CONTINUE', greensAvailable: true });

  const baseEnv = {
    AAG_STRIPE_SECRET_KEY: 'sk_live_fixture',
    AAG_STRIPE_PUBLISHABLE_KEY: 'pk_live_fixture',
    AAG_STRIPE_WEBHOOK_SECRET: 'whsec_live_fixture',
    AAG_LINK_SECRET: 'aag_secret_key_for_tests_only_123456',
    AAG_SHOPIFY_SHOP: '1yar3v-ie.myshopify.com',
    AAG_SHOPIFY_CLIENT_ID: 'cid',
    AAG_SHOPIFY_CLIENT_SECRET: 'csec',
    AAG_SHOPIFY_VARIANT_ID: '68915171754306',
    AAG_UPSELL_EB_AM_VARIANT_ID: '68049478943042',
    AAG_UPSELL_EB_PM_VARIANT_ID: '68049478582594',
    AAG_UPSELL_ACV_VARIANT_ID: '68915171950914',
    AAG_PACK_VARIANTS: JSON.stringify({
      '1:3': ['68915171787074'], '1:6': ['68915171819842'], '1:9': ['68915171819842', '68915171787074'],
      '2:1': ['68049478943042', '68049478582594'], '2:3': ['68049484251458', '68049483235650'], '2:6': ['68049484579138', '68049483596098'],
      '3:1': ['68915171950914'], '3:3': ['68915171983682'], '3:6': ['68915172016450'],
    }),
    AAG_UPSELLS_OPEN: '1',
    AAG_RECEIPT_ADDON: 'live:gat:4700:DANIE-MV-6013',
    AAG_BACKORDER_MODE: '1',
    AAG_BACKORDER_DELAY: '4 to 6 weeks',
    AAG_CART_RECOVERY_ENABLED: 'true',
    AAG_RETENTION_EMAILS_ENABLED: 'true',
    GAT_STRIPE_SECRET_KEY: 'sk_live_gat_fixture',
    GAT_STRIPE_PUBLISHABLE_KEY: 'pk_live_gat_fixture',
    GAT_STRIPE_WEBHOOK_SECRET: 'whsec_live_gat_fixture',
    GAT_LINK_SECRET: 'gat_secret_key_for_tests_only_123456',
    GAT_SHOPIFY_SHOP: '1yar3v-ie.myshopify.com',
    GAT_SHOPIFY_CLIENT_ID: 'cid',
    GAT_SHOPIFY_CLIENT_SECRET: 'csec',
    GAT_UPSELLS_OPEN: '1',
    GAT_RECEIPT_ADDON: 'live:aag:4700:ROC937',
    GAT_GREENS_UPSELL: 'live:Rocktomic:ROC937',
    GAT_TAX_CODE_SUPPLEMENT: 'txcd_40060003',
    GAT_CART_RECOVERY_ENABLED: 'true',
    GAT_RETENTION_EMAILS_ENABLED: 'true',
  };

  // Phase 1: create one unpaid pending AAG session + one paid AAG order + one paid GAT order BEFORE pause
  const aagPre = createAagCheckout({ db: pool, dbReady: Promise.resolve(), express, rateLimit, env: baseEnv, fetchImpl: fetchInStock, stripeFactory: () => st, grantLifetime: async () => {}, eligibleLifetime: async () => true, log: { log(){}, warn(){}, error(){} } });
  const gatPre = createGatCheckout({ db: pool, dbReady: Promise.resolve(), express, rateLimit, env: baseEnv, fetchImpl: fetchInStock, stripeFactory: () => st, grantLifetime: async () => {}, eligibleLifetime: async () => true, log: { log(){}, warn(){}, error(){} } });

  const staleAttempt = crypto.randomBytes(32).toString('hex');
  const staleOrder = await aagPre.internals.createOrder({ ...VALID_BUYER, option: 'trial', checkoutAttempt: staleAttempt }, { ip: '127.0.0.1', ua: 'test' });
  assert.ok(staleOrder.clientSecret, 'pre-pause pending session created');

  const paidAttempt = crypto.randomBytes(32).toString('hex');
  const paidOrder = await aagPre.internals.createOrder({ ...VALID_BUYER, option: 'trial', checkoutAttempt: paidAttempt }, { ip: '127.0.0.1', ua: 'test' });
  const paidRowDb = (await pool.query('SELECT stripe_invoice_id FROM aag_orders WHERE id=$1', [paidOrder.orderId])).rows[0];
  st.markPaid(paidRowDb.stripe_invoice_id);
  await aagPre.internals.processPaidInvoice(await st.invoices.retrieve(paidRowDb.stripe_invoice_id));

  const gatAttempt = crypto.randomBytes(32).toString('hex');
  const gatPaid = await gatPre.internals.createOrder({ ...VALID_BUYER, option: 'single', checkoutAttempt: gatAttempt }, { ip: '127.0.0.1', ua: 'test' });
  const gatRowDb = (await pool.query('SELECT stripe_invoice_id FROM gat_orders WHERE id=$1', [gatPaid.orderId])).rows[0];
  st.markPaid(gatRowDb.stripe_invoice_id);
  await gatPre.internals.processPaidInvoice(await st.invoices.retrieve(gatRowDb.stripe_invoice_id));

  // Phase 2: mount PAUSED production server (AAG_SALES_PAUSED=1), STILL using fetchInStock (qty=25, CONTINUE)
  const pausedEnv = { ...baseEnv, AAG_SALES_PAUSED: '1' };
  const funnelEmails = createFunnelEmails({ db: pool, dbReady: Promise.resolve(), express, rateLimit, env: pausedEnv, fetchImpl: fetchInStock, log: { log(){}, warn(){}, error(){} } });
  const aagPaused = createAagCheckout({ db: pool, dbReady: Promise.resolve(), express, rateLimit, env: pausedEnv, fetchImpl: fetchInStock, stripeFactory: () => st, grantLifetime: async () => {}, eligibleLifetime: async () => true, funnelEmails, log: { log(){}, warn(){}, error(){} } });
  const gatPaused = createGatCheckout({ db: pool, dbReady: Promise.resolve(), express, rateLimit, env: pausedEnv, fetchImpl: fetchInStock, stripeFactory: () => st, grantLifetime: async () => {}, eligibleLifetime: async () => true, funnelEmails, log: { log(){}, warn(){}, error(){} } });

  const app = express();
  app.use(funnelEmails.router());
  app.use(gatPaused.router());
  app.use(aagPaused.router());
  const server = await new Promise(resolve => { const s = app.listen(0, '127.0.0.1', () => resolve(s)); });

  try {
    // 1. /api/aag/config shows closed, paused, soldOut, no stale backorderDelay
    const cfg = await reqJson(server, 'GET', '/api/aag/config');
    assert.equal(cfg.status, 200);
    assert.equal(cfg.body.open, false);
    assert.equal(cfg.body.paused, true);
    assert.equal(cfg.body.soldOut, true);
    assert.equal(cfg.body.backorderDelay, null);

    // 2. Fresh trial and single orders blocked with 409, zero Stripe writes
    const writesBefore = st.stats().writes;
    const trialRes = await reqJson(server, 'POST', '/api/aag/order', { ...VALID_BUYER, option: 'trial', checkoutAttempt: crypto.randomBytes(32).toString('hex') });
    assert.equal(trialRes.status, 409);
    assert.match(trialRes.body.error, /sold out/i);

    const singleRes = await reqJson(server, 'POST', '/api/aag/order', { ...VALID_BUYER, option: 'single', checkoutAttempt: crypto.randomBytes(32).toString('hex') });
    assert.equal(singleRes.status, 409);
    assert.match(singleRes.body.error, /sold out/i);

    const minimalRes = await reqJson(server, 'POST', '/api/aag/order', { option: 'single' });
    assert.equal(minimalRes.status, 409);

    // 3. Stale unpaid checkout session blocked with 409 (never returns clientSecret)
    const staleRes = await reqJson(server, 'POST', '/api/aag/order', { ...VALID_BUYER, option: 'trial', checkoutAttempt: staleAttempt, orderId: staleOrder.orderId });
    assert.equal(staleRes.status, 409);
    assert.equal(staleRes.body.clientSecret, undefined);
    assert.equal(st.stats().writes, writesBefore, 'zero Stripe writes on blocked attempts');

    // 4. Already-paid order reload still resumes cleanly
    const resumeRes = await reqJson(server, 'POST', '/api/aag/order', { ...VALID_BUYER, option: 'trial', checkoutAttempt: paidAttempt });
    assert.equal(resumeRes.status, 200);
    assert.equal(resumeRes.body.resume, true);
    assert.equal(resumeRes.body.orderId, paidOrder.orderId);

    // 5. AAG upsell 1 (3/6/9 Greens bundles) and extra-unit (1 extra Greens tub) blocked server-side,
    //    while in-flight buyer automatically advances to Step 2 (Eternal Burn AM + PM) and can continue without Greens!
    for (const qty of [3, 6, 9]) {
      const u1 = await reqJson(server, 'POST', `/api/aag/order/${paidOrder.orderId}/offers`, {
        token: paidOrder.offerToken, step: 1, action: 'accept', quantity: qty,
      });
      assert.equal(u1.status, 409, `step 1 qty ${qty} must be blocked`);
    }
    const extraRes = await reqJson(server, 'POST', `/api/aag/order/${paidOrder.orderId}/offers`, {
      token: paidOrder.offerToken, step: 'extra-unit', action: 'accept', quantity: 1, amount: 4700, total: 4700,
    });
    assert.equal(extraRes.status, 409, 'extra-unit Greens must be blocked');

    const statusRes = await reqJson(server, 'POST', `/api/aag/order/${paidOrder.orderId}/offers`, {
      token: paidOrder.offerToken, step: 1, action: 'status',
    });
    assert.equal(statusRes.status, 200);
    assert.equal(statusRes.body.step, 2, 'in-flight buyer skips Greens step 1 to Eternal Burn AM+PM (step 2)');

    // Decline steps 2, 3, 4 -> reaches step 5 (receipt), and Great Again T receipt add-on is still available!
    for (const step of [2, 3, 4]) {
      const d = await reqJson(server, 'POST', `/api/aag/order/${paidOrder.orderId}/offers`, {
        token: paidOrder.offerToken, step, action: 'decline',
      });
      assert.equal(d.status, 200);
      assert.equal(d.body.step, step + 1);
    }
    const aagToGatReceipt = await reqJson(server, 'POST', `/api/aag/order/${paidOrder.orderId}/offers`, {
      token: paidOrder.offerToken, step: 'receipt-unit', action: 'status', target: 'gat', amount: 4700,
    });
    assert.equal(aagToGatReceipt.status, 200);
    assert.equal(aagToGatReceipt.body.status, 'ready', 'AAG->GAT receipt add-on stays available');

    // 6. Existing AAG order summary & account self-service (skip/cancel) still work!
    const sumRes = await reqJson(server, 'GET', `/api/aag/order/${paidOrder.orderId}`);
    assert.equal(sumRes.status, 200);
    assert.equal(sumRes.body.status, 'paid');
    const acctUrl = new URL(aagPaused.internals.accountLink(paidOrder.orderId));
    const acctKey = acctUrl.searchParams.get('k');
    const acctRes = await reqJson(server, 'GET', `/api/aag/account/${paidOrder.orderId}?k=${acctKey}`);
    assert.equal(acctRes.status, 200);
    assert.equal(acctRes.body.active, true);

    // 7. Great Again T stays open, skips Greens at step 4 (presents Abs By AI instead),
    //    and hides/blocks GAT->AAG $47 receipt add-on!
    const gatCfg = await reqJson(server, 'GET', '/api/gat/config');
    assert.equal(gatCfg.status, 200);
    assert.equal(gatCfg.body.open, true);
    assert.equal(gatCfg.body.upsells, true);

    for (const step of [1, 2, 3]) {
      const d = await reqJson(server, 'POST', `/api/gat/order/${gatPaid.orderId}/offers`, {
        token: gatPaid.offerToken, step, action: 'decline', supportsGreens: true,
      });
      assert.equal(d.status, 200);
      if (step === 3) {
        assert.equal(d.body.step, 4);
        assert.equal(d.body.offer.productId, 'abs-by-ai-lifetime', 'GAT step 4 must fall back to Abs By AI when Greens paused');
      }
    }
    const gatStep4Decline = await reqJson(server, 'POST', `/api/gat/order/${gatPaid.orderId}/offers`, {
      token: gatPaid.offerToken, step: 4, action: 'decline', supportsGreens: true, productId: 'abs-by-ai-lifetime', amount: 6700,
    });
    assert.equal(gatStep4Decline.status, 200);
    assert.equal(gatStep4Decline.body.step, 5);

    const gatToAagReceiptStatus = await reqJson(server, 'POST', `/api/gat/order/${gatPaid.orderId}/offers`, {
      token: gatPaid.offerToken, step: 'receipt-unit', action: 'status', target: 'aag', amount: 4700,
    });
    assert.equal(gatToAagReceiptStatus.status, 200);
    assert.equal(gatToAagReceiptStatus.body.status, 'unavailable', 'GAT->AAG receipt add-on must be unavailable');

    const gatToAagReceiptAccept = await reqJson(server, 'POST', `/api/gat/order/${gatPaid.orderId}/offers`, {
      token: gatPaid.offerToken, step: 'receipt-unit', action: 'accept', target: 'aag', amount: 4700,
    });
    assert.equal(gatToAagReceiptAccept.status, 200);
    assert.equal(gatToAagReceiptAccept.body.status, 'unavailable', 'GAT->AAG receipt accept must be unavailable');

    // 8. Funnel email checkout-lead capture and cart recovery gated for AAG while GAT stays active
    const aagLead = await reqJson(server, 'POST', '/api/aag/checkout-lead', { email: 'lead@testdomain.org', firstName: 'Lead', option: 'trial' });
    assert.equal(aagLead.status, 200);
    assert.equal(aagLead.body.gated, true);

    const feStatus = await reqJson(server, 'GET', '/api/funnel-emails/status');
    assert.equal(feStatus.status, 200);
    assert.equal(feStatus.body.aag.cart, false);
    assert.equal(feStatus.body.aag.paused, true);
    assert.equal(feStatus.body.aag.backorderDelay, null);
    assert.equal(feStatus.body.aag.retention, true);
    assert.equal(feStatus.body.gat.cart, true);
    assert.equal(feStatus.body.gat.retention, true);

    // 9. Even WITHOUT AAG_SALES_PAUSED, clearing BACKORDER_MODE with Shopify DENY+0 blocks new AAG orders
    const denyEnv = { ...baseEnv, AAG_BACKORDER_MODE: '', AAG_BACKORDER_DELAY: '' };
    const fetchDeny = makeFakeFetch({ greensQty: 0, greensPolicy: 'DENY', greensAvailable: false });
    const aagDeny = createAagCheckout({ db: pool, dbReady: Promise.resolve(), express, rateLimit, env: denyEnv, fetchImpl: fetchDeny, stripeFactory: () => st, grantLifetime: async () => {}, eligibleLifetime: async () => true, log: { log(){}, warn(){}, error(){} } });
    await assert.rejects(
      () => aagDeny.internals.createOrder({ ...VALID_BUYER, option: 'single', checkoutAttempt: crypto.randomBytes(32).toString('hex') }, { ip: '127.0.0.1', ua: 'test' }),
      err => err.status === 409
    );

    console.log('PASS all Unified #212 pause tests (front-end trial/single, stale session, paid resume, U1 3/6/9, extra-unit, continue without Greens, GAT step-4 & receipt, checkout-lead/cart-recovery, Shopify DENY fallback)');
  } finally {
    server.close();
  }
})().catch(e => { console.error(e); process.exit(1); });

// All American Greens: API-level proof in Stripe TEST mode against the real module (no browser).
// Flow A: free month -> decline then good card -> Upsell 1 (6 tubs, box unticked: plan cancelled) -> Upsell 2 (6+6)
//         -> Upsell 3 (6 bottles) -> Upsell 4 (lifetime) -> receipt.
// Flow B: one tub $97 -> Upsell 1 has no monthly box -> skip all four -> receipt.
// Real Stripe test API, real Shopify Admin API (test orders, "do not ship"), real database (aag_* tables, mode=test),
// emails to Resend's delivered@resend.dev sink. Never prints a secret.
//   node scripts/greens-funnel/proof-stripe-test.js
'use strict';
const fs = require('fs');
const path = require('path');
const assert = require('node:assert/strict');
const ROOT = path.resolve(__dirname, '../..');
const raw = Object.fromEntries(fs.readFileSync(process.env.HOME + '/.absbyai-secrets.env', 'utf8').split('\n').filter(l => /^[A-Z0-9_]+=/.test(l))
  .map(l => { const i = l.indexOf('='); return [l.slice(0, i), l.slice(i + 1).replace(/^"|"$/g, '')]; }));
const env = {
  AAG_STRIPE_SECRET_KEY: raw.STRIPE_TEST_SECRET_KEY, AAG_STRIPE_PUBLISHABLE_KEY: raw.STRIPE_TEST_PUBLISHABLE_KEY, AAG_STRIPE_WEBHOOK_SECRET: 'whsec_local_proof',
  GAT_SHOPIFY_SHOP: raw.GAT_SHOPIFY_SHOP, GAT_SHOPIFY_CLIENT_ID: raw.GAT_SHOPIFY_CLIENT_ID, GAT_SHOPIFY_CLIENT_SECRET: raw.GAT_SHOPIFY_CLIENT_SECRET,
  RESEND_API_KEY: raw.RESEND_API_KEY, GAT_RESEND_API_KEY: raw.GAT_RESEND_API_KEY || '', AAG_FROM: process.env.AAG_FROM || raw.GAT_FROM || '',
  AAG_LINK_SECRET: raw.AAG_LINK_SECRET || raw.GAT_LINK_SECRET,
};
for (const k of Object.keys(env)) if (!env[k]) delete env[k];
assert.ok(String(env.AAG_STRIPE_SECRET_KEY).startsWith('sk_test_'), 'test key required');
process.env.DATABASE_URL = raw.DATABASE_PUBLIC_URL || raw.DATABASE_URL;
const { pool: db } = require(ROOT + '/db.js');
const express = require(ROOT + '/node_modules/express'), rateLimit = require(ROOT + '/node_modules/express-rate-limit');
const stripe = require(ROOT + '/node_modules/stripe')(env.AAG_STRIPE_SECRET_KEY);
const { createAagCheckout } = require(ROOT + '/aag-checkout.js');
const granted = [];
const aag = createAagCheckout({ db, dbReady: Promise.resolve(), express, rateLimit, env,
  grantLifetime: async e => granted.push(e), eligibleLifetime: async () => true });
const I = aag.internals;
const buyer = (option, extra) => Object.assign({ option, firstName: 'Testy', lastName: 'McTest', email: process.env.TEST_TO || 'delivered@resend.dev', phone: '512-555-0100',
  shipping: { address1: '100 Test Lane', address2: 'Apt 2', city: 'Austin', state: 'TX', zip: '78701' }, agree: option === 'trial', sms: false,
  attribution: { gclid: 'test123', utm_source: 'proof' } }, extra || {});
const statement = async piId => { const pi = await stripe.paymentIntents.retrieve(piId); const ch = await stripe.charges.retrieve(pi.latest_charge); return ch.calculated_statement_descriptor; };

async function flow(option, picks) {
  const o = await I.createOrder(buyer(option), { ip: '127.0.0.1', ua: 'aag-proof' });
  const piId = o.clientSecret.split('_secret_')[0];
  console.log(`\n== ${option} order ${o.orderId} amount ${o.amount} token ${o.offerToken ? 'yes' : 'NO'}`);
  const bad = await stripe.paymentIntents.confirm(piId, { payment_method: 'pm_card_chargeDeclined' }).catch(e => ({ declined: e.code }));
  console.log('  declined card ->', bad.declined || bad.status);
  const again = await I.createOrder(buyer(option, { orderId: o.orderId }), { ip: '127.0.0.1', ua: 'aag-proof' });
  assert.equal(again.clientSecret, o.clientSecret);
  const ok = await stripe.paymentIntents.confirm(piId, { payment_method: 'pm_card_visa' });
  assert.equal(ok.status, 'succeeded');
  const desc = await statement(piId);
  console.log('  paid', ok.amount, 'statement:', desc);
  assert.equal(desc, 'SIXPACKABS.COM');
  const sum0 = await I.summary(o.orderId, true);
  console.log('  first Shopify order', sum0.orderName, 'status', sum0.status, 'first $67 charge', sum0.firstCharge);
  assert.equal(sum0.status, 'paid'); assert.ok(sum0.orderName);
  const act = (step, action, extra = {}) => I.upgrades.action(o.orderId, { token: o.offerToken, step, action, ...extra });
  const st = await act(1, 'status');
  assert.equal(st.monthly, option === 'trial');
  console.log('  Upsell 1 shows the monthly box:', st.monthly);
  for (let step = 1; step <= 4; step++) {
    if (!picks[step]) { assert.equal((await act(step, 'decline')).step, step + 1); console.log(`  Upsell ${step}: skipped`); continue; }
    const out = await act(step, 'accept', { quantity: picks[step], keepMonthly: false });
    const upi = out.clientSecret.split('_secret_')[0];
    const paid = await stripe.paymentIntents.confirm(upi, { payment_method: out.method });
    assert.equal(paid.status, 'succeeded');
    const after = await act(step, 'accept', { quantity: picks[step], keepMonthly: false });
    assert.equal(after.step, step + 1);
    const h = after.history.find(r => r.step === step);
    console.log(`  Upsell ${step}: x${picks[step]} charged ${paid.amount} statement ${await statement(upi)} Shopify ${h.shop_order}`);
  }
  const sum = await I.summary(o.orderId, true);
  console.log('  receipt', JSON.stringify({ option: sum.option, total: sum.total, monthly: sum.monthly, monthlyReplaced: sum.monthlyReplaced,
    offers: sum.offers.map(x => `${x.step}:${x.quantity}:${x.chargedCents}`), chargedTodayCents: sum.chargedTodayCents }));
  if (option === 'trial') {
    const ord = (await db.query('SELECT stripe_subscription_id FROM aag_orders WHERE id=$1', [o.orderId])).rows[0];
    const sub = await stripe.subscriptions.retrieve(ord.stripe_subscription_id);
    console.log('  monthly Stripe subscription after Upsell 1 (unticked):', sub.status);
    assert.equal(sub.status, 'canceled'); assert.equal(sum.monthlyReplaced, true);
  }
  return { o, sum };
}

(async () => {
  console.log('mode', aag.mode);
  const A = await flow('trial', { 1: 6, 2: 6, 3: 6, 4: 1 });
  assert.equal(A.sum.chargedTodayCents, 999 + 19900 + 24700 + 14900 + 6700);
  const B = await flow('single', {});
  assert.equal(B.sum.offers.length, 0); assert.equal(B.sum.total, 97); assert.equal(B.sum.monthly, null);
  const rows = await db.query(`SELECT c.kind, c.amount_cents, c.state, c.shopify_order_name, c.email_sent_at IS NOT NULL AS emailed, c.last_error
    FROM aag_charges c WHERE c.order_id = ANY($1) ORDER BY c.created_at`, [[A.o.orderId, B.o.orderId]]);
  console.table(rows.rows);
  const offers = await db.query(`SELECT order_id, step, quantity, keep_monthly, state, shop_order, charged_cents FROM aag_offer_choices WHERE order_id = ANY($1) ORDER BY order_id, step`, [[A.o.orderId, B.o.orderId]]);
  console.table(offers.rows);
  console.log('lifetime grants called in test mode (expected none):', granted.length);
  console.log('\nPROOF PASSED');
  await db.end();
})().catch(async e => { console.error('FAILED', e); await db.end().catch(() => {}); process.exit(1); });

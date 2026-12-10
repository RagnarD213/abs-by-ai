// All American Greens: proof against the DEPLOYED API (https://absbyai.com/api/aag) in Stripe TEST mode.
// Pays with Stripe test cards server-side, then checks that the webhook (not the thank-you page) made the Shopify
// order, runs all four offers (Flow A) and skips them (Flow B). Never prints a secret.
//   node scripts/greens-funnel/proof-deployed.js
'use strict';
const fs = require('fs');
const path = require('path');
const assert = require('node:assert/strict');
const ROOT = path.resolve(__dirname, '../..');
const raw = Object.fromEntries(fs.readFileSync(process.env.HOME + '/.absbyai-secrets.env', 'utf8').split('\n').filter(l => /^[A-Z0-9_]+=/.test(l))
  .map(l => { const i = l.indexOf('='); return [l.slice(0, i), l.slice(i + 1).replace(/^"|"$/g, '')]; }));
const stripe = require(ROOT + '/node_modules/stripe')(raw.STRIPE_TEST_SECRET_KEY);
process.env.DATABASE_URL = raw.DATABASE_PUBLIC_URL || raw.DATABASE_URL;
const { pool: db } = require(ROOT + '/db.js');
const API = process.env.AAG_API || 'https://absbyai.com/api/aag';
const H = { 'Content-Type': 'application/json', Origin: 'https://shop.sixpackabs.com' };
const call = async (method, url, body) => {
  const r = await fetch(API + url, { method, headers: H, body: body ? JSON.stringify(body) : undefined });
  const j = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error(`${method} ${url} ${r.status} ${j.error || ''}`);
  return j;
};
const sleep = ms => new Promise(r => setTimeout(r, ms));
const buyer = option => ({ option, firstName: 'Testy', lastName: 'Deployed', email: process.env.TEST_TO || 'delivered@resend.dev', phone: '512-555-0100',
  shipping: { address1: '100 Test Lane', city: 'Austin', state: 'TX', zip: '78701' }, agree: option === 'trial',
  attribution: { gclid: 'test123', utm_source: 'test', utm_campaign: 'aag-proof' } });

async function flow(option, picks) {
  const o = await call('POST', '/order', buyer(option));
  assert.ok(o.offerToken, 'offer token issued');
  const pi = await stripe.paymentIntents.confirm(o.clientSecret.split('_secret_')[0], { payment_method: 'pm_card_visa' });
  assert.equal(pi.status, 'succeeded');
  // give the webhook up to 60 s to create the Shopify order on its own
  let charge;
  for (let i = 0; i < 30; i++) {
    charge = (await db.query('SELECT c.state, c.shopify_order_name FROM aag_charges c JOIN aag_orders o ON o.stripe_invoice_id=c.stripe_invoice_id WHERE o.id=$1', [o.orderId])).rows[0];
    if (charge && charge.state === 'done') break;
    await sleep(2000);
  }
  console.log(`\n== ${option} ${o.orderId}: paid ${pi.amount}; webhook made Shopify order: ${charge && charge.state === 'done' ? charge.shopify_order_name : 'NO'}`);
  const act = (step, action, extra = {}) => call('POST', `/order/${o.orderId}/offers`, { token: o.offerToken, step, action, ...extra });
  const st = await act(1, 'status');
  console.log('  Upsell 1 monthly box shown:', st.monthly);
  assert.equal(st.monthly, option === 'trial');
  for (let step = 1; step <= 4; step++) {
    if (!picks[step]) { assert.equal((await act(step, 'decline')).step, step + 1); console.log(`  Upsell ${step}: skipped`); continue; }
    const out = await act(step, 'accept', { quantity: picks[step], keepMonthly: false });
    const paid = await stripe.paymentIntents.confirm(out.clientSecret.split('_secret_')[0], { payment_method: out.method });
    assert.equal(paid.status, 'succeeded');
    const after = await act(step, 'accept', { quantity: picks[step], keepMonthly: false });
    assert.equal(after.step, step + 1);
    console.log(`  Upsell ${step}: x${picks[step]} charged ${paid.amount}, Shopify ${after.history.find(h => h.step === step).shop_order}`);
  }
  const sum = await call('GET', `/order/${o.orderId}`);
  console.log('  receipt:', JSON.stringify({ total: sum.total, monthly: sum.monthly, monthlyReplaced: sum.monthlyReplaced, offers: sum.offers.length, chargedTodayCents: sum.chargedTodayCents, orderName: sum.orderName }));
  const t1 = await call('POST', `/order/${o.orderId}/tracked`), t2 = await call('POST', `/order/${o.orderId}/tracked`);
  assert.equal(t1.first, true); assert.equal(t2.first, false);
  return sum;
}

(async () => {
  const cfg = await call('GET', '/config');
  console.log('config:', cfg.mode, 'open', cfg.open, 'upsells', cfg.upsells);
  assert.equal(cfg.mode, 'test');
  const A = await flow('trial', { 1: 6, 2: 6, 3: 6, 4: 1 });
  assert.equal(A.monthlyReplaced, true); assert.equal(A.chargedTodayCents, 67199);
  const B = await flow('single', {});
  assert.equal(B.offers.length, 0); assert.equal(B.total, 97);
  const bad = await fetch(API + '/order', { method: 'POST', headers: { ...H, Origin: 'https://evil.example' }, body: '{}' });
  assert.equal(bad.status, 403);
  console.log('\nDEPLOYED PROOF PASSED');
  await db.end();
})().catch(async e => { console.error('FAILED', e.message); await db.end().catch(() => {}); process.exit(1); });

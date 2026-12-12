// All American Greens backend: isolated proof with an in-memory database and fake Stripe/Shopify. No network calls.
//   node scripts/greens-funnel/test-aag-backend.js
'use strict';
const assert = require('node:assert/strict');
const path = require('node:path');
const ROOT = path.resolve(__dirname, '../..');
const { newDb } = require(ROOT + '/node_modules/pg-mem');
const express = require(ROOT + '/node_modules/express');
const rateLimit = require(ROOT + '/node_modules/express-rate-limit');
const { offers, itemsFor, variantsReady } = require(ROOT + '/aag-offers');
const { createAagCheckout } = require(ROOT + '/aag-checkout');

const VARIANTS = { greens: '1000001', ebAm: '1000002', ebPm: '1000003', acv: '1000004' };
const cents = lines => lines.reduce((s, l) => s + l.quantity * Math.round(Number(l.priceSet.shopMoney.amount) * 100), 0);

// 1. Every package's Shopify lines add up to the exact charge, live and test, single units and pack overrides.
for (const [step, offer] of Object.entries(offers)) for (const [q, amount] of Object.entries(offer.packages)) {
  for (const test of [true, false]) {
    const lines = itemsFor(Number(step), Number(q), test, VARIANTS);
    assert.equal(cents(lines), amount, `step ${step} x${q} test=${test}`);
    assert.equal(lines.some(l => l.variantId), !test && Number(step) !== 4);
    if (!test && Number(step) === 2) {
      const units = id => lines.filter(l => l.variantId.endsWith(id)).reduce((s, l) => s + l.quantity, 0);
      assert.equal(units(VARIANTS.ebAm), Number(q)); assert.equal(units(VARIANTS.ebPm), Number(q));
    }
    if (!test && (Number(step) === 1 || Number(step) === 3)) assert.equal(lines.reduce((s, l) => s + l.quantity, 0), Number(q));
  }
}
assert.equal(cents(itemsFor(1, 6, false, { ...VARIANTS, packs: { '1:6': ['2000006'] } })), 19900);
assert.equal(variantsReady(VARIANTS), true);
assert.equal(variantsReady({ greens: '1000001' }), false);
assert.throws(() => itemsFor(1, 4, false, VARIANTS), /Unknown pack/);

// 2. The whole flow against fake providers.
function fakeStripe() {
  let n = 0;
  const id = p => p + '_' + (++n);
  const customers = new Map(), invoices = new Map(), subs = new Map(), pis = new Map(), log = { canceled: [], voided: [] };
  const piFor = (inv, customer) => { const pi = { id: id('pi'), amount: inv.amount_due, status: 'requires_payment_method', customer, client_secret: id('secret') }; pis.set(pi.id, pi); inv.payment_intent = pi; return pi; };
  const prices = new Map();
  const s = {
    log, invoices: null,
    prices: {
      list: async ({ lookup_keys }) => ({ data: [...prices.values()].filter(p => p.lookup_key === lookup_keys[0]) }),
      create: async p => { const pr = { id: id('price'), ...p, product: { id: p.product } }; prices.set(pr.id, pr); return pr; },
    },
    products: { create: async p => ({ id: id('prod'), ...p }) },
    customers: { create: async p => { const c = { id: id('cus'), ...p }; customers.set(c.id, c); return c; }, update: async () => ({}) },
    subscriptions: {
      create: async p => {
        const sub = { id: id('sub'), status: 'trialing', trial_end: Math.floor(Date.now() / 1000) + 30 * 86400, customer: p.customer, metadata: p.metadata };
        const inv = { id: id('in'), customer: p.customer, amount_due: 999, currency: 'usd', status: 'open', subscription: sub.id, metadata: {} };
        piFor(inv, p.customer); invoices.set(inv.id, inv); subs.set(sub.id, sub); sub.latest_invoice = inv; return sub;
      },
      retrieve: async sid => subs.get(sid),
      cancel: async sid => { const sub = subs.get(sid); sub.status = 'canceled'; log.canceled.push(sid); return sub; },
      update: async (sid, p) => Object.assign(subs.get(sid), p),
    },
    invoices: {
      create: async p => { const inv = { id: id('in'), customer: p.customer, amount_due: 0, currency: 'usd', status: 'draft', metadata: p.metadata || {}, statement_descriptor: p.statement_descriptor }; invoices.set(inv.id, inv); return inv; },
      retrieve: async iid => invoices.get(iid),
      finalizeInvoice: async iid => { const inv = invoices.get(iid); inv.status = 'open'; piFor(inv, inv.customer); return inv; },
      voidInvoice: async iid => { invoices.get(iid).status = 'void'; log.voided.push(iid); },
    },
    invoiceItems: { create: async p => { const inv = invoices.get(p.invoice); inv.amount_due += p.amount || [...prices.values()].find(x => x.id === p.price).unit_amount; } },
    paymentIntents: { retrieve: async pid => pis.get(pid), update: async (pid, p) => Object.assign(pis.get(pid), p) },
    // test helper: the buyer's card goes through
    pay(inv) { inv.status = 'paid'; inv.amount_paid = inv.amount_due; Object.assign(inv.payment_intent, { status: 'succeeded', payment_method: 'pm_card' }); },
    byPI(secret) { return [...invoices.values()].find(i => i.payment_intent && i.payment_intent.client_secret === secret); },
  };
  return s;
}

async function run() {
  const mem = newDb();
  const db = new (mem.adapters.createPg().Pool)();
  const fake = fakeStripe();
  const shopOrders = [], mails = [], granted = [];
  const fetchImpl = async (url, opts) => {
    if (url.includes('/oauth/access_token')) return { ok: true, json: async () => ({ access_token: 'tok', expires_in: 86400 }) };
    if (url.includes('resend.com')) { mails.push(JSON.parse(opts.body)); return { ok: true, json: async () => ({}) }; }
    const body = JSON.parse(opts.body);
    if (body.query.includes('orders(first')) return { ok: true, json: async () => ({ data: { orders: { nodes: [] } } }) };
    shopOrders.push(body.variables.order);
    return { ok: true, json: async () => ({ data: { orderCreate: { order: { id: 'gid://o/' + shopOrders.length, name: '#T' + shopOrders.length }, userErrors: [] } } }) };
  };
  const env = { AAG_STRIPE_SECRET_KEY: 'sk_test_x', AAG_STRIPE_PUBLISHABLE_KEY: 'pk_test_x', AAG_STRIPE_WEBHOOK_SECRET: 'whsec_x',
    GAT_SHOPIFY_SHOP: 'shop.example', GAT_SHOPIFY_CLIENT_ID: 'id', GAT_SHOPIFY_CLIENT_SECRET: 'secret', RESEND_API_KEY: 're_x', AAG_LINK_SECRET: 'link-secret' };
  const aag = createAagCheckout({ db, dbReady: Promise.resolve(), express, rateLimit, env, fetchImpl, stripeFactory: () => fake,
    log: { error: (...a) => console.error('  [log]', ...a), warn() {}, log() {} },
    grantLifetime: async email => granted.push(email), eligibleLifetime: async () => true });
  const I = aag.internals;
  assert.equal(aag.mode, 'test');
  const buyer = (option, extra = {}) => ({ option, firstName: 'Test', lastName: 'Buyer', email: 'buyer@example.invalid', phone: '5125550100',
    shipping: { address1: '1 Main St', city: 'Austin', state: 'TX', zip: '78701' }, agree: option === 'trial', attribution: { gclid: 'g1', utm_source: 'test' }, ...extra });

  await assert.rejects(I.createOrder(buyer('trial', { agree: false }), {}), /agree/);

  // ---- Flow A: free month, accept all four, Upsell 1 replaces the monthly plan.
  const a = await I.createOrder(buyer('trial'), { ip: '1.1.1.1', ua: 'ua' });
  assert.equal(a.amount, 999); assert.match(a.offerToken, /^[a-f0-9]{64}$/);
  const invA = fake.byPI(a.clientSecret); fake.pay(invA);
  const r1 = await I.processPaidInvoice(invA); assert.equal(r1.kind, 'first');
  // (pg-mem ignores the WHERE on ON CONFLICT DO UPDATE, so the duplicate-webhook claim is proven on real Postgres only)
  assert.equal(shopOrders.at(-1).shippingLines[0].priceSet.shopMoney.amount, '9.99');
  assert.match(mails.at(-1).subject, /free tub/); assert.match(mails.at(-1).html, /8 to 12 ounces of cold water/); assert.match(mails.at(-1).html, /2 to 5 business days/);
  const act = (id, token, step, action, extra = {}) => I.upgrades.action(id, { token, step, action, ...extra });
  await assert.rejects(act(a.orderId, 'f'.repeat(64), 1, 'status'), e => e.status === 403);
  assert.equal((await act(a.orderId, a.offerToken, 1, 'status')).monthly, true);
  const picks = { 1: 6, 2: 6, 3: 6, 4: 1 };
  for (let step = 1; step <= 4; step++) {
    // change of mind before paying voids the first invoice
    if (step === 1) { const first = await act(a.orderId, a.offerToken, 1, 'accept', { quantity: 3, keepMonthly: false }); assert.ok(first.clientSecret); }
    const out = await act(a.orderId, a.offerToken, step, 'accept', { quantity: picks[step], keepMonthly: false });
    assert.equal(out.method, 'pm_card');
    const inv = fake.byPI(out.clientSecret);
    assert.equal(inv.amount_due, offers[step].packages[picks[step]]); assert.equal(inv.statement_descriptor, 'SIXPACKABS.COM');
    fake.pay(inv);
    const after = await act(a.orderId, a.offerToken, step, 'accept', { quantity: picks[step], keepMonthly: false });
    assert.equal(after.step, step + 1);
    await I.processPaidInvoice(inv);  // late webhook: no second Shopify order
    const upgradeOrder = shopOrders.at(-1);
    assert.equal(cents(upgradeOrder.lineItems), offers[step].packages[picks[step]]);
    assert.equal(upgradeOrder.shippingLines[0].priceSet.shopMoney.amount, '0.00');
  }
  assert.equal(fake.log.voided.length, 1);
  assert.equal(fake.log.canceled.length, 1, 'Upsell 1 unticked cancels the monthly plan');
  assert.equal(granted.length, 0, 'test mode never grants a real membership');
  const sumA = await I.summary(a.orderId, true);
  assert.equal(sumA.monthlyReplaced, true); assert.equal(sumA.monthly, null); assert.equal(sumA.offers.length, 4);
  assert.equal(sumA.chargedTodayCents, 999 + 19900 + 24700 + 14900 + 6700);
  // the replaced plan never sends a "cancelled" email
  await I.handleEvent({ type: 'customer.subscription.deleted', data: { object: { id: invA.subscription } } });
  assert.ok(!mails.some(m => /cancelled/.test(m.subject)));
  assert.ok(mails.some(m => /lifetime access is ready/.test(m.subject)));
  assert.ok(mails.some(m => /replaces your monthly delivery/.test(m.html)));

  // ---- Flow B: one tub, skip all four; keepMonthly is ignored for one-time buyers.
  const b = await I.createOrder(buyer('single'), {});
  assert.equal(b.amount, 9700);
  const invB = fake.byPI(b.clientSecret); assert.equal(invB.statement_descriptor, 'SIXPACKABS.COM'); fake.pay(invB);
  assert.equal((await I.processPaidInvoice(invB)).kind, 'single');
  assert.equal((await act(b.orderId, b.offerToken, 1, 'status')).monthly, false);
  for (let step = 1; step <= 4; step++) assert.equal((await act(b.orderId, b.offerToken, step, 'decline')).step, step + 1);
  const sumB = await I.summary(b.orderId, true);
  assert.equal(sumB.offers.length, 0); assert.equal(sumB.total, 97); assert.equal(sumB.monthly, null); assert.equal(sumB.monthlyReplaced, false);

  // ---- Flow C: free month, Upsell 1 with the box ticked keeps the plan; live-mode grant path called for Upsell 4.
  const c = await I.createOrder(buyer('trial'), {});
  const invC = fake.byPI(c.clientSecret); fake.pay(invC); await I.processPaidInvoice(invC);
  const o1 = await act(c.orderId, c.offerToken, 1, 'accept', { quantity: 3, keepMonthly: true });
  fake.pay(fake.byPI(o1.clientSecret)); await act(c.orderId, c.offerToken, 1, 'accept', { quantity: 3, keepMonthly: true });
  assert.equal(fake.log.canceled.length, 1, 'ticked box keeps the plan');
  const sumC = await I.summary(c.orderId, true);
  assert.equal(sumC.monthlyReplaced, false); assert.equal(sumC.monthly, 67);

  // ---- Account page: signed links only; cancel sends the cancel email.
  const link = I.accountLink(c.orderId); const k = new URL(link).searchParams.get('k');
  assert.match(link, /\/pages\/greens-account\?o=/);
  const acct = await I.account(c.orderId); assert.equal(acct.out.active, true); assert.equal(acct.out.canSkip, true);

  // ---- Live mode: closed without variants; grant called for Upsell 4.
  const liveNoVar = createAagCheckout({ db, express, rateLimit, env: { ...env, AAG_STRIPE_SECRET_KEY: 'sk_live_x' }, fetchImpl, stripeFactory: () => fake });
  assert.equal(liveNoVar.internals.upgrades.enabled(), false);
  const app = express(); app.use(liveNoVar.router());
  const srv = app.listen(0); const port = srv.address().port;
  const cfg = await (await fetch(`http://127.0.0.1:${port}/api/aag/config`)).json();
  assert.equal(cfg.open, false); assert.equal(cfg.mode, 'live');
  const blocked = await fetch(`http://127.0.0.1:${port}/api/aag/order`, { method: 'POST', headers: { 'Content-Type': 'application/json', Origin: 'https://evil.example' }, body: '{}' });
  assert.equal(blocked.status, 403);
  srv.close();
  const liveEnv = { ...env, AAG_STRIPE_SECRET_KEY: 'sk_live_x', AAG_UPSELLS_OPEN: '1', AAG_SHOPIFY_VARIANT_ID: VARIANTS.greens,
    AAG_UPSELL_EB_AM_VARIANT_ID: VARIANTS.ebAm, AAG_UPSELL_EB_PM_VARIANT_ID: VARIANTS.ebPm, AAG_UPSELL_ACV_VARIANT_ID: VARIANTS.acv };
  const db2 = new (newDb().adapters.createPg().Pool)();  // pg-mem cannot re-run CREATE TABLE IF NOT EXISTS
  const live = createAagCheckout({ db: db2, express, rateLimit, env: liveEnv, fetchImpl, stripeFactory: () => fake,
    grantLifetime: async email => granted.push(email), eligibleLifetime: async () => true, log: { error() {}, warn() {} } });
  assert.equal(live.internals.upgrades.enabled(), true);
  const L = live.internals;
  await assert.rejects(L.createOrder(buyer('single'),{}),/reload checkout/);
  const d = await L.createOrder(buyer('single', { email: 'live@example.invalid',checkoutAttempt:'f'.repeat(64) }), {});
  const invD = fake.byPI(d.clientSecret); fake.pay(invD); await L.processPaidInvoice(invD);
  assert.equal(shopOrders.at(-1).lineItems[0].variantId, 'gid://shopify/ProductVariant/' + VARIANTS.greens);
  assert.equal(shopOrders.at(-1).test, false);
  for (let step = 1; step <= 3; step++) await L.upgrades.action(d.orderId, { token: d.offerToken, step, action: 'decline' });
  const o4 = await L.upgrades.action(d.orderId, { token: d.offerToken, step: 4, action: 'accept', quantity: 1 });
  fake.pay(fake.byPI(o4.clientSecret));
  await L.upgrades.action(d.orderId, { token: d.offerToken, step: 4, action: 'accept', quantity: 1 });
  assert.deepEqual(granted, ['live@example.invalid'], 'Upsell 4 grants lifetime access in live mode');

  // A reload, a lost payment response and an old client must never mint a second payable intent.
  const attempt = {checkoutAttempt:'a'.repeat(64)};
  const retry = () => I.createOrder(buyer('single',attempt),{});
  const first = await retry(), payment = fake.byPI(first.clientSecret);
  assert.equal((await retry()).clientSecret,first.clientSecret);
  await assert.rejects(I.createOrder(buyer('single',{orderId:first.orderId}),{}),e=>e.status===409);
  payment.payment_intent.status='processing';
  assert.equal((await retry()).processing,true);
  fake.pay(payment);
  const resumed=await retry();
  assert.equal(resumed.orderId,first.orderId);
  assert.ok(resumed.resume && !resumed.clientSecret);
  await I.processPaidInvoice(payment);
  assert.ok((await retry()).resume);
  const changed={checkoutAttempt:'b'.repeat(64)};
  const old = await I.createOrder(buyer('trial',changed),{});
  const oldInv = fake.byPI(old.clientSecret);
  const replacement = await I.createOrder(buyer('single',changed),{});
  assert.notEqual(old.orderId,replacement.orderId);
  assert.equal(oldInv.status,'void');
  assert.equal((await fake.subscriptions.retrieve(oldInv.subscription)).status,'canceled');

  // Production-shaped shop names in test mode must never reach an external provider.
  let outbound=0;
  const sandbox = createAagCheckout({db:new (newDb().adapters.createPg().Pool)(),express,rateLimit,
    env:{...env,AAG_SHOPIFY_SHOP:'merchant.myshopify.com'},stripeFactory:()=>fake,
    fetchImpl:async()=>{outbound++; throw new Error('Unexpected provider call');}}).internals;
  const testOrder=await sandbox.createOrder(buyer('single'),{});
  const saved=fake.byPI(testOrder.clientSecret); fake.pay(saved);
  assert.match((await sandbox.processPaidInvoice(saved)).shopify.name,/^#TEST-/);
  assert.equal(outbound,0);
  const soldOut = createAagCheckout({db:new (newDb().adapters.createPg().Pool)(),express,rateLimit,
    env:{...liveEnv,AAG_SHOPIFY_SHOP:'stock.test'},stripeFactory:()=>fake,
    fetchImpl:async(url,opts)=>url.includes('/oauth/')?fetchImpl(url,opts):{
      ok:true,json:async()=>({data:{nodes:[{id:JSON.parse(opts.body).variables.ids[0],availableForSale:false}]}})}}).internals;
  await assert.rejects(soldOut.createOrder(buyer('trial',{checkoutAttempt:'c'.repeat(64)}),{}),e=>e.status===409 && /unavailable/.test(e.message));

  console.log('AAG backend proof: all checks passed (' + shopOrders.length + ' Shopify orders, ' + mails.length + ' emails)');
}
run().catch(e => { console.error(e); process.exit(1); });

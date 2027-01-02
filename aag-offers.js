// All American Greens post-purchase offers (shop.sixpackabs.com/pages/greens-offer-1 .. 4).
//
// One click: each accepted offer is its own Stripe invoice charged to the card saved on the first order, with the
// SIXPACKABS.COM statement descriptor and zero added shipping. A paid offer becomes its own paid Shopify order.
// Self-contained on purpose: nothing here is shared with the live Great Again T funnel (gat-*.js).
'use strict';
const crypto = require('crypto');
const extra = require('./single-addon');
const linked = require('./receipt-addon');

// Fixed totals in cents, from the locked upsell pages.
const offers = {
  1: { title: 'All American Greens prepaid pack', unit: 'tub', packages: { 3: 17700, 6: 19900, 9: 29900 } },
  2: { title: 'Eternal Burn AM + PM', unit: 'set', packages: { 1: 9700, 3: 14700, 6: 24700 } },
  3: { title: 'ACV Detox Gummies', unit: 'bottle', packages: { 1: 3900, 3: 8900, 6: 14900 } },
  4: { title: 'Abs By AI lifetime access', unit: 'lifetime', packages: { 1: 6700 } },
};

const schema = linked.schema('aag') + ';' + extra.schema('aag') + ';' + `CREATE TABLE IF NOT EXISTS aag_offer_choices (
  order_id TEXT NOT NULL REFERENCES aag_orders(id), step INTEGER NOT NULL, quantity INTEGER NOT NULL,
  keep_monthly BOOLEAN NOT NULL, state TEXT NOT NULL, invoice_id TEXT UNIQUE, shop_order TEXT, charged_cents INTEGER,
  granted BOOLEAN NOT NULL DEFAULT false, created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  PRIMARY KEY(order_id, step));
  ALTER TABLE aag_offer_choices ADD COLUMN IF NOT EXISTS receipt_sent BOOLEAN`;

// Split `amount` cents over `units` units as at most two Shopify lines whose unit prices differ by one cent.
function spread(variantId, units, amount) {
  const base = Math.floor(amount / units), extra = amount - base * units;
  const line = (quantity, cents) => ({ variantId: 'gid://shopify/ProductVariant/' + variantId, quantity,
    priceSet: { shopMoney: { amount: (cents / 100).toFixed(2), currencyCode: 'USD' } } });
  return [line(units - extra, base), ...(extra ? [line(extra, base + 1)] : [])].filter(l => l.quantity > 0);
}

// variants: { greens, ebAm, ebPm, acv } single-unit Shopify variant ids, and optional `packs`:
// { "1:6": ["<variant>"], "2:3": ["<am 3-pack>", "<pm 3-pack>"] } for pack variants the warehouse ships as one item.
function itemsFor(step, quantity, test, variants = {}) {
  const offer = offers[step], amount = offer && offer.packages[quantity];
  if (!amount) throw new Error('Unknown pack');
  if (test || step === 4) {
    return [{ title: offer.title + ' x ' + quantity + (test ? ' (TEST, do not ship)' : ''), quantity: 1,
      requiresShipping: false,
      priceSet: { shopMoney: { amount: (amount / 100).toFixed(2), currencyCode: 'USD' } } }];
  }
  const pack = variants.packs && variants.packs[step + ':' + quantity];
  if (Array.isArray(pack) && pack.length) {
    const each = pack.map((_, i) => Math.floor(amount / pack.length) + (i < amount % pack.length ? 1 : 0));
    return pack.map((id, i) => spread(id, 1, each[i])[0]);
  }
  if (step === 1) return spread(need(variants.greens, 'greens'), quantity, amount);
  if (step === 3) return spread(need(variants.acv, 'acv'), quantity, amount);
  const am = Math.ceil(amount / 2);
  return [...spread(need(variants.ebAm, 'ebAm'), quantity, am), ...spread(need(variants.ebPm, 'ebPm'), quantity, amount - am)];
}
function need(id, name) {
  if (!/^\d{6,}$/.test(String(id || ''))) throw new Error('Missing Shopify variant for ' + name);
  return String(id);
}
function variantsReady(variants = {}) {
  try { for (const [step, offer] of Object.entries(offers)) for (const q of Object.keys(offer.packages)) itemsFor(Number(step), Number(q), false, variants); return true; }
  catch { return false; }
}

function createOffers({ db, stripe, shopify, env, mode, key, ready, available, greensPaused = false, makeOrder, grant, eligible, onPaid, variants, AagError, log = console }) {
  // Only the token issued with the first order authorizes a one-click charge. No order id, emailed link or
  // publishable key does.
  const token = id => crypto.createHmac('sha256', key).update('aag-checkout-offers:' + id).digest('hex');
  const enabled = () => Boolean(key && (mode === 'test' || (mode === 'live' && env.AAG_UPSELLS_OPEN === '1' && variantsReady(variants))));
  const session = id => enabled() ? { offerToken: token(id) } : {};
  const receiptUnit = linked.createReceiptUnit({f:'aag',db,mode,env,stripe,shopify,makeOrder,onPaid,OrderError:AagError});
  const addon = extra.createAddon({f:'aag',db,mode,env,stripe,makeOrder,onPaid,OrderError:AagError,paused:greensPaused,available});
  const progress = async (c, order) => {
    const { rows } = await c.query('SELECT step,state,quantity,keep_monthly,charged_cents,shop_order FROM aag_offer_choices WHERE order_id=$1 ORDER BY step', [order.id]);
    const steps = greensPaused ? [2, 3, 4] : [1, 2, 3, 4];
    const step = steps.find(n => !rows.some(r => r.step === n && ['done', 'declined'].includes(r.state))) || 5;
    return addon.describe(c,order,{ mode, step, monthly: order.option === 'trial', history: rows.filter(r => r.state === 'done') });
  };
  async function locked(id, fn) {
    await ready();
    const c = await db.connect();
    try {
      await c.query('BEGIN');
      const { rows } = await c.query('SELECT * FROM aag_orders WHERE id=$1 AND mode=$2 FOR UPDATE', [id, mode]);
      if (!rows[0]) throw new AagError(404, 'Order unavailable.');
      const result = await fn(c, rows[0]);
      await c.query('COMMIT');
      return result;
    } catch (e) { await c.query('ROLLBACK').catch(() => {}); throw e; } finally { c.release(); }
  }
  async function notify(c, order, row, invoice, shop) {
    if (!onPaid || row.receipt_sent) return;
    let sent = false;
    try { sent = !!(await onPaid(order,row,invoice,shop)); }
    catch(e) { log.error('AAG upgrade email failed:',e.message); }
    await c.query('UPDATE aag_offer_choices SET receipt_sent=$2 WHERE invoice_id=$1',[invoice.id,sent]);
  }
  async function settle(c, order, row, invoice) {
    const offer = offers[row.step], amount = offer.packages[row.quantity];
    if (invoice.status !== 'paid' || invoice.amount_paid !== amount || invoice.currency !== 'usd' ||
        invoice.customer !== order.stripe_customer_id || invoice.id !== row.invoice_id) throw new Error('Paid upgrade does not match order');
    if (invoice.livemode != null && invoice.livemode !== (mode === 'live')) throw new Error('Upgrade mode mismatch');
    const s = stripe();
    // Upsell 1 on a free-month order: an unticked "keep my monthly shipments" box replaces the monthly plan.
    if (row.step === 1 && order.stripe_subscription_id && !row.keep_monthly) {
      await c.query(`UPDATE aag_subscriptions SET replaced_at=COALESCE(replaced_at, now()), cancel_email_sent_at=COALESCE(cancel_email_sent_at, now())
        WHERE stripe_subscription_id=$1`, [order.stripe_subscription_id]);
      const sub = await s.subscriptions.retrieve(order.stripe_subscription_id);
      if (sub.status !== 'canceled') await s.subscriptions.cancel(sub.id, { invoice_now: false, prorate: false });
      await c.query(`UPDATE aag_subscriptions SET status='canceled', next_charge_at=NULL, canceled_at=COALESCE(canceled_at, now())
        WHERE stripe_subscription_id=$1`, [order.stripe_subscription_id]);
    }
    let granted = false;
    if (row.step === 4 && mode === 'live') { await grant(order.email); granted = true; }
    const shop = await makeOrder(order, 'upgrade', invoice, { title: offer.title + ' x ' + row.quantity, lines: itemsFor(row.step, row.quantity, mode !== 'live', variants) });
    await c.query("UPDATE aag_offer_choices SET state='done', shop_order=$3, charged_cents=$4, granted=$5 WHERE order_id=$1 AND step=$2",
      [order.id, row.step, shop.name, invoice.amount_paid, granted]);
    await notify(c,order,row,invoice,shop);
    return shop.name;
  }
  async function paid(invoice) {
    const { aag_order: id, aag_step: step } = invoice.metadata || {};
    if (id && step === linked.ID) return locked(id,(c,o)=>receiptUnit.settle(c,o,invoice));
    if (id && step === extra.ID) return locked(id,(c,o)=>addon.settle(c,o,invoice));
    if (!id || !offers[step]) throw new Error('Invalid upgrade invoice');
    return locked(id, async (c, order) => {
      const { rows } = await c.query('SELECT * FROM aag_offer_choices WHERE order_id=$1 AND step=$2', [id, Number(step)]);
      const choice = rows[0];
      if (!choice || choice.invoice_id !== invoice.id) throw new Error('Waiting for upgrade checkout record');
      if (choice.state === 'done') {
        if (choice.receipt_sent === false) await notify(c,order,choice,invoice,{name:choice.shop_order});
        return;
      }
      await settle(c, order, choice, invoice);
    });
  }
  async function action(id, body) {
    if (!enabled()) throw new AagError(503, 'Additional offers are unavailable.');
    if (!/^[a-f0-9]{24}$/.test(id) || typeof body.token !== 'string' || !/^[a-f0-9]{64}$/.test(body.token) ||
      !crypto.timingSafeEqual(Buffer.from(body.token), Buffer.from(token(id)))) throw new AagError(403, 'Please return to your order confirmation.');
    return locked(id, async (c, o) => {
      if (o.status !== 'paid') throw new AagError(409, 'Your original payment is still being confirmed.');
      if (!o.paid_at || Date.now() - new Date(o.paid_at).getTime() > 2 * 60 * 60 * 1000) throw new AagError(410, 'Your upgrade session has ended.');
      if (body.step === linked.ID) return receiptUnit.handle(c,o,body);
      if (greensPaused && (body.step === 1 || body.step === extra.ID)) {
        // Settle any invoice paid before the pause; block new/unpaid Greens add-ons while letting buyers continue.
        if (body.step === 1) {
          const prev1 = (await c.query('SELECT * FROM aag_offer_choices WHERE order_id=$1 AND step=1', [id])).rows[0];
          if (prev1?.invoice_id && prev1.state !== 'done') {
            const inv1 = await stripe().invoices.retrieve(prev1.invoice_id, { expand: ['payment_intent'] });
            if (inv1.status === 'paid') await settle(c, o, prev1, inv1);
          }
          if (body.action === 'accept') throw new AagError(409, 'All American Greens is currently sold out.');
        } else {
          const existingAddon = (await c.query('SELECT * FROM aag_addon WHERE order_id=$1', [id])).rows[0];
          if (existingAddon?.invoice_id && existingAddon.state !== 'done') {
            const invA = await stripe().invoices.retrieve(existingAddon.invoice_id, { expand: ['payment_intent'] });
            if (invA.status === 'paid') await addon.settle(c, o, invA);
          }
          if (body.action === 'accept' || body.action === 'quote')
            throw new AagError(409, 'All American Greens is currently sold out.');
        }
        return progress(c, o);
      }
      const state = await progress(c, o), step = state.step;
      if (step === extra.ID) {
        return addon.handle(c,o,state,body,progress);
      }
      if (step === 5 || (body.action !== 'status' && body.step !== step)) return state;
      if (!['accept', 'decline', 'status'].includes(body.action)) throw new AagError(400, 'Choose an offer or continue.');
      const s = stripe(), row = (await c.query('SELECT * FROM aag_offer_choices WHERE order_id=$1 AND step=$2', [id, step])).rows[0];
      let inv = row && row.invoice_id ? await s.invoices.retrieve(row.invoice_id, { expand: ['payment_intent'] }) : null;
      if (inv && inv.status === 'paid') {
        if (row.state !== 'done') await settle(c, o, row, inv);
        return progress(c, o);
      }
      if (inv && inv.status !== 'void' && (inv.status !== 'open' ||
          !['requires_payment_method','requires_confirmation','requires_action'].includes(inv.payment_intent?.status)))
        return {...state,processing:true};
      if (body.action === 'status') return state;
      if (body.action === 'decline') {
        if (inv && inv.status !== 'void') {
          await s.invoices.voidInvoice(inv.id);
        }
        await c.query(`INSERT INTO aag_offer_choices(order_id,step,quantity,keep_monthly,state) VALUES($1,$2,0,false,'declined')
          ON CONFLICT (order_id,step) DO UPDATE SET state='declined'`, [id, step]);
        if (step === 1) await addon.begin(c,o,body);
        return progress(c, o);
      }
      const quantity = body.quantity, amount = offers[step].packages[quantity];
      if (!Number.isInteger(quantity) || !amount) throw new AagError(400, 'Select a valid package.');
      await available(step,quantity);
      const keep = step === 1 && o.option === 'trial' && body.keepMonthly === true;
      if (row && row.state === 'open' && (inv?.status === 'void' || row.quantity !== quantity || row.keep_monthly !== keep)) {
        // The buyer changed the package before paying: void the unpaid invoice and start a fresh one.
        if (inv && inv.status !== 'void') await s.invoices.voidInvoice(inv.id);
        await c.query('DELETE FROM aag_offer_choices WHERE order_id=$1 AND step=$2', [id, step]);
        inv = null;
      }
      if (step === 4 && mode === 'live' && !(await eligible(o.email))) throw new AagError(409, 'This email already has an active membership. Continue without this offer.');
      const original = await s.paymentIntents.retrieve(o.stripe_payment_intent_id);
      if (original.status !== 'succeeded' || original.customer !== o.stripe_customer_id || !original.payment_method) throw new AagError(409, 'Your payment method is unavailable.');
      if (!inv) {
        const idem = 'aag-upgrade-' + id + '-' + step + '-' + quantity + '-' + (keep ? 'k' : 'r') + '-' + crypto.randomBytes(4).toString('hex');
        const md = { funnel: 'aag-upgrade', aag_order: id, aag_step: String(step), aag_quantity: String(quantity) };
        inv = await s.invoices.create({ customer: o.stripe_customer_id, collection_method: 'charge_automatically', auto_advance: false,
          pending_invoice_items_behavior: 'exclude', default_payment_method: original.payment_method, statement_descriptor: 'SIXPACKABS.COM',
          payment_settings: { payment_method_types: ['card'] }, metadata: md }, { idempotencyKey: idem + '-draft' });
        await s.invoiceItems.create({ customer: o.stripe_customer_id, invoice: inv.id, currency: 'usd', amount,
          description: offers[step].title + ' x ' + quantity }, { idempotencyKey: idem + '-item' });
        inv = await s.invoices.finalizeInvoice(inv.id, { auto_advance: false, expand: ['payment_intent'] }, { idempotencyKey: idem + '-final' });
        if (!inv.payment_intent || !inv.payment_intent.client_secret || inv.amount_due !== amount) throw new Error('Unexpected upgrade invoice');
        await c.query("INSERT INTO aag_offer_choices(order_id,step,quantity,keep_monthly,state,invoice_id) VALUES($1,$2,$3,$4,'open',$5)", [id, step, quantity, keep, inv.id]);
      }
      return { ...state, clientSecret: inv.payment_intent.client_secret, method: original.payment_method };
    });
  }
  return { session, action, paid, enabled, addon, receiptUnit };
}

module.exports = { createOffers, offers, itemsFor, variantsReady, schema };

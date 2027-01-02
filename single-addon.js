'use strict';

// A separate decision between pack 1 and offer 2. All calls run under the
// funnel's existing order lock. No numeric step, subscription or bundle code.
const ID = 'extra-unit';
const PRICE = 4700;
// Rows predating the price change were offered at $39. Never reprice one
// of those sessions or its Stripe retries and webhook deliveries.
function amountFor(row) {
  if (row.base_cents == null) return 3900;
  if (row.base_cents !== PRICE) throw new Error('Unexpected extra unit price');
  return PRICE;
}
const products = {
  gat: { title:'Great Again T', unit:'bottle', variant:'68049477796162' },
  aag: { title:'All American Greens', unit:'tub', variant:'68915171754306' }
};
function schema(f) {
  return `CREATE TABLE IF NOT EXISTS ${f}_addon (
    order_id TEXT PRIMARY KEY REFERENCES ${f}_orders(id), state TEXT NOT NULL,
    invoice_id TEXT UNIQUE, charged_cents INTEGER, tax_cents INTEGER, shop_order TEXT, receipt_sent BOOLEAN);
    ALTER TABLE ${f}_addon ADD COLUMN IF NOT EXISTS base_cents INTEGER;
    CREATE TABLE IF NOT EXISTS ${f}_addon_dispatch (invoice_id TEXT PRIMARY KEY)`;
}

function createAddon({f, db, mode, env, stripe, makeOrder, onPaid, OrderError, testTax = false, paused = false, available = null}) {
  const product = products[f], table = f + '_addon';
  const variant = env[f.toUpperCase() + '_SHOPIFY_VARIANT_ID'] || (f === 'gat' ? product.variant : '');
  const mapped = mode === 'test' || variant === product.variant;
  const read = async (c,id) => (await c.query('SELECT * FROM '+table+' WHERE order_id=$1',[id])).rows[0];
  const quote = (inv, base) => {
    if (testTax) return require('./gat-invoice-tax').invoiceAmounts(inv, base, true);
    if (inv && (inv.amount_due !== base || inv.total !== base || inv.subtotal !== base))
      throw new Error('Unexpected extra unit total');
    return {base, tax:0, total:base};
  };
  async function begin(c,o,body) {
    if (paused || !o.addon_eligible || !mapped || body.supportsExtraUnit !== PRICE || !['trial','single'].includes(o.option)) return;
    await c.query("INSERT INTO "+table+" (order_id,state,base_cents) VALUES ($1,'pending',$2) ON CONFLICT DO NOTHING",[o.id,PRICE]);
  }
  async function describe(c,o,state) {
    if (state.step === 1) return state;
    const row = await read(c,o.id);
    if (!row) return state;
    const pending = ['pending','open'].includes(row.state);
    const addon = {state:row.state, id:ID, title:product.title, unit:product.unit, quantity:1,
      chargedCents:row.charged_cents, taxCents:row.tax_cents, orderName:row.shop_order};
    if (pending && !paused && state.step === 2) {
      state.step = ID;
      addon.base = amountFor(row);
      if (!testTax) addon.quote = quote(null, addon.base);
    }
    return {...state, mode, addon};
  }
  async function settle(c,o,inv) {
    const row = await read(c,o.id);
    const md = inv.metadata || {};
    const base = row && amountFor(row);
    if (o.status !== 'paid' || !o.addon_eligible || !row || row.invoice_id !== inv.id ||
        md.funnel !== f+'-upgrade' || md[f+'_order'] !== o.id || md[f+'_step'] !== ID ||
        inv.customer !== o.stripe_customer_id || inv.currency !== 'usd' || inv.status !== 'paid' ||
        inv.amount_paid !== quote(inv,base).total || inv.livemode !== (mode === 'live'))
      throw new Error('Extra unit payment mismatch');
    // Retry an undelivered Greens receipt on replay without blocking the
    // buyer or repeating fulfillment. The email provider also keys by invoice.
    async function notify(shop) {
      if (!onPaid || row.receipt_sent) return;
      try {
        if (await onPaid(o,{step:ID,quantity:1,product},inv,shop))
          await c.query("UPDATE "+table+" SET receipt_sent=true WHERE order_id=$1",[o.id]);
      } catch { console.error('Extra unit receipt pending',f,inv.id); }
    }
    if (row.state === 'done') return notify({name:row.shop_order});
    const prior = await c.query("SELECT step,state FROM "+f+"_offer_choices WHERE order_id=$1",[o.id]);
    if (!prior.rows.some(r=>r.step===1 && r.state==='declined') || prior.rows.some(r=>r.step>1))
      throw new Error('Extra unit no longer pending');
    if (!mapped || row.state !== 'open') throw new Error('Extra unit unavailable');
    const line = {quantity:1, priceSet:{shopMoney:{amount:(base/100).toFixed(2),currencyCode:'USD'}},
      ...(mode === 'live' ? {variantId:'gid://shopify/ProductVariant/'+variant} :
        {title:product.title+' (TEST, do not ship)',requiresShipping:false})};
    // The checkout looks up the invoice tag first, including after a lost
    // Shopify response. Commit the send claim independently so a rollback
    // or a lagging tag index can never cause a second orderCreate.
    async function beforeCreate() {
      const sent = await db.query('INSERT INTO '+table+'_dispatch(invoice_id) VALUES($1) ON CONFLICT DO NOTHING RETURNING invoice_id',[inv.id]);
      if (!sent.rowCount) throw new Error('Awaiting Shopify invoice reconciliation');
    }
    const shop = await makeOrder(o,'upgrade',inv,{title:product.title+' x 1',lines:[line],beforeCreate});
    await c.query("UPDATE "+table+" SET state='done',shop_order=$2,charged_cents=$3,tax_cents=$4 WHERE order_id=$1",
      [o.id,shop.name,inv.amount_paid,quote(inv,base).tax]);
    await notify(shop);
  }
  async function handle(c,o,state,body,progress) {
    const s = stripe(), row = await read(c,o.id);
    const base = amountFor(row);
    const current = body.step === ID && body.action !== 'status';
    const action = current ? body.action : 'status';
    if (current && (!['accept','decline','quote'].includes(action) ||
        Object.keys(body).some(k=>!['action','token','step','quantity','amount','total','supportsExtraUnit'].includes(k)) ||
        (action === 'accept' && (body.quantity !== 1 || body.amount !== base || !Number.isInteger(body.total))) ||
        (body.quantity != null && body.quantity !== 1) || (body.amount != null && body.amount !== base)))
      throw new OrderError(400,'Invalid order details.');
    let inv = row.invoice_id ? await s.invoices.retrieve(row.invoice_id,{expand:['payment_intent']}) : null;
    if (inv?.status === 'paid') {
      await settle(c,o,inv);
      return progress(c,o);
    }
    if (inv && inv.status !== 'void' && (inv.status !== 'open' ||
        !['requires_payment_method','requires_confirmation','requires_action'].includes(inv.payment_intent?.status))) {
      return {...state,processing:true};
    }
    if (action === 'decline') {
      if (inv && inv.status !== 'void') {
        const result = await s.invoices.voidInvoice(inv.id);
        if (result.status !== 'void') throw new Error('Unconfirmed void');
      }
      await c.query("UPDATE "+table+" SET state='declined' WHERE order_id=$1",[o.id]);
      return progress(c,o);
    }
    if (!inv && (action === 'status' || (action === 'quote' && !testTax))) return state;
    if (paused) throw new OrderError(409, product.title + ' is currently sold out.');
    if (available && (action === 'accept' || action === 'quote')) await available(ID, 1);
    if (!mapped || inv?.status === 'void') throw new OrderError(409,'This offer is unavailable.');
    if (!testTax && action === 'accept' && body.total !== base) throw new OrderError(400,'Invalid total.');
    const original = await s.paymentIntents.retrieve(o.stripe_payment_intent_id);
    if (original.status !== 'succeeded' || original.customer !== o.stripe_customer_id || !original.payment_method)
      throw new OrderError(409,'Your payment method is unavailable.');
    if (!inv) {
      const key = suffix => ({idempotencyKey:[f,ID,o.id,suffix].join('-')});
      const metadata = {funnel:f+'-upgrade',[f+'_order']:o.id,[f+'_step']:ID};
      const tax = testTax ? {tax_behavior:'exclusive',tax_code:require('./gat-invoice-tax').testTaxCode(env,'SUPPLEMENT')} : {};
      inv = await s.invoices.create({customer:o.stripe_customer_id,collection_method:'charge_automatically',
        auto_advance:false,pending_invoice_items_behavior:'exclude',default_payment_method:original.payment_method,
        statement_descriptor:'SIXPACKABS.COM',metadata,...(testTax ? {automatic_tax:{enabled:true}} : {})},key('draft'));
      await s.invoiceItems.create({customer:o.stripe_customer_id,invoice:inv.id,currency:'usd',amount:base,
        ...tax,description:product.title+' x 1'},key('item'));
      inv = await s.invoices.finalizeInvoice(inv.id,{auto_advance:false,expand:['payment_intent']},key('final'));
      await c.query("UPDATE "+table+" SET state='open',invoice_id=$2 WHERE order_id=$1",[o.id,inv.id]);
    }
    const price = quote(inv,base), pi = inv.payment_intent;
    if (inv.currency !== 'usd' || inv.customer !== o.stripe_customer_id || pi?.amount !== price.total ||
        !pi.client_secret || inv.livemode !== (mode === 'live')) throw new Error('Invalid extra unit invoice');
    state.addon.quote = price;
    state.addon.state = 'open';
    if (action !== 'accept') return state;
    if (body.total !== price.total) throw new OrderError(400,'Invalid total.');
    return {...state,clientSecret:pi.client_secret,method:original.payment_method};
  }
  async function receipt(id) {
    const row = await read(db,id);
    if (row?.state !== 'done') return null;
    return {step:ID,title:product.title,unit:product.unit,quantity:1,chargedCents:row.charged_cents,
      taxCents:row.tax_cents,orderName:row.shop_order};
  }
  return {begin,describe,handle,settle,receipt};
}
module.exports = {ID,schema,createAddon};

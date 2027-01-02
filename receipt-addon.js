'use strict';

// The product is determined only by the paid source order, never by a URL.
// Each call runs inside the existing checkout's authenticated order lock.
const ID = 'receipt-unit';
const PRICE = 4700;
const products = {
  gat: { sku:'DANIE-MV-6013', title:'Great Again T', unit:'bottle', variant:'68049477796162' },
  aag: { sku:'ROC937', title:'All American Greens', unit:'tub', variant:'68915171754306' }
};
const schema = f => `
  CREATE TABLE IF NOT EXISTS ${f}_receipt_units (
    order_id TEXT PRIMARY KEY REFERENCES ${f}_orders(id), invoice_id TEXT UNIQUE NOT NULL,
    original_shop_order TEXT NOT NULL, previous_cents INTEGER NOT NULL,
    shop_order TEXT, receipt_sent BOOLEAN NOT NULL DEFAULT false);
  CREATE TABLE IF NOT EXISTS ${f}_receipt_dispatch (invoice_id TEXT PRIMARY KEY)`;

function createReceiptUnit({f, db, mode, env, stripe, shopify, makeOrder, onPaid, OrderError}) {
  const target = f === 'gat' ? 'aag' : 'gat';
  const product = products[target], table = f + '_receipt_units';
  const unavailable = {status:'unavailable'};
  const read = async (c,id) => (await c.query('SELECT * FROM '+table+' WHERE order_id=$1',[id])).rows[0];
  const paid = row => ({status:'paid',target,amountCents:PRICE,previousCents:row.previous_cents,
    orderName:row.shop_order,originalOrderName:row.original_shop_order});
  const receipt = async id => {
    const row = await read(db,id);
    return row?.shop_order ? paid(row) : null;
  };
  // Dan approved the two short receipt offers on 2026-12-17. Keep the
  // launch and inventory checks independent of the earlier upsell steps.
  const inventory = `query ReceiptVariant($id: ID!) {
  productVariant(id: $id) {
    sku
    product { status }
    availableForSale
    sellableOnlineQuantity
    inventoryItem { requiresShipping tracked }
  }
}`;
  async function available() {
    if (target === 'aag' && (env.AAG_SALES_PAUSED === '1' || env.AAG_SALES_PAUSED === 'true')) return false;
    const flag = env[f.toUpperCase()+'_RECEIPT_ADDON'];
    if (mode === 'test') return flag === 'test:'+target+':4700';
    // Both checkouts must have finished launch. A test key or a paused
    // checkout always wins, including while the launch settings are changing.
    if (mode !== 'live' || flag !== 'live:'+target+':4700:'+product.sku) return false;
    for (const key of ['GAT','AAG']) {
      if (!env[key+'_STRIPE_SECRET_KEY']?.startsWith('sk_live_') ||
          !env[key+'_STRIPE_PUBLISHABLE_KEY']?.startsWith('pk_live_') ||
          !env[key+'_STRIPE_WEBHOOK_SECRET'] || env[key+'_UPSELLS_OPEN'] !== '1' ||
          (env[key+'_SHOPIFY_SHOP'] || env.GAT_SHOPIFY_SHOP) !== '1yar3v-ie.myshopify.com') return false;
    }
    // Match the checkout's default bottle. Never assume a Greens mapping.
    if ((env.GAT_SHOPIFY_VARIANT_ID || products.gat.variant) !== products.gat.variant ||
        env.AAG_SHOPIFY_VARIANT_ID !== products.aag.variant) return false;
    try {
      const {productVariant:v} = await shopify(inventory,{id:'gid://shopify/ProductVariant/'+product.variant});
      return v?.sku === product.sku && v.product.status === 'ACTIVE' && v.availableForSale &&
        v.inventoryItem.requiresShipping && (v.inventoryItem.tracked ? v.sellableOnlineQuantity>0 : target==='gat');
    } catch { return false; }
  }
  function verify(o,row,inv) {
    const md = inv.metadata || {};
    if (!row || inv.id !== row.invoice_id || o.status !== 'paid' || o.mode !== mode ||
        inv.livemode !== (mode === 'live') || inv.customer !== o.stripe_customer_id ||
        md.funnel !== f+'-upgrade' || md[f+'_order'] !== o.id || md[f+'_step'] !== ID ||
        md.receipt_target !== target || md.parent_invoice !== o.stripe_invoice_id ||
        inv.currency !== 'usd' || inv.subscription || inv.amount_due !== PRICE ||
        inv.subtotal !== PRICE || inv.total !== PRICE) throw new Error('Receipt invoice mismatch');
  }
  async function settle(c,o,inv) {
    const row = await read(c,o.id);
    verify(o,row,inv);
    if (inv.status !== 'paid' || inv.amount_paid !== PRICE) throw new Error('Receipt payment mismatch');
    if (!row.shop_order) {
      const line = {quantity:1,priceSet:{shopMoney:{amount:'47.00',currencyCode:'USD'}},
        ...(mode === 'live' ? {variantId:'gid://shopify/ProductVariant/'+product.variant} :
          {title:product.title+' (TEST, do not ship)',requiresShipping:false})};
      async function beforeCreate() {
        // A lost provider response must never dispatch a second parcel.
        const claim = await db.query('INSERT INTO '+f+'_receipt_dispatch(invoice_id) VALUES($1) ON CONFLICT DO NOTHING RETURNING invoice_id',[inv.id]);
        if (!claim.rowCount) throw new Error('Awaiting receipt order reconciliation');
      }
      const shop = await makeOrder(o,'upgrade',inv,{title:product.title+' x 1',lines:[line],
        receiptParent:row.original_shop_order,beforeCreate});
      if (!shop?.name || shop.name === row.original_shop_order) throw new Error('Missing linked order');
      await c.query('UPDATE '+table+' SET shop_order=$2 WHERE order_id=$1',[o.id,shop.name]);
      row.shop_order = shop.name;
    }
    if (onPaid && !row.receipt_sent) {
      try {
        if (await onPaid(o,{step:ID,quantity:1,product},inv,{name:row.shop_order}))
          await c.query('UPDATE '+table+' SET receipt_sent=true WHERE order_id=$1',[o.id]);
      } catch { console.error('Linked receipt delivery pending',inv.id); }
    }
    return paid(row);
  }
  async function handle(c,o,body) {
    if (!['status','accept'].includes(body.action) ||
        Object.keys(body).some(k=>!['step','action','token','amount','target'].includes(k)) ||
        body.target !== target || body.amount !== PRICE) throw new OrderError(400,'Invalid receipt offer.');
    const s = stripe();
    let row = await read(c,o.id);
    if (row?.shop_order) return paid(row);
    let inv;
    if (row) {
      inv = await s.invoices.retrieve(row.invoice_id,{expand:['payment_intent']});
      verify(o,row,inv);
      if (inv.status === 'paid') return settle(c,o,inv);
      if (inv.status !== 'open') return unavailable;
      if (!['requires_payment_method','requires_confirmation','requires_action'].includes(inv.payment_intent?.status))
        return {status:'processing'};
    }
    if (!await available() || !['single','trial'].includes(o.option)) return unavailable;
    const base = (await c.query('SELECT * FROM '+f+'_charges WHERE stripe_invoice_id=$1 AND order_id=$2',[o.stripe_invoice_id,o.id])).rows[0];
    if (base?.state !== 'done' || !base.shopify_order_name || base.amount_cents !== o.amount_cents ||
        !['first','single'].includes(base.kind)) return unavailable;
    const choices = (await c.query('SELECT * FROM '+f+'_offer_choices WHERE order_id=$1',[o.id])).rows;
    const reqSteps = (f === 'aag' && (env.AAG_SALES_PAUSED === '1' || env.AAG_SALES_PAUSED === 'true')) ? [2,3,4] : [1,2,3,4];
    if (!reqSteps.every(step=>choices.some(r=>r.step===step && ['done','declined'].includes(r.state))) ||
        choices.some(r=>r.state==='done' && r.product_id==='all-american-greens')) return unavailable;
    const extra = (await c.query('SELECT * FROM '+f+'_addon WHERE order_id=$1',[o.id])).rows[0];
    if (extra && !['declined','done'].includes(extra.state)) return unavailable;
    const amounts = choices.filter(r=>r.state==='done').map(r=>r.charged_cents);
    if (extra?.state === 'done') amounts.push(extra.charged_cents);
    if (amounts.some(a=>!Number.isSafeInteger(a) || a<0)) return unavailable;
    const previous = amounts.reduce((a,b)=>a+b,o.amount_cents);
    const ready = {status:'ready',target,amountCents:PRICE,mode};
    if (body.action === 'status') return ready;
    const original = await s.paymentIntents.retrieve(o.stripe_payment_intent_id);
    if (original.status !== 'succeeded' || !original.payment_method || original.customer !== o.stripe_customer_id ||
        original.invoice !== o.stripe_invoice_id || original.amount_received !== o.amount_cents ||
        original.currency !== 'usd' || original.livemode !== (mode === 'live')) return unavailable;
    if (!inv) {
      const key = suffix => ({idempotencyKey:[f,ID,o.id,suffix].join('-')});
      const metadata = {funnel:f+'-upgrade',[f+'_order']:o.id,[f+'_step']:ID,receipt_target:target,parent_invoice:o.stripe_invoice_id};
      const draft = await s.invoices.create({customer:o.stripe_customer_id,collection_method:'charge_automatically',
        auto_advance:false,pending_invoice_items_behavior:'exclude',default_payment_method:original.payment_method,
        statement_descriptor:'SIXPACKABS.COM',metadata},key('draft'));
      await s.invoiceItems.create({customer:o.stripe_customer_id,invoice:draft.id,currency:'usd',amount:PRICE,
        description:product.title+' x 1'},key('item'));
      inv = await s.invoices.finalizeInvoice(draft.id,{auto_advance:false,expand:['payment_intent']},key('final'));
      row = {invoice_id:inv.id};
      verify(o,row,inv);
      await c.query('INSERT INTO '+table+'(order_id,invoice_id,original_shop_order,previous_cents) VALUES($1,$2,$3,$4)',
        [o.id,inv.id,base.shopify_order_name,previous]);
    }
    const pi = inv.payment_intent;
    if (inv.status !== 'open' || pi?.amount !== PRICE || !pi.client_secret || pi.customer !== o.stripe_customer_id ||
        inv.default_payment_method !== original.payment_method) throw new Error('Invalid receipt payment');
    return {...ready,clientSecret:pi.client_secret,method:original.payment_method};
  }
  return {handle,settle,receipt};
}
module.exports = {ID,schema,createReceiptUnit};

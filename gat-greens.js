'use strict';

const {invoiceAmounts,shopifyInvoiceTax} = require('./gat-invoice-tax');
const APP = 'abs-by-ai-lifetime';
const GREENS = 'all-american-greens';
const variant = '68915171754306';
const base = 3900;
const offer = {title:'All American Greens', packages:{1:base}, variants:[variant]};
const schema = `
  ALTER TABLE gat_offer_choices ADD COLUMN IF NOT EXISTS product_id TEXT;
  ALTER TABLE gat_offer_choices ADD COLUMN IF NOT EXISTS base_cents INTEGER;
  ALTER TABLE gat_offer_choices ADD COLUMN IF NOT EXISTS variant_id TEXT;
  ALTER TABLE gat_offer_choices ADD COLUMN IF NOT EXISTS charged_cents INTEGER;
  ALTER TABLE gat_offer_choices ADD COLUMN IF NOT EXISTS sales_tax_cents INTEGER;
  CREATE TABLE IF NOT EXISTS gat_greens_dispatch(invoice_id TEXT PRIMARY KEY)`;

// The checkout app has read_products. Supplier routing is verified in
// Shopify Admin before enabling the specific Rocktomic SKU for this mode.
const inventoryQuery = `query {
  productVariant(id:"gid://shopify/ProductVariant/68915171754306"){
    title sku product{title status}
    availableForSale sellableOnlineQuantity inventoryItem{requiresShipping tracked}
  }
}`;

function createGreens({db,env,mode,shopify,stripe,makeOrder,GatError}) {
  const taxCode = env[mode==='live'?'GAT_TAX_CODE_SUPPLEMENT':'GAT_TEST_TAX_CODE_SUPPLEMENT'];
  async function available(order) {
    if (env.AAG_SALES_PAUSED === '1' || env.AAG_SALES_PAUSED === 'true') return false;
    const a=order.ship;
    if (env.GAT_GREENS_UPSELL !== mode+':Rocktomic:ROC937' || !['live','test'].includes(mode) ||
        env.AAG_SHOPIFY_VARIANT_ID !== variant || env.GAT_SHOPIFY_SHOP !== '1yar3v-ie.myshopify.com' ||
        !/^txcd_[0-9]{8}$/.test(taxCode || '') || !a?.address1 || !a.city || !a.state || !a.zip || a.country!=='US')
      return false;
    try {
      const v=(await shopify(inventoryQuery,{})).productVariant;
      const item=v.inventoryItem;
      return v.sku==='ROC937' && v.title==='1 tub' && v.product.title===offer.title &&
        v.product.status==='ACTIVE' && item.requiresShipping && item.tracked &&
        v.availableForSale && v.sellableOnlineQuantity>0;
    } catch { return false; }
  }

  function validate(o,row,inv) {
    const md=inv.metadata || {};
    if (o.status!=='paid' || row.product_id!==GREENS || row.variant_id!==variant ||
        row.step!==4 || row.quantity!==1 || row.base_cents!==base || row.keep_monthly ||
        row.invoice_id!==inv.id || inv.currency!=='usd' || inv.customer!==o.stripe_customer_id ||
        inv.livemode!==(mode==='live') || md.funnel!=='gat-upgrade' || md.gat_order!==o.id ||
        md.gat_step!=='4' || md.product_id!==GREENS || md.base_cents!==String(base) || md.variant_id!==variant)
      throw new Error('Greens invoice mismatch');
    const quote=invoiceAmounts(inv,base,true);
    if (row.charged_cents!=null && (row.charged_cents!==quote.total || row.sales_tax_cents!==quote.tax)) throw new Error('Greens total changed');
    return quote;
  }

  async function settle(c,o,row,inv) {
    const quote=validate(o,row,inv);
    if (row.state!=='open' || inv.status!=='paid' || inv.amount_paid!==quote.total)
      throw new Error('Unconfirmed Greens invoice');
    // Reconcile by invoice tag first. Keep the dispatch claim outside the order
    // transaction in case Shopify takes the order but its response is lost.
    async function beforeCreate(){
      const claim=await db.query('INSERT INTO gat_greens_dispatch(invoice_id) VALUES($1) ON CONFLICT DO NOTHING RETURNING invoice_id',[inv.id]);
      if(!claim.rowCount) throw new Error('Awaiting Greens order reconciliation');
    }
    const line={quantity:1,priceSet:{shopMoney:{amount:(base/100).toFixed(2),currencyCode:'USD'}},
      ...(mode==='live'?{variantId:'gid://shopify/ProductVariant/'+row.variant_id,requiresShipping:true}:
        {title:offer.title+' (TEST, do not ship)',requiresShipping:false})};
    const shop=await makeOrder(o,'upgrade',inv,{title:offer.title+' (1 tub)',lines:[line],
      greensTaxLines:await shopifyInvoiceTax(stripe(),inv),beforeCreate});
    await c.query("UPDATE gat_offer_choices SET state='done',shop_order=$2 WHERE order_id=$1 AND step=4",[o.id,shop.name]);
  }

  async function handle(c,o,row,body,state,progress){
    const s=stripe(), action=body.action;
    const bad=()=>new GatError(409,'Offer changed. Refresh your order before continuing.');
    if (action!=='status' && (body.productId!==GREENS || body.amount!==base || body.quantity!==1 ||
        body.keepMonthly===true || !['quote','accept-greens','decline'].includes(action))) throw bad();
    let inv=row.invoice_id ? await s.invoices.retrieve(row.invoice_id,{expand:['payment_intent']}) : null;
    if(inv){
      validate(o,row,inv);
      if(inv.status==='paid'){
        await settle(c,o,row,inv);
        return progress(c,o);
      }
      if(inv.status!=='void' && (inv.status!=='open' ||
          !['requires_payment_method','requires_confirmation','requires_action'].includes(inv.payment_intent?.status)))
        return {...state,processing:true};
    }
    if(action==='status') return state;
    if(action==='decline'){
      if(inv && inv.status!=='void' && (await s.invoices.voidInvoice(inv.id)).status!=='void')
        throw new Error('Unconfirmed cancellation');
      await c.query("UPDATE gat_offer_choices SET state='declined' WHERE order_id=$1 AND step=4",[o.id]);
      return progress(c,o);
    }
    if(inv?.status==='void' || !(await available(o))) throw new GatError(409,'All American Greens is unavailable. Continue to your receipt.');
    if(action==='accept-greens' && (!inv || body.total!==row.charged_cents)) throw bad();
    const original=await s.paymentIntents.retrieve(o.stripe_payment_intent_id);
    if(original.status!=='succeeded' || original.customer!==o.stripe_customer_id || !original.payment_method) throw bad();
    if(!inv){
      const idem='gat-greens-'+o.id;
      const metadata={funnel:'gat-upgrade',gat_order:o.id,gat_step:'4',product_id:GREENS,base_cents:String(base),variant_id:variant};
      inv=await s.invoices.create({customer:o.stripe_customer_id,collection_method:'charge_automatically',auto_advance:false,
        pending_invoice_items_behavior:'exclude',default_payment_method:original.payment_method,automatic_tax:{enabled:true},
        statement_descriptor:'SIXPACKABS.COM',metadata},{idempotencyKey:idem+'-draft'});
      await s.invoiceItems.create({customer:o.stripe_customer_id,invoice:inv.id,currency:'usd',amount:base,
        tax_behavior:'exclusive',tax_code:taxCode,description:offer.title+' × 1'},{idempotencyKey:idem+'-item'});
      inv=await s.invoices.finalizeInvoice(inv.id,{auto_advance:false,expand:['payment_intent']},{idempotencyKey:idem+'-final'});
      row.invoice_id=inv.id;
      const quote=validate(o,row,inv);
      await c.query("UPDATE gat_offer_choices SET state='open',invoice_id=$2,charged_cents=$3,sales_tax_cents=$4 WHERE order_id=$1 AND step=4",
        [o.id,inv.id,quote.total,quote.tax]);
    }
    const quote=validate(o,row,inv);
    if(inv.status!=='open' || inv.payment_intent?.amount!==quote.total || !inv.payment_intent.client_secret) throw bad();
    if(action==='quote') return {...state,quote};
    return {...state,quote,clientSecret:inv.payment_intent.client_secret,method:original.payment_method};
  }
  return {available,handle,settle};
}
module.exports={APP,GREENS,variant,base,offer,schema,createGreens};

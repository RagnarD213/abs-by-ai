// Isolated gate tests. No Stripe, network, order creation or customer data.
'use strict';
const assert = require('node:assert/strict');
const {createReceiptUnit} = require('../../receipt-addon');
async function run(f,target,variant,sku) {
  const env = {GAT_SHOPIFY_SHOP:'1yar3v-ie.myshopify.com',
    AAG_SHOPIFY_VARIANT_ID:'68915171754306'};
  for(const key of ['AAG','GAT']) {
    env[key+'_STRIPE_SECRET_KEY']='sk_live_fixture';
    env[key+'_STRIPE_PUBLISHABLE_KEY']='pk_live_fixture';
    env[key+'_STRIPE_WEBHOOK_SECRET']='whsec_fixture';
    env[key+'_UPSELLS_OPEN']='1';
  }
  const order = {id:'test',option:'single',amount_cents:9700,stripe_invoice_id:'base'};
  const v = {sku,product:{status:'ACTIVE'},inventoryItem:{requiresShipping:true,tracked:true},
    availableForSale:true,sellableOnlineQuantity:1};
  const c = {async query(sql) {
    if (sql.includes('_charges')) return {rows:[{state:'done',shopify_order_name:'#Test',amount_cents:9700,kind:'single'}]};
    if (sql.includes('_offer_choices')) return {rows:[1,2,3,4].map(step=>({step,state:'declined'}))};
    return {rows:[]};
  }};
  let lookups=0;
  const unit = createReceiptUnit({f,env,mode:'live',stripe:()=>({}),shopify:async (q,{id})=>{
    lookups++;
    assert.equal(id,'gid://shopify/ProductVariant/'+variant);
    return {productVariant:v};
  }});
  const status = async()=> (await unit.handle(c,order,{action:'status',target,amount:4700})).status;
  assert.equal(await status(),'unavailable');assert.equal(lookups,0);
  env[f.toUpperCase()+'_RECEIPT_ADDON']='live:'+target+':4700:'+sku;
  assert.equal(await status(),'ready');
  for (const [key,value] of Object.entries({GAT_SHOPIFY_VARIANT_ID:'wrong',AAG_SHOPIFY_VARIANT_ID:'',
    AAG_STRIPE_SECRET_KEY:'sk_test_fixture',GAT_STRIPE_PUBLISHABLE_KEY:'pk_test_fixture',
    AAG_UPSELLS_OPEN:'0',GAT_UPSELLS_OPEN:'0',AAG_STRIPE_WEBHOOK_SECRET:'',AAG_SHOPIFY_SHOP:'other.invalid'})) {
    const old=env[key];
    env[key]=value;
    assert.equal(await status(),'unavailable',key);
    env[key]=old;
  }
  v.sellableOnlineQuantity=0;
  assert.equal((await unit.handle(c,order,{action:'accept',target,amount:4700})).status,'unavailable');
  v.sellableOnlineQuantity=1;
  assert.equal(await status(),'ready');
  v.sellableOnlineQuantity=0;
  assert.equal(await status(),'unavailable');
  v.inventoryItem.tracked=false;
  assert.equal(await status(),target==='gat'?'ready':'unavailable');
  v.availableForSale=false;
  assert.equal(await status(),'unavailable');
  v.availableForSale=true;v.sku='other';
  assert.equal(await status(),'unavailable');
  console.log('PASS release switch, variant, supplier SKU and stock',target);
}
(async()=>{await run('gat','aag','68915171754306','ROC937');await run('aag','gat','68049477796162','DANIE-MV-6013')})()
  .catch(e=>{console.error(e);process.exitCode=1});

'use strict';
// Run with node --test test-shopify-greens-notice.js. No external services.
const {test} = require('node:test');
const assert = require('node:assert/strict');
const {newDb} = require('pg-mem');
const {createStoreNotices} = require('./shopify-greens-notice');
const now = new Date('2026-12-19T21:18:00Z');
const page = (nodes, endCursor=null) => ({nodes,pageInfo:{hasNextPage:!!endCursor,endCursor}});
const line = (id='68915171754306') => ({variant:{id:'gid://shopify/ProductVariant/'+id},
  title:'All American Greens (Backordered)', currentQuantity:1});
const order = (id,opts={}) => ({id:'gid://shopify/Order/'+id,name:'#'+id,test:false,sourceName:'web',
  tags:[],displayFinancialStatus:'PAID',email:'buyer@example.invalid',createdAt:now.toISOString(),
  lineItems:page([line()]),...opts});
function setup(orders) {
  const db = new (newDb().adapters.createPg().Pool)();
  const messages=[], failures=[];
  const config={db,log:{log(){},warn(...a){failures.push(a)},error(...a){failures.push(a)}},
    shopify:async (q,v)=>{
      if (v.id) return {order:{lineItems:page([line()])}};
      assert.match(v.q,/sku:ROC937/);
      return {orders:v.after?page(orders.slice(2)):page(orders.slice(0,2),orders.length>2?'more':null)};
    },
    deliver:async(o,key)=>{messages.push(key);return true;}};
  return {db,messages,failures,config,run:createStoreNotices(config)};
}
test('all sizes, mixed carts, retried scans and more line items',async()=>{
  const x=setup([order(1),order(2,{lineItems:page([line('68915171787074'),line('68915171950914')])}),
    order(3,{lineItems:page([line('68915171819842'),line()])}),order(4,{lineItems:page([],'next')})]);
  assert.equal(await x.run(now),4);
  assert.equal(await x.run(now),0);
  assert.deepEqual(x.failures,[]);
  assert.deepEqual(x.messages,['shop-greens-1','shop-greens-2','shop-greens-3','shop-greens-4']);
});
test('exclude tests, refunds, cancellations, non-storefront, prior orders, funnel, no Greens or no backorder',async()=>{
  const x=setup([{test:true},{displayFinancialStatus:'REFUNDED'},{displayFinancialStatus:'PENDING'},
    {cancelledAt:now},{sourceName:'api'},{createdAt:'2026-12-18T18:13:00Z'},{tags:['aag-one-page']},
    {tags:['gat-one-page']},{lineItems:page([line('68915171950914')])},
    {lineItems:page([{...line(),currentQuantity:0}])},{lineItems:page([{...line(),title:'All American Greens'}])},
    {email:null}].map((o,i)=>order(i,o)));
  assert.equal(await x.run(now),0);assert.equal(x.messages.length,0);
  assert.equal(x.failures.length,1);
});
test('failed sends retry once the lease expires, using the same key',async()=>{
  const x=setup([order(5)]);
  const failing=createStoreNotices({...x.config,deliver:async(o,k)=>{x.messages.push(k);return x.messages.length>1;}});
  assert.equal(await failing(now),0);
  assert.equal(await failing(now),0);
  await x.db.query("update shop_greens_notices set retry_at='2020-01-01'");
  assert.equal(await failing(now),1);
  assert.deepEqual(x.messages,['shop-greens-5','shop-greens-5']);
});

test('checkout integration sends the configured delay only after payment and uses a stable delivery key',async t=>{
  const db=new (newDb().adapters.createPg().Pool)(), requests=[];
  const env={AAG_STRIPE_SECRET_KEY:'sk_live_fixture',AAG_SHOPIFY_SHOP:'1yar3v-ie.myshopify.com',
    AAG_SHOPIFY_CLIENT_ID:'fixture',AAG_SHOPIFY_CLIENT_SECRET:'fixture', AAG_SHOPIFY_VARIANT_ID:'68915171754306',
    AAG_RESEND_API_KEY:'fixture', AAG_BACKORDER_DELAY:'4 to 6 weeks'};
  const fetchImpl=async (url,opts)=>{
    const ok=data=>({ok:true,json:async()=>data});
    if(url.endsWith('/oauth/access_token')) return ok({access_token:'fixture',expires_in:86400});
    if(url.endsWith('/graphql.json'))return ok({data:{orders:page([order(6),order(7,{tags:['aag-backorder']})])}});
    assert.equal(url,'https://api.resend.com/emails');
    requests.push(opts);
    return ok({});
  };
  let check;
  t.mock.method(global,'setTimeout',(fn,delay)=>{assert.equal(delay,15000);check=fn;return {unref(){}}});
  t.mock.method(global,'setInterval',(fn,delay)=>{assert.equal(delay,120000);return {unref(){}}});
  require('./aag-checkout').createAagCheckout({env,db,fetchImpl,log:{log(){},error:assert.fail}}).startStoreNotices();
  t.mock.restoreAll();
  await check();await check();
  assert.equal(requests.length,1);
  const mail=JSON.parse(requests[0].body);
  assert.deepEqual(mail.to,['buyer@example.invalid']);
  assert.match(mail.subject,/#6/);
  assert.match(mail.html,/shipping delay of <b>4 to 6 weeks<\/b>/);
  assert.equal(requests[0].headers['Idempotency-Key'],'shop-greens-6');
});

// Offline. No credentials, network orders, real payments, email or account access.
'use strict';
const assert=require('node:assert/strict');
const {newDb}=require('pg-mem');
const {createGatCheckout}=require('../../gat-checkout');
const {APP,GREENS,variant}=require('../../gat-greens');
async function proof(){
  const db=new (newDb().adapters.createPg().Pool)();
  const invs=[],orders=[],env={GAT_STRIPE_SECRET_KEY:'sk_live_fixture',GAT_LINK_SECRET:'fixture',
    GAT_SHOPIFY_SHOP:'1yar3v-ie.myshopify.com',GAT_SHOPIFY_CLIENT_ID:'fixture',GAT_SHOPIFY_CLIENT_SECRET:'fixture',
    GAT_TAX_CODE_SUPPLEMENT:'txcd_00000001',GAT_UPSELLS_OPEN:'1',GAT_GREENS_UPSELL:'live:Rocktomic:ROC937',AAG_SHOPIFY_VARIANT_ID:variant};
  let grants=0,checks=0,stock=5,tax=312;
  const stripe={
    paymentIntents:{retrieve:async()=>({status:'succeeded',customer:'cus',payment_method:'pm'})},
    invoices:{
      create:async p=>{
        const i={...p,id:'in_'+invs.length,livemode:true,status:'draft',currency:'usd'};
        invs.push(i);return i;
      },
      retrieve:async id=>invs.find(i=>i.id===id),
      finalizeInvoice:async id=>{
        const i=await stripe.invoices.retrieve(id);
        return Object.assign(i,{status:'open',payment_intent:{status:'requires_payment_method',amount:i.total,client_secret:id+'_secret'}});
      },
      voidInvoice:async id=>Object.assign(await stripe.invoices.retrieve(id),{status:'void'})
    },
    invoiceItems:{create:async p=>{
      const i=await stripe.invoices.retrieve(p.invoice);
      const greens=i.metadata.product_id===GREENS, t=greens?tax:0;
      if(greens){
        assert.equal(p.tax_code,env.GAT_TAX_CODE_SUPPLEMENT);assert.equal(p.tax_behavior,'exclusive');
        assert.equal(i.automatic_tax.enabled,true);assert.equal(p.amount,3900);
        i.automatic_tax.status='complete';
      }
      Object.assign(i,{total:p.amount+t,subtotal_excluding_tax:p.amount,amount_due:p.amount+t,
        total_tax_amounts:t?[{amount:t,inclusive:false,tax_rate:{percentage:8,display_name:'Fixture'}}]:[]});
    }}
  };
  const fetchImpl=async(url,req)=>{
    assert.ok(url.startsWith('https://'+env.GAT_SHOPIFY_SHOP+'/admin/'));
    const ok=data=>({ok:true,json:async()=>data});
    if(url.includes('oauth'))return ok({access_token:'fixture'});
    const {query,variables}=JSON.parse(req.body);
    if(query.includes('productVariant(')){
      assert.ok(query.includes(variant));
      return ok({data:{productVariant:{title:'1 tub',sku:'ROC937',product:{status:'ACTIVE',title:'All American Greens'},
        inventoryItem:{tracked:true,requiresShipping:true},availableForSale:stock>0,sellableOnlineQuantity:stock}}});
    }
    if(query.includes('orders(first'))return ok({data:{orders:{nodes:[]}}});
    assert.ok(query.includes('orderCreate'));orders.push(variables);
    return ok({data:{orderCreate:{order:{id:'test',name:'#'+orders.length},userErrors:[]}}});
  };
  const app=createGatCheckout({db,env,fetchImpl,stripeFactory:()=>stripe,
    eligibleLifetime:async()=>{checks++;return true;},grantLifetime:async()=>{grants++;}}).internals;
  const u=app.upgrades;
  const ship={address1:'123 Fixture Lane',city:'Austin',state:'TX',zip:'78701',country:'US'};
  async function buyer(option='trial',modern=true){
    const id=require('crypto').randomBytes(12).toString('hex');
    await app.summary(id,false).catch(e=>assert.equal(e.status,404));
    await db.query(`INSERT INTO gat_orders(id,mode,option,status,email,first_name,last_name,ship,paid_at,stripe_customer_id,
        stripe_payment_intent_id,stripe_subscription_id,amount_cents) VALUES($1,'live',$2,'paid','buyer@example.invalid','Test','Buyer',$3,now(),'cus','pi',$4,$5)`,
      [id,option,ship,option==='trial'?'sub':null,option==='trial'?999:9700]);
    const act=(action,props={})=>u.action(id,{token:u.session(id).offerToken,step:4,action,supportsGreens:modern,...props});
    for(let step=1;step<=3;step++)await act('decline',{step});
    return {id,act};
  }
  const selection={quantity:1,productId:GREENS,amount:3900};
  for(const option of ['trial','single']){
    tax=option==='trial'?312:0;
    const {id,act}=await buyer(option);
    const num=invs.length, count=orders.length;
    assert.deepEqual((await act('status')).offer,{productId:GREENS,amount:3900});
    await assert.rejects(act('accept',{quantity:1,supportsGreens:false}),e=>e.status===409);
    for(const change of [{quantity:2},{productId:APP},{amount:6700},{keepMonthly:true}])
      await assert.rejects(act('quote',{...selection,...change}),e=>e.status===409);
    assert.equal(invs.length,num);
    const {quote,clientSecret}=await act('quote',selection);
    assert.equal(clientSecret,undefined);assert.deepEqual(quote,{base:3900,tax,total:3900+tax});
    assert.deepEqual((await act('quote',selection)).quote,quote);
    const accept={...selection,total:quote.total};
    await assert.rejects(act('accept-greens',{...accept,total:1}),e=>e.status===409);
    stock=0;await assert.rejects(act('accept-greens',accept),e=>e.status===409);stock=5;
    const out=await act('accept-greens',accept), i=invs.at(-1);
    assert.equal(out.method,'pm');assert.equal(out.clientSecret,i.id+'_secret');
    for(const status of ['requires_payment_method','requires_action']){
      i.payment_intent.status=status;
      assert.equal((await act('accept-greens',accept)).clientSecret,out.clientSecret);
    }
    i.payment_intent.status='processing';assert.ok((await act('decline',selection)).processing);
    assert.equal(invs.length,num+1);assert.equal(orders.length,count);
    Object.assign(i,{status:'paid',amount_paid:i.total});
    await assert.rejects(u.paid({...i,metadata:{...i.metadata,product_id:APP}}),/mismatch/);
    await assert.rejects(u.paid({...i,amount_paid:1}),/Unconfirmed/);
    env.GAT_GREENS_UPSELL='off';env.AAG_SHOPIFY_VARIANT_ID='';
    if(option==='trial') await app.handleEvent({type:'invoice.paid',data:{object:{id:i.id}}});
    assert.equal((await act('status')).step,5);
    await u.paid(i);await u.paid(i);
    assert.equal(orders.length,count+1);
    const {order,options}=orders.at(-1);
    assert.equal(order.shippingAddress.address1,ship.address1);assert.equal(order.shippingAddress.zip,ship.zip);
    assert.equal(order.shippingLines[0].priceSet.shopMoney.amount,'0.00');
    assert.equal(order.transactions[0].amountSet.shopMoney.amount,(quote.total/100).toFixed(2));
    assert.equal(order.lineItems.length,1);assert.equal(order.lineItems[0].quantity,1);
    assert.equal(order.lineItems[0].variantId,'gid://shopify/ProductVariant/'+variant);
    assert.equal(order.lineItems[0].requiresShipping,true);assert.equal(order.lineItems[0].priceSet.shopMoney.amount,'39.00');
    assert.equal(options.inventoryBehaviour,'DECREMENT_OBEYING_POLICY');
    assert.equal(order.taxLines?.[0].priceSet.shopMoney.amount,tax?'3.12':undefined);
    const receipt=await app.summary(id,false);
    assert.equal(receipt.total,option==='trial'?9.99:97);
    assert.equal(receipt.history.length,1);assert.equal(receipt.history[0].product_id,GREENS);
    assert.equal(receipt.history[0].charged_cents,quote.total);
    assert.equal(receipt.monthly,option==='trial'?67:null);
    assert.equal(grants+checks,0);
    assert.equal((await db.query('SELECT stripe_subscription_id FROM gat_orders WHERE id=$1',[id])).rows[0].stripe_subscription_id,option==='trial'?'sub':null);
    env.GAT_GREENS_UPSELL='live:Rocktomic:ROC937';env.AAG_SHOPIFY_VARIANT_ID=variant;
  }
  const skip=await buyer();
  await skip.act('quote',selection);
  assert.equal((await skip.act('decline',selection)).step,5);
  assert.equal(invs.at(-1).status,'void');assert.equal((await app.summary(skip.id,false)).history.length,0);
  for(const reason of ['stock','supplier','mapping','rollback','legacy']){
    stock=reason==='stock'?0:5;
    env.AAG_SHOPIFY_VARIANT_ID=reason==='mapping'?'':variant;env.GAT_GREENS_UPSELL=reason==='rollback'?'off':reason==='supplier'?'live:Other:ROC937':'live:Rocktomic:ROC937';
    const b=await buyer('single',reason!=='legacy');
    assert.equal((await b.act('status')).offer.productId,APP);
    env.AAG_SHOPIFY_VARIANT_ID=variant;env.GAT_GREENS_UPSELL='live:Rocktomic:ROC937';
    await assert.rejects(b.act('accept-greens',selection),e=>e.status===409);
    if(reason!=='legacy')continue;
    await b.act('accept',{quantity:1});
    const i=invs.at(-1);assert.equal(i.total,6700);
    await db.query('UPDATE gat_offer_choices SET product_id=NULL, base_cents=NULL WHERE order_id=$1 AND step=4',[b.id]);
    delete i.metadata.product_id;delete i.metadata.base_cents;
    assert.equal((await b.act('status',{supportsGreens:true})).offer.productId,APP);
    Object.assign(i,{status:'paid',amount_paid:6700});await u.paid(i);await u.paid(i);
    const receipt=await app.summary(b.id,false);
    assert.equal(receipt.history[0].product_id,APP);assert.equal(receipt.history[0].charged_cents,6700);
    assert.equal(grants,1);assert.equal(orders.at(-1).order.lineItems[0].requiresShipping,false);
  }
  await db.end();
  console.log('PASS isolated Greens, trial/single, tax, shipping, authentication, retries, rollback, stale page, decline, legacy membership and receipt.');
}
module.exports=proof;
if(require.main===module)proof().catch(e=>{console.error(e);process.exitCode=1;});

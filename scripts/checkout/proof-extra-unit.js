// Offline by default. --stripe-test uses sandbox objects only, with a private
// metadata namespace, in-memory SQL and no network path to Shopify or email.
'use strict';
const assert = require('node:assert/strict');
const {newDb} = require('pg-mem');
const receipts = process.argv.includes('--receipts');
const real = process.argv.includes('--stripe-test');
const ID = 'extra-unit';
const accept = {amount:4700,quantity:1,total:4700};
const mock = () => {
  const invoices = new Map();
  return {
    paymentIntents:{retrieve:async()=>({status:'succeeded',customer:'cus_demo',payment_method:'pm_card'})},
    invoices:{
      create:async data=>{
        const id='in_'+invoices.size;
        const inv={...data,id,status:'draft',currency:'usd',livemode:false};
        invoices.set(id,inv); return inv;
      },
      finalizeInvoice:async id=>{
        const i=invoices.get(id);
        i.status='open'; i.payment_intent={customer:i.customer,amount:i.total,status:'requires_payment_method',client_secret:id+'_secret_x'};
        return i;
      },
      retrieve:async id=>invoices.get(id),
      voidInvoice:async id=>Object.assign(invoices.get(id),{status:'void'})
    },
    invoiceItems:{create:async({invoice,amount})=>Object.assign(invoices.get(invoice),{subtotal:amount,total:amount,amount_due:amount})}
  };
};
async function run(f,option,path) {
  const db = new (newDb().adapters.createPg().Pool)();
  const prefix=f.toUpperCase();
  const key = real ? require('../gat/env').env.GAT_STRIPE_SECRET_KEY : 'sk_test_fixture';
  assert.match(key,/^sk_test_/);
  const s=real?require('stripe')(key):mock();
  const captures=[],mails=[], created=[];
  const fetchImpl=async(url,opts)=>{
    const ok=data=>({ok:true,json:async()=>data});
    if(url.includes('oauth/access_token'))return ok({access_token:'test'});
    const b=JSON.parse(opts.body);
    if(url.includes('resend.com')){mails.push(b);return ok({});}
    assert.match(url,/^https:\/\/shop.invalid\//);
    if(b.query.includes('orders(first'))return ok({data:{orders:{nodes:[]}}});
    captures.push(b.variables);
    return ok({data:{orderCreate:{order:{id:'test',name:'#'+captures.length},userErrors:[]}}});
  };
  if(real){
    const create=s.customers.create.bind(s.customers);
    s.customers.create=async p=>{
      const cust=await create({...p,metadata:{funnel:'isolated-proof'}});
      assert.equal(cust.livemode,false);created.push(cust.id);return cust;
    };
    // Externally delivered events must never match a deployed checkout.
    for(const resource of [s.subscriptions,s.invoices]){
      const create=resource.create.bind(resource);
      resource.create=(p,...args)=>create({...p,metadata:{...p.metadata,funnel:'isolated-proof'}},...args);
    }
    const finalize=s.invoices.finalizeInvoice.bind(s.invoices);
    s.invoices.finalizeInvoice=async(...args)=>{
      const i=await finalize(...args);
      if(i.metadata[f+'_step']) i.metadata.funnel=f+'-upgrade';
      return i;
    };
    const retrieve=s.invoices.retrieve.bind(s.invoices);
    s.invoices.retrieve=async(...args)=>{
      const i=await retrieve(...args);
      if(i.metadata[f+'_step']) i.metadata.funnel=f+'-upgrade';
      return i;
    };
  }
  const env={GAT_SHOPIFY_SHOP:'shop.invalid',GAT_SHOPIFY_CLIENT_ID:'test',GAT_SHOPIFY_CLIENT_SECRET:'test',
    [prefix+'_STRIPE_SECRET_KEY']:key,[prefix+'_STRIPE_PUBLISHABLE_KEY']:'pk_test_fixture',
    [prefix+'_LINK_SECRET']:'isolated',RESEND_API_KEY:'test'};
  const create=require('../../'+f+'-checkout')['create'+(f==='gat'?'Gat':'Aag')+'Checkout'];
  const I=create({db,dbReady:Promise.resolve(),express:require('express'),rateLimit:require('express-rate-limit'),
    env,fetchImpl,stripeFactory:()=>s}).internals;
  try {
    let id,token,sub;
    if(real) {
      const base=await I.createOrder({option,firstName:'Test',lastName:'Buyer',phone:'5125550100',
        email:'delivered+private-proof@resend.dev',agree:true,shipping:{address1:'1 Main St',city:'Austin',state:'TX',zip:'78701'}},{});
      id=base.orderId;token=base.offerToken;
      const pi=await s.paymentIntents.confirm(base.clientSecret.split('_secret_')[0],{payment_method:'pm_card_visa'});
      assert.equal(pi.status,'succeeded');
      const summary=await I.summary(id,true);assert.equal(summary.status,'paid');assert.equal(captures.length,1);
      sub=(await s.subscriptions.list({customer:created[0]})).data[0];
      assert.equal(!!sub,option==='trial');
    } else {
      id=require('crypto').randomBytes(12).toString('hex');
      await I.summary(id,false).catch(e=>assert.equal(e.status,404));
      token=I.upgrades.session(id).offerToken;
      await db.query(`INSERT INTO ${f}_orders(id,mode,option,status,email,first_name,last_name,ship,paid_at,stripe_customer_id,
        stripe_payment_intent_id,stripe_subscription_id,amount_cents,addon_eligible) VALUES($1,'test',$2,'paid','test@example.invalid','Test','Buyer','{}',now(),'cus_demo','pi_demo',$3,$4,$5)`,
        [id,option,option==='trial'?'sub_demo':null,option==='trial'?999:9700,path!=='old']);
    }
    if (!real && (receipts || f==='aag')) {
      // A paid base order must have a completed charge before a receipt can be final.
      await db.query("UPDATE "+f+"_orders SET stripe_invoice_id=$1 WHERE id=$2",['in_base',id]);
      await db.query("INSERT INTO "+f+"_charges(stripe_invoice_id,order_id,kind,amount_cents,state,shopify_order_name) VALUES('in_base',$1,$2,$3,'done','#BASE')",
        [id,option==='trial'?'first':'single',option==='trial'?999:9700]);
    }
    const act=(step,action,extra={})=>I.upgrades.action(id,{step,token,action,supportsExtraUnit:path==='legacy'?false:path==='card'?true:4700,...extra});
    const status=()=>act(1,'status');
    const pay=async out=>{
      const pid=out.clientSecret.split('_secret_')[0];
      let inv;
      if(real){
        const pi=await s.paymentIntents.confirm(pid,{payment_method:out.method});
        assert.equal(pi.status,'succeeded');inv=await s.invoices.retrieve(pi.invoice);
      }else{
        inv=await s.invoices.retrieve(pid);
        Object.assign(inv,{status:'paid',amount_paid:inv.total});
      }
      return inv;
    };
    const target=f==='gat'?'aag':'gat';
    const request=(action='status',extra={})=>I.upgrades.action(id,{step:'receipt-unit',token,action,target,amount:4700,...extra});
    if(receipts){
      env[prefix+'_RECEIPT_ADDON']='test:'+target+':4700';
      await assert.rejects(request('accept',{token:'bad'}),e=>e.status===403);
      assert.equal((await request('accept')).status,'unavailable');
    }
    assert.equal((await act(ID,'accept',accept)).step,1);
    await assert.rejects(act(1,'status',{token:'bad'}),e=>e.status===403);
    if(path==='pack'){
      const pack=await act(1,'accept',{quantity:3,keepMonthly:true});
      assert.equal((await status()).step,1);
      await I.upgrades.paid(await pay(pack));
    }else{
      if(path==='failedPack'){
        await act(1,'accept',{quantity:6});assert.equal((await status()).step,1);
      }
      const first=await act(1,'decline');
      if(!['old','legacy','card'].includes(path)){
        assert.equal(first.step,ID);
        assert.equal((await act(1,'decline')).step,ID);
        assert.equal((await act(2,'accept',{quantity:1})).step,ID);
        assert.equal((await status()).addon.quote.total,4700);
        for(const bad of [{amount:3900,total:3900},{amount:1},{quantity:2},{total:1},{keepMonthly:false},{product:'other'}])
          await assert.rejects(act(ID,'accept',{...accept,...bad}),e=>e.status===400);
        if(path==='skip') await act(ID,'decline');
        else {
          const out=await act(ID,'accept',accept);
          if(real){
            const pid=out.clientSecret.split('_secret_')[0];
            await assert.rejects(s.paymentIntents.confirm(pid,{payment_method:'pm_card_chargeDeclined'}),e=>e.code==='card_declined');
          }else{
            const inv=await s.invoices.retrieve(out.clientSecret.split('_secret_')[0]);
            inv.payment_intent.status='processing';
            assert.equal((await act(ID,'decline')).processing,true);
            assert.equal((await act(ID,'accept',accept)).clientSecret,undefined);
            inv.payment_intent.status='requires_action';
          }
          assert.equal((await status()).step,ID);
          const retry=await act(ID,'accept',accept);assert.equal(out.clientSecret,retry.clientSecret);
          if(path==='void'){await act(ID,'decline');}
          else{
            const paid=await pay(retry);
            await assert.rejects(I.upgrades.paid({...paid,amount_paid:1}),/mismatch/);
            if(option==='trial')await I.upgrades.paid(paid);
            assert.equal((await status()).step,2);
            await I.upgrades.paid(paid);await I.upgrades.paid(paid);
            const order=captures.at(-1).order;
            assert.equal(order.lineItems.length,1);assert.equal(order.lineItems[0].quantity,1);
            assert.equal(order.lineItems[0].priceSet.shopMoney.amount,'47.00');
            assert.equal(order.lineItems[0].requiresShipping,false);
            assert.equal(order.shippingLines[0].priceSet.shopMoney.amount,'0.00');
            assert.equal(order.transactions[0].amountSet.shopMoney.amount,'47.00');
            assert.equal(order.test,true);
            if(f==='aag'){assert.match(mails.at(-1).html,/1 tub/);assert.doesNotMatch(mails.at(-1).html,/replaces your monthly/);}
          }
        }
      }
    }
    assert.equal((await status()).step,2);
    assert.equal((await act(ID,'accept',accept)).step,2);
    for(let step=2;step<=4;step++)assert.equal((await act(step,'decline')).step,step+1);
    assert.equal((await act(1,'decline')).step,5);
    const end=await I.summary(id,false), added=['paid','failedPack'].includes(path);
    assert.equal(captures.length,Number(real)+Number(added||path==='pack'));
    if(f==='aag'){
      assert.equal(mails.filter(m=>m.subject.includes('Added to your order: All American Greens (')).length,Number(added));
      assert.equal(end.offers.filter(x=>x.step===ID).length,Number(added));
      assert.equal(end.chargedTodayCents,(option==='trial'?999:9700)+(added?4700:path==='pack'?17700:0));
    }else assert.equal(end.addon?.chargedCents,added?4700:undefined);
    if(receipts){
      const base=option==='trial'?999:9700;
      if(!real){
        s.paymentIntents.retrieve=async()=>({status:'succeeded',customer:'cus_demo',payment_method:'pm_card',
          currency:'usd',livemode:false,invoice:'in_base',amount_received:base});
      }
      const flag=prefix+'_RECEIPT_ADDON', saved=env[flag];
      delete env[flag];
      assert.equal((await request('accept')).status,'unavailable');
      env[flag]=saved;
      for(const bad of [{amount:3900},{amount:1},{target:f},{quantity:2},{method:'pm_other'}])
        await assert.rejects(request('accept',bad),e=>e.status===400);
      if(!real && f==='gat'){
        await db.query("UPDATE gat_offer_choices SET state='done',product_id='all-american-greens',charged_cents=3900 WHERE step=4");
        assert.equal((await request()).status,'unavailable');
        await db.query("UPDATE gat_offer_choices SET state='declined',product_id=null,charged_cents=null WHERE step=4");
      }
      assert.equal((await request()).status,'ready');
      const n=captures.length, out=await request('accept');
      assert.ok(out.clientSecret && out.method);
      const pid=out.clientSecret.split('_secret_')[0];
      if(real){
        await assert.rejects(s.paymentIntents.confirm(pid,{payment_method:'pm_card_chargeDeclined'}),e=>e.code==='card_declined');
      }else{
        const inv=await s.invoices.retrieve(pid);
        inv.payment_intent.status='processing';
        assert.equal((await request('accept')).status,'processing');
        inv.payment_intent.status='requires_payment_method';
      }
      assert.equal(captures.length,n);
      assert.equal((await request('accept')).clientSecret,out.clientSecret);
      assert.equal((await request()).clientSecret,undefined);
      const inv=await pay(out);
      await assert.rejects(I.upgrades.paid({...inv,amount_paid:1}),/mismatch/);
      if(option==='trial')await I.processPaidInvoice(inv);
      const result=await request();
      assert.equal(result.status,'paid');assert.equal(result.target,target);
      assert.equal(result.previousCents,base+(added?4700:path==='pack'?17700:0));
      assert.equal(result.amountCents,4700);assert.notEqual(result.orderName,result.originalOrderName);
      await I.processPaidInvoice(inv);await I.processPaidInvoice(inv);
      assert.deepEqual(await request('accept'),result);
      assert.deepEqual((await I.summary(id,false)).receiptUnit,result);
      assert.equal(captures.length,n+1);
      const item=captures.at(-1).order;
      assert.equal(item.lineItems.length,1);assert.equal(item.lineItems[0].priceSet.shopMoney.amount,'47.00');
      assert.equal(item.lineItems[0].requiresShipping,false);
      assert.equal(item.lineItems[0].title.startsWith(target==='gat'?'Great Again T':'All American Greens'),true);
      assert.equal(item.customAttributes.find(a=>a.key==='Original Shopify order').value,result.originalOrderName);
      assert.equal(item.shippingLines[0].priceSet.shopMoney.amount,'0.00');
      if(real)assert.deepEqual(item.shippingAddress,captures[0].order.shippingAddress);
      assert.equal(item.test,true);
    }
    if(sub){
      const after=await s.subscriptions.retrieve(sub.id);
      assert.equal(after.status,sub.status);assert.equal(after.trial_end,sub.trial_end);
      assert.equal(after.current_period_end,sub.current_period_end);
    }
    await db.query("UPDATE "+f+"_orders SET paid_at='2020-01-01' WHERE id=$1",[id]);
    await assert.rejects(status(),e=>e.status===410);
    console.log('PASS',real?'Stripe sandbox':'isolated',f,option,path,captures.length,'captured orders');
  } finally {
    for(const customer of created){
      const list=await s.invoices.list({customer,status:'open'});
      for(const i of list.data)await s.invoices.voidInvoice(i.id);
      assert.ok((await s.customers.del(customer)).deleted);
    }
    await db.end();
  }
}
(async()=>{
  for(const f of ['gat','aag'])for(const option of ['trial','single'])
    for(const path of receipts?(real?['skip']:['skip','paid','pack']):real?['paid','pack','skip']:['paid','skip','pack','failedPack','void','legacy','card','old'])
      await run(f,option,path);
})().catch(e=>{console.error(e.message,e.stack?.split('\n').slice(1,5));process.exitCode=1;});

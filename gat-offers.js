// Fixed totals and physical units from the final filmed offers. Amounts are in cents.
'use strict';
const fourth = require('./gat-greens');
const extra = require('./single-addon');
const linked = require('./receipt-addon');
const crypto = require('crypto');
const offers = {
  1: { title: 'Great Again T prepaid pack', packages: {3:17700, 6:19900, 9:29900}, variants: ['68049477796162'] },
  2: { title: 'Eternal Burn AM + PM', packages: {1:9700, 3:14700, 6:24700}, variants: ['68049478943042','68049478582594'] },
  3: { title: 'Electro Creatine', packages: {1:4700, 3:9900, 6:17700}, variants: ['68049214570818'] },
  4: { title: 'Abs By AI lifetime access', packages: {1:6700}, variants: [] }
};
const schema = linked.schema('gat') + ';' + extra.schema('gat') + ';' + `CREATE TABLE IF NOT EXISTS gat_offer_choices (
  order_id TEXT NOT NULL REFERENCES gat_orders(id), step INTEGER NOT NULL, quantity INTEGER NOT NULL,
  keep_monthly BOOLEAN NOT NULL, state TEXT NOT NULL, invoice_id TEXT UNIQUE, shop_order TEXT,
  PRIMARY KEY(order_id,step))` + ';' + fourth.schema;

function itemsFor(step, quantity, test) {
  const offer = offers[step], amount = offer.packages[quantity];
  if (!amount) throw new Error('Unknown pack');
  const bundles = {
    1: {3:['68049481564482'],6:['68049481957698'],9:['68049481957698','68049481564482']},
    2: {1:offer.variants,3:['68049484251458','68049483235650'],6:['68049484579138','68049483596098']},
    3: {1:offer.variants,3:['68049215717698'],6:['68049216438594']},
    4: {1:[null]}
  };
  const pack=bundles[step][quantity];
  // A nine-bottle upgrade ships one six-pack and one three-pack. Allocate cents
  // by bottles so a partial return values each line in proportion to its contents.
  const amounts=step===1 && quantity===9 ? [Math.round(amount*2/3),amount-Math.round(amount*2/3)] :
    pack.map((_,index)=>Math.floor(amount/pack.length)+(index<amount%pack.length?1:0));
  const lines=pack.map((id,index)=>({
    ...(id && !test ? {variantId:'gid://shopify/ProductVariant/'+id} :
      {title:offer.title+(test?' (TEST, do not ship)':''),requiresShipping:false}),
    quantity:1,priceSet:{shopMoney:{amount:(amounts[index]/100).toFixed(2),currencyCode:'USD'}}
  }));
  return lines;
}

function createOffers({db, shopify, stripe, env, mode, key, ready, makeOrder, grant, eligible, testTax = false, GatError}) {
  // No supplied order number, emailed account link, or Stripe publishable key authorizes a charge.
  const token = id => crypto.createHmac('sha256',key).update('gat-checkout-offers:' + id).digest('hex');
  const enabled = () => Boolean(key && (mode === 'test' || (mode === 'live' && env.GAT_UPSELLS_OPEN === '1')));
  const session = id => enabled() ? {offerToken:token(id)} : {};
  const receiptUnit = linked.createReceiptUnit({f:'gat',db,mode,env,stripe,shopify,makeOrder,OrderError:GatError});
  const addon = extra.createAddon({f:'gat',db,mode,env,stripe,makeOrder,testTax,OrderError:GatError});
  const greens=fourth.createGreens({db,env,mode,shopify,stripe,makeOrder,GatError});
  const choices=async (c,id)=>(await c.query(`SELECT step,state,quantity,keep_monthly,product_id,base_cents,
    sales_tax_cents,charged_cents FROM gat_offer_choices WHERE order_id=$1 ORDER BY step`,[id])).rows;
  function history(rows) {
    return rows.filter(r=>r.state==='done').map(r=>r.step===4 ? {...r,
      product_id:r.product_id || fourth.APP, base_cents:r.base_cents ?? 6700,
      charged_cents:r.charged_cents ?? 6700, sales_tax_cents:r.sales_tax_cents ?? 0} : r);
  }
  const receipt=async id=>history(await choices(db,id));
  const progress = async (c,order,modern=false) => {
    const rows=await choices(c,order.id);
    const step = [1,2,3,4].find(n=>!rows.some(r=>r.step===n && ['done','declined'].includes(r.state))) || 5;
    const state={step,mode,monthly:order.option==='trial',history:history(rows)};
    let row=rows.find(r=>r.step===4);
    if(step===4 && !row){
      const physical=modern && await greens.available(order);
      row={product_id:physical?fourth.GREENS:fourth.APP,base_cents:physical?fourth.base:6700};
      await c.query(`INSERT INTO gat_offer_choices(order_id,step,quantity,keep_monthly,state,product_id,base_cents,variant_id)
        VALUES($1,4,1,false,'presented',$2,$3,$4)`,[order.id,row.product_id,row.base_cents,physical?fourth.variant:null]);
    }
    if(row?.product_id===fourth.GREENS && !modern)
      throw new GatError(409,'Please refresh to load your current order.');
    if(step===4) state.offer={productId:row.product_id || fourth.APP,amount:row.base_cents ?? 6700};
    return addon.describe(c,order,state);
  };
  async function locked(id, fn) {
    await ready();
    const c = await db.connect();
    try {
      await c.query('BEGIN');
      const {rows} = await c.query('SELECT * FROM gat_orders WHERE id=$1 AND mode=$2 FOR UPDATE',[id,mode]);
      if (!rows[0]) throw new GatError(404,'Order unavailable.');
      const result = await fn(c,rows[0]);
      await c.query('COMMIT');
      return result;
    } catch (e) { await c.query('ROLLBACK'); throw e; } finally { c.release(); }
  }
  async function settle(c,order,row,invoice) {
    if (row.product_id===fourth.GREENS) return greens.settle(c,order,row,invoice);
    if (row.step===4 && ((row.product_id && row.product_id!==fourth.APP) || (row.base_cents ?? 6700)!==6700 ||
        (invoice.metadata?.product_id && invoice.metadata.product_id!==fourth.APP))) throw new Error('Membership invoice mismatch');
    const offer = offers[row.step], amount = offer.packages[row.quantity];
    if (invoice.status !== 'paid' || invoice.amount_paid !== amount || invoice.currency !== 'usd' ||
        invoice.customer !== order.stripe_customer_id || invoice.id !== row.invoice_id) throw new Error('Paid upgrade does not match order');
    const s = stripe();
    if (row.step===1 && order.stripe_subscription_id && !row.keep_monthly) {
      const sub=await s.subscriptions.retrieve(order.stripe_subscription_id);
      if (sub.status!=='canceled') await s.subscriptions.cancel(sub.id,{invoice_now:false,prorate:false});
    }
    if (row.step===4 && mode==='live') await grant(order.email);
    const shop = await makeOrder(order,'upgrade',invoice,{title:offer.title,lines:itemsFor(row.step,row.quantity,mode!=='live')});
    await c.query("UPDATE gat_offer_choices SET state='done',shop_order=$3,charged_cents=$4,sales_tax_cents=0 WHERE order_id=$1 AND step=$2",[order.id,row.step,shop.name,invoice.amount_paid]);
    return shop.name;
  }
  async function paid(invoice) {
    const {gat_order:id,gat_step:step} = invoice.metadata || {};
    if (id && step === linked.ID) return locked(id,(c,o)=>receiptUnit.settle(c,o,invoice));
    if (id && step === extra.ID) return locked(id,(c,o)=>addon.settle(c,o,invoice));
    if (!id || !offers[step]) throw new Error('Invalid upgrade invoice');
    return locked(id,async(c,order)=>{
      const {rows}=await c.query('SELECT * FROM gat_offer_choices WHERE order_id=$1 AND step=$2',[id,step]);
      const choice=rows[0];
      if (!choice || choice.invoice_id!==invoice.id) throw new Error('Waiting for upgrade checkout record');
      if (choice.state==='done') return;
      await settle(c,order,choice,invoice);
    });
  }
  async function action(id,body) {
    if (!enabled()) throw new GatError(503,'Additional offers are unavailable.');
    if (!/^[a-f0-9]{24}$/.test(id) || typeof body.token!=='string' || !/^[a-f0-9]{64}$/.test(body.token) ||
      !crypto.timingSafeEqual(Buffer.from(body.token),Buffer.from(token(id)))) throw new GatError(403,'Please return to your order confirmation.');
    return locked(id,async(c,o)=>{
      if (o.status!=='paid') throw new GatError(409,'Your original payment is still being confirmed.');
      if (!o.paid_at || Date.now()-new Date(o.paid_at).getTime()>60*60*1000) throw new GatError(410,'Your upgrade session has ended.');
      if (body.step === linked.ID) return receiptUnit.handle(c,o,body);
      const next=(client,order)=>progress(client,order,body.supportsGreens===true);
      const state=await next(c,o), step=state.step;
      if (step === extra.ID) return addon.handle(c,o,state,body,next);
      if (step===5 || (body.action!=='status' && body.step!==step)) return state;
      if (step!==4 && body.action==='status') return state;
      const row=(await c.query('SELECT * FROM gat_offer_choices WHERE order_id=$1 AND step=$2',[id,step])).rows[0];
      if(step===4){
        if(state.offer.productId===fourth.GREENS) return greens.handle(c,o,row,body,state,next);
        if(body.action==='status') return state;
        // Only pre-migration app pages may omit both fields.
        if ((body.supportsGreens || body.productId!=null || body.amount!=null) &&
            (body.productId!==fourth.APP || body.amount!==6700)) throw new GatError(409,'Offer changed. Refresh your order.');
      }
      if (!['accept','decline'].includes(body.action)) throw new GatError(400,'Choose an offer or continue.');
      const s=stripe();
      let inv = row?.invoice_id ? await s.invoices.retrieve(row.invoice_id,{expand:['payment_intent']}) : null;
      if (inv?.status==='paid') {
        await settle(c,o,row,inv);
        return next(c,o);
      }
      if (body.action === 'decline') {
        if (inv && inv.status !== 'void') {
          if (['processing','succeeded','requires_capture'].includes(inv.payment_intent?.status))
            return {...state,processing:true};
          await s.invoices.voidInvoice(inv.id);
        }
        await c.query(`INSERT INTO gat_offer_choices(order_id,step,quantity,keep_monthly,state) VALUES($1,$2,0,false,'declined')
          ON CONFLICT (order_id,step) DO UPDATE SET state='declined'`,[id,step]);
        if (step === 1) await addon.begin(c,o,body);
        return next(c,o);
      }
      const quantity=body.quantity, amount=offers[step].packages[quantity];
      if (!Number.isInteger(quantity) || !amount) throw new GatError(400,'Select a valid package.');
      const keep=step===1 && o.option==='trial' && body.keepMonthly===true;
      if (row && (row.quantity!==quantity || row.keep_monthly!==keep)) throw new GatError(409,'An upgrade is already pending for this offer. Retry the original choice or decline it.');
      if (step===4 && mode==='live' && !(await eligible(o.email))) throw new GatError(409,'This email already has an active membership. Continue without this offer.');
      const original=await s.paymentIntents.retrieve(o.stripe_payment_intent_id);
      if (original.status!=='succeeded' || original.customer!==o.stripe_customer_id || !original.payment_method) throw new GatError(409,'Your payment method is unavailable.');
      if (!inv) {
        const idem='gat-upgrade-'+id+'-'+step;
        const md={funnel:'gat-upgrade',gat_order:id,gat_step:String(step),
          ...(step===4?{product_id:fourth.APP,base_cents:String(amount)}:{})};
        inv=await s.invoices.create({customer:o.stripe_customer_id,collection_method:'charge_automatically',auto_advance:false,
          pending_invoice_items_behavior:'exclude',default_payment_method:original.payment_method,statement_descriptor:'SIXPACKABS.COM',metadata:md},
          {idempotencyKey:idem+'-draft'});
        await s.invoiceItems.create({customer:o.stripe_customer_id,invoice:inv.id,currency:'usd',amount,description:offers[step].title+' × '+quantity},
          {idempotencyKey:idem+'-item'});
        inv=await s.invoices.finalizeInvoice(inv.id,{auto_advance:false,expand:['payment_intent']},{idempotencyKey:idem+'-final'});
        if (inv.amount_due!==amount || !inv.payment_intent?.client_secret) throw new Error('Unexpected upgrade invoice');
        if(step===4) await c.query("UPDATE gat_offer_choices SET state='open',invoice_id=$2 WHERE order_id=$1 AND step=4",[id,inv.id]);
        else await c.query("INSERT INTO gat_offer_choices(order_id,step,quantity,keep_monthly,state,invoice_id) VALUES($1,$2,$3,$4,'open',$5)",[id,step,quantity,keep,inv.id]);
      }
      return {...state,clientSecret:inv.payment_intent.client_secret,method:original.payment_method};
    });
  }
  return {session,action,paid,addon,enabled,receipt,receiptUnit};
}
module.exports={createOffers,offers,itemsFor,schema};

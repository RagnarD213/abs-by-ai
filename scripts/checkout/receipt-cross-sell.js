// The original order's session authorizes one optional receipt purchase.
// Never send that session to the opposite funnel, or accept a receipt URL alone.
function receiptCrossSell(source, track) {
  const target = source === 'gat' ? 'aag' : 'gat';
  const image = target === 'gat' ? 'gat-bottle-transparent.png' : 'aag-web-front.png';
  const script = document.currentScript?.src;
  const imageUrl = new URL(image,script?.includes('/assets/') ? script : location.origin+'/cdn/shop/t/3/assets/').href;
  const prefix = source === 'gat' ? '/api/gat' : '';
  function read(key) { try { return sessionStorage.getItem(key); } catch { return null; } }
  function save(key) { try { sessionStorage.setItem(key,'1'); } catch {} }
  let revision=0, confirmed, stripe;
  function clear() {
    revision++;
    document.getElementById('receipt-cross-sell')?.remove();
  }
  async function processor(api,mode) {
    const config = await api(prefix+'/config');
    if (!config.open || !config.upsells || config.mode!==mode ||
        !config.publishableKey?.startsWith('pk_'+mode+'_')) throw new Error('Payment unavailable');
    if (!window.Stripe) await new Promise((resolve,reject)=>{
      const tag=document.createElement('script');
      tag.src='https://js.stripe.com/v3/';
      tag.onload=resolve; tag.onerror=reject;
      document.head.append(tag);
    });
    return window.Stripe(config.publishableKey);
  }
  async function display({id,order,api}) {
    clear();
    const current=revision;
    const done=document.getElementById('ty-done');
    const anchor=done?.querySelector(source==='gat'?'.sum.single-only':'.receipt-sheet');
    if (!anchor || done.hidden) return;
    const token=read(source+'-upgrades-'+id);
    const request=action=>api(prefix+'/order/'+encodeURIComponent(id)+'/offers',
      {step:'receipt-unit',action,token,target,amount:4700});
    const bought='sixpack-receipt-bought-'+target;
    if (!order.receiptUnit && !token) return;
    const state=order.receiptUnit || await request('status');
    if (state.status!=='paid' && read(bought)) return;
    if (state.target!==target || state.amountCents!==4700 ||
        !(state.status==='paid' || (state.status==='ready' && state.mode===order.mode))) return;
    function capture(action) {
      const event='receipt_cross_sell_'+action+(order.mode==='live'?'':'_test');
      const key=event+'-'+source+'-'+id;
      if (action!=='click' && read(key)) return;
      if (action!=='click') save(key);
      try { track(event,{direction:source+'_to_'+target,source_product:source,target_product:target,
        option:order.option,...(action==='paid'?{$insert_id:key,currency:'USD',value:47}:{})}); } catch {}
    }
    function update(result) {
      if (result?.status!=='paid' || result.target!==target || result.amountCents!==4700) return result;
      order.receiptUnit=result;
      save(bought);
      if (token) capture('paid');
      if (token && order.mode === 'live') {
        if (source === 'aag' && window.__aag && window.__aag.fireAdsBatch && CFG.ads && CFG.ads.labels && CFG.ads.labels.receipt) {
          window.__aag.fireAdsBatch([{ key: 'aag-ads-receipt-' + id, label: CFG.ads.labels.receipt, value: result.amountCents / 100, transactionId: id + '-receipt' }]);
        } else if (source === 'gat' && window.gatFireAdsBatch && CFG.ads && CFG.ads.labels && CFG.ads.labels.receipt) {
          window.gatFireAdsBatch([{ key: 'gat-ads-receipt-' + id, label: CFG.ads.labels.receipt, value: result.amountCents / 100, transactionId: id + '-receipt' }]);
        }
      }
      const total='$'+((result.previousCents+4700)/100).toFixed(2);
      if (source==='aag') {
        const charged=document.getElementById('ty-charged-today');
        if (charged) charged.textContent=total;
        const link=document.querySelector('.receipt-info-card p a');
        if (link?.textContent.startsWith('Charged today:')) link.textContent='Charged today: '+total;
        const offers=document.getElementById('ty-added-offers');
        if (offers && !offers.querySelector('[data-linked-order]')) {
          offers.querySelector('.r-none')?.remove();
          const line=document.createElement('p'); line.dataset.linkedOrder='';
          line.textContent='Great Again T · '+result.orderName+' · $47.00';
          offers.append(line);
        }
      } else {
        const host=document.querySelector('[data-gat-upgrades]');
        for (const node of host?.querySelectorAll('p') || [])
          if (node.textContent==='No upgrades added.') node.remove();
        const row=done.querySelector('.sum.'+(order.option==='trial'?'trial-only':'single-only')+' .tot');
        if (row && !row.parentNode.querySelector('[data-linked-order]')) {
          const line=document.createElement('tr'); line.dataset.linkedOrder='';
          line.insertCell().textContent='All American Greens · '+result.orderName;
          line.insertCell().textContent='$47.00';
          const before=Number(row.cells[1].textContent.replace(/[$,]/g,''));
          const other=result.previousCents-Math.round(before*100);
          if (other>0) {
            const extra=document.createElement('tr');
            extra.insertCell().textContent='Other offers';
            extra.insertCell().textContent='$'+(other/100).toFixed(2);
            row.before(extra);
          }
          row.cells[1].textContent=total;
          row.before(line);
        }
      }
      return result;
    }
    async function status() {
      const result=await request('status');
      return update(result);
    }
    async function purchase() {
      if (current!==revision || done.hidden || !token) return {status:'unavailable'};
      capture('click');
      try {
        stripe ||= await processor(api,order.mode);
        const result=await request('accept');
        if (result.status!=='ready') return update(result);
        if (current!==revision || result.target!==target || result.amountCents!==4700 ||
            result.mode!==order.mode || !result.clientSecret || !result.method) return {status:'unavailable'};
        const response=await stripe.confirmCardPayment(result.clientSecret,{payment_method:result.method});
        const check=await status();
        if (response.error && check.status==='ready') return {status:'declined'};
        return check;
      } catch (e) {
        if ([403,404,410].includes(e.status)) return {status:'unavailable'};
        throw e;
      }
    }
    if (state.status!=='paid') {
      const preflight=new Image();
      preflight.referrerPolicy='no-referrer';
      preflight.src=imageUrl;
      await preflight.decode();
    }
    if (current!==revision || done.hidden) return;
    const panel=receiptAddOn({target,imageUrl,onPurchase:purchase,onStatus:status,
      paid:state.status==='paid'?update(state):null});
    if (!panel) return;
    panel.id='receipt-cross-sell';
    anchor.after(panel);
    if (state.status==='ready') capture('impression');
  }
  async function receipt(id,order,api) {
    clear();
    confirmed=null;
    if (!id || order.status!=='paid' || !['test','live'].includes(order.mode)) return;
    save('sixpack-receipt-bought-'+source);
    confirmed={id,order,api};
    if (source==='aag') await display(confirmed);
  }
  if (source==='gat') document.addEventListener('gat:offers-complete',event=>{
    if (confirmed && confirmed.id===event.detail.order) display(confirmed).catch(()=>{});
  });
  window.addEventListener('pagehide',clear);
  window.addEventListener('pageshow',event=>{
    if (event.persisted && confirmed && source==='aag') display(confirmed).catch(()=>{});
  });
  return {receipt};
}

// Injected by both builders. Keep the versioned checkout photos available
// even when Shopify serves preview scripts from a different asset directory.
function extraUnitUI({f, id, preview, request, getStripe, advance}) {
  const copy = /*EXTRA_COPY*/{};
  const gat = f === 'gat', decision = 'extra-unit';
  const filename = gat ? 'gat-bottle-transparent.png' : 'aag-web-front.png';
  const checkoutPhoto = gat
    ? 'https://shop.sixpackabs.com/cdn/shop/t/3/assets/gat-bottle-transparent.png?v=147164579662772497581796065913'
    : 'https://shop.sixpackabs.com/cdn/shop/t/3/assets/aag-web-front.png?v=40095053112324693131796865870';
  const localPhoto = new URL(filename,document.currentScript.src).href;
  const photo = document.querySelector('img[src*="'+filename+'"]')?.src ||
    (/^(localhost|127\.0\.0\.1)$/.test(location.hostname) ? localPhoto : checkoutPhoto);
  const format = n => '$' + (n/100).toFixed(2);
  let active, timer;
  function track(state) {
    const item = state.addon;
    if (!item || preview || !id) return;
    const type = item.state==='done' ? 'paid' : item.state==='declined' ? 'declined' : 'view';
    const event = f+'_downsell_'+type+(state.mode==='test'?'_test':'');
    const key = event+'-'+id;
    try {
      if (localStorage.getItem(key) || !window.posthog?.capture) return;
      const props = {order_id:id, quantity:1, currency:'USD', $insert_id:key};
      // Greens reports the complete order at the receipt. GAT already
      // reported the base purchase, so only its additional revenue goes here.
      if (type==='paid') {
        props.charged_cents = item.chargedCents;
        if (gat) props.value = item.chargedCents/100;
      }
      window.posthog.capture(event,props);
      localStorage.setItem(key,'1');
    } catch {}
  }
  function render(host,state) {
    clearTimeout(timer);
    const item=state.addon, q=item.quote;
    const card=document.createElement('section');
    active=card;
    card.dataset.extraUnit=f;
    card.style.cssText='box-sizing:border-box;text-align:center;max-width:460px;margin:18px auto 30px;padding:20px;border:1px solid #cedbd1;background:#fff;border-radius:16px;color:#163625;box-shadow:0 8px 26px #173e2410';
    function add(tag,text,css,cls) {
      const node=document.createElement(tag);
      if (text) node.textContent=text;
      if (cls) node.className=cls;
      node.style.cssText=css;
      card.append(node);
      return node;
    }
    if (preview) add('p','Store preview · No charges or shipments','margin:0 0 12px;font-size:14px');
    const title=add('h1',copy.title,'font:800 clamp(24px,5vw,30px)/1.12 Archivo,Arial,sans-serif;letter-spacing:-.02em;margin:0 auto 14px;max-width:360px;color:inherit;outline:none;text-wrap:balance');
    title.tabIndex=-1;
    title.textContent=copy.title.replace(' of ', ' of\n');
    title.style.whiteSpace='pre-line';
    const img=add('img',null,'width:100%;height:clamp(104px,20vh,166px);object-fit:contain;display:block;margin:0 auto');
    img.onerror=()=>{img.onerror=null;img.src=photo===checkoutPhoto?localPhoto:checkoutPhoto;};
    img.src=photo;img.alt='';
    add('p',copy.detail,'margin:14px auto;max-width:340px;font:500 16px/1.4 Archivo,Arial,sans-serif;color:#31493d');
    if(q?.tax) add('p','Subtotal '+format(q.base)+' · Sales tax '+format(q.tax),'font-size:15px;margin:12px 0');
    const pay=add('button',q?copy.accept.replace('{total}',format(q.total)):'Checking total…','width:100%;min-height:54px;font-size:17px',gat?'gu-buy':'upgrade-cta-btn');
    const skip=add('button',copy.decline,'min-height:48px;margin:8px auto 0;color:#30553e;font-size:15px',gat?'gu-skip':'quiet-skip-btn');
    pay.type=skip.type='button';
    const message=add('div','','color:#8a2a1e;font-size:15px;line-height:1.4');
    message.setAttribute('role','status');
    host.replaceChildren(card);
    host.hidden=false;
    title.focus({preventScroll:true});
    window.scrollTo({top:0,behavior:'instant'});
    track(state);
    let working=false;
    async function act(action) {
      if(working || active!==card) return;
      working=true;
      pay.disabled=skip.disabled=true;
      message.textContent='';
      try {
        if(preview) return advance({step:2,addon:{...item,state:action==='accept'?'done':'declined',chargedCents:action==='accept'?3900:null}});
        const payload={step:decision};
        if(action==='accept') Object.assign(payload,{quantity:1,amount:3900,total:q.total});
        let data=await request(action,payload);
        let failure;
        let confirmed=false;
        if(data.clientSecret){
          const st=await getStripe();
          const result=await st.confirmCardPayment(data.clientSecret,{payment_method:data.method});
          failure=result.error?.message;
          confirmed=!result.error;
          data=await request('status',{step:decision});
        }
        if(active!==card)return;
        if(data.step!==decision) {track(data);return advance(data);}
        if(data.processing || confirmed){
          message.textContent='Checking your payment…';
          timer=setTimeout(()=>act('status'),2500);
          return;
        }
        if(!q && data.addon.quote)return render(host,data);
        message.textContent=failure || '';
        pay.disabled=!data.addon.quote;
        skip.disabled=false;
      } catch(e) {
        message.textContent=e.message || 'We could not confirm your selection. Try again.';
        // Each retry checks the same invoice under the order lock first.
        pay.disabled=false;
        skip.disabled=false;
      } finally { working=false; }
    }
    pay.onclick=()=>act(q?'accept':'quote');
    skip.onclick=()=>act('decline');
    if(state.processing || !q) act(state.processing?'status':'quote');
  }
  const sample=()=>({step:decision,addon:{id:decision,state:'pending',quote:{base:3900,tax:0,total:3900}}});
  return {render,sample,track,copy};
}

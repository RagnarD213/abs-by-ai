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
    const base=item.base ?? q?.base ?? 4700;
    // Preserve the price shown on an existing order, including tax retries.
    const content = base===3900
      ? JSON.parse(JSON.stringify(copy).replaceAll('$47','$39').replaceAll('$50','$58'))
      : copy;
    const card=document.createElement('section');
    active=card;
    card.dataset.extraUnit=f;
    const style=document.createElement('style');
    style.textContent=".gu:has(>[data-extra-unit]),#upsell-root:has(>[data-extra-unit]){max-width:none;padding:0!important;margin:0;width:100%}\n[data-extra-unit]{--ink:#142820;--deep:#0a3827;--accent:#196544;--paper:#faf7ed;--gold:#ffda74;--line:#dac99f;color:var(--ink);font:400 18px/1.53 Archivo,Arial,sans-serif;letter-spacing:-.012em;text-align:left;background:white;padding:0 0 36px}\n[data-extra-unit=gat]{--ink:#1b2623;--deep:#182a25;--accent:#1d5643;--paper:#fbf8f1;--gold:#ffd256}\n[data-extra-unit] *{box-sizing:border-box}\n[data-extra-unit] :is(p,h1,h2){margin:0;padding:0;letter-spacing:inherit;color:inherit;font:inherit}\n[data-extra-unit] strong{color:var(--deep);font-weight:780}\n[data-extra-unit] :is(.single-title,.single-close):focus{outline:0}\n[data-extra-unit] .single-intro{text-align:center;padding:24px 16px 0;background:linear-gradient(var(--paper) 0 calc(100% - 80px),white 0)}\n[data-extra-unit] .single-kicker{display:flex;align-items:center;justify-content:center;gap:9px;font-size:clamp(12px,3.3vw,16px);color:#962c24;text-transform:uppercase;letter-spacing:.075em;line-height:1.3;font-weight:850;text-wrap:balance}\n.single-kicker:before,.single-kicker:after{content:'';width:30px;background:#c89d4a;height:1.5px;flex:none}\n[data-extra-unit] .single-title{margin:12px auto;max-width:850px;font-size:clamp(32px,8.55vw,57px);font-weight:890;line-height:1.06;letter-spacing:-.04em;text-wrap:balance}\n[data-extra-unit] .single-title strong{background:linear-gradient(transparent 76%,var(--gold) 76% 94%,transparent 94%);font-weight:inherit;box-decoration-break:clone;-webkit-box-decoration-break:clone}\n[data-extra-unit] .single-deck,[data-extra-unit] .single-pitch{font-size:18px;line-height:1.38;max-width:625px;margin:0 auto;text-wrap:pretty}\n[data-extra-unit] .single-jump{display:block;max-width:660px;margin:21px auto 0;text-decoration:none;color:inherit;border-radius:14px}\n.single-row{display:flex;position:relative;justify-content:center;align-items:center;gap:clamp(10px,4vw,35px);padding:14px 12px;text-align:left;border-radius:14px;min-height:164px;background:radial-gradient(ellipse at 17% 68%,#fff3ab30,transparent 53%),linear-gradient(113deg,var(--deep),#091c15);color:white;box-shadow:0 6px 14px #0621191a;isolation:isolate}\n.single-row:before{content:'';position:absolute;inset:5px;pointer-events:none;border:1px solid #e5c47066;border-radius:10px}\n.single-row .single-unit{width:34%;height:158px;object-fit:contain;filter:drop-shadow(0 7px 6px #0005);margin:-7px 0;flex:none}\n.single-pricing{position:relative;max-width:56%}\n.single-name{font-size:clamp(17px,4.8vw,25px);font-weight:780;line-height:1.13;text-wrap:balance;letter-spacing:-.02em}\n.single-regular{margin:12px 0 1px;font-size:14px;color:#f3efdf;line-height:1.2}\n.single-was{font-weight:750;text-decoration-thickness:2px}\n.single-now{display:flex;align-items:center;gap:10px;flex-wrap:wrap}\n.single-price{font-size:clamp(40px,11vw,58px);letter-spacing:-.05em;font-weight:900;line-height:1.04;color:var(--gold)}\n.single-save{display:inline-block;background:var(--gold);color:#17261f;font-size:clamp(13px,3.5vw,17px);font-weight:800;padding:4px 7px;border-radius:4px;line-height:1.25}\n.single-story{max-width:700px;margin:0 auto;padding:28px 22px}\n.single-portrait{display:block;float:left;width:58px;height:58px;object-fit:cover;object-position:center 30%;border-radius:50%;margin:0 15px 4px 0;box-shadow:0 0 0 2px #e1bf78}\n.single-lead .single-line:first-of-type{font-weight:750;min-height:58px;display:flex;align-items:center;line-height:1.3;font-size:20px}\n[data-extra-unit] .single-line+.single-line{margin-top:14px}\n.single-section{margin-top:26px}\n[data-extra-unit] .single-sub,[data-extra-unit] .single-close{font-size:clamp(25px,6.7vw,34px);line-height:1.12;color:var(--deep);font-weight:850;margin-bottom:14px;letter-spacing:-.032em;text-wrap:pretty}\n.single-sub:before{content:'';display:block;width:50px;height:4px;background:#c69d46;margin-bottom:12px}\n.single-offer{background:var(--paper);max-width:660px;margin:0 auto;text-align:center;padding:25px 16px 12px;border-block:1px solid var(--line);scroll-margin-top:80px}\n[data-extra-unit] .single-close{text-wrap:balance}\n.single-offer .single-row{margin:18px auto}\n[data-extra-unit] .single-detail,[data-extra-unit] .single-tax{font-size:15px;line-height:1.42;color:#34463d;margin:8px auto 16px;max-width:480px;text-wrap:pretty}\n[data-extra-unit] button{cursor:pointer;font:inherit;letter-spacing:-.015em}\n[data-extra-unit] .single-pay{display:block;width:100%;max-width:500px;margin:auto;background:linear-gradient(#1b593d,#082d20);font-size:clamp(17px,4.6vw,21px);font-weight:850;line-height:1.25;min-height:58px;text-wrap:balance;border:2px solid #c89e4a;color:white;border-radius:10px;box-shadow:0 4px 10px #19281826;padding:12px}\n[data-extra-unit=gat] .single-pay{background:linear-gradient(#ffdc74,#f9c33a);color:#142017;border-color:#d8a730}\n[data-extra-unit] .single-skip{font-size:15px;display:block;min-height:48px;border:none;background:none;color:#365141;text-decoration:underline;text-underline-offset:3px;line-height:1.4;margin:6px auto 0}\n[data-extra-unit] :is(button,a):hover{filter:brightness(1.08)}\n[data-extra-unit] :is(button,a):focus-visible{outline:3px solid #226d47;outline-offset:3px}\n.single-status{color:#972522}\n@media(min-width:680px){\n[data-extra-unit] .single-intro{padding:38px 24px 0}\n[data-extra-unit] .single-title{margin:16px auto}\n[data-extra-unit] .single-deck,[data-extra-unit] .single-pitch{font-size:21px}\n[data-extra-unit] .single-jump{margin-top:30px}\n.single-row{padding:18px 32px;gap:34px}\n.single-row .single-unit{height:216px;width:32%}\n.single-regular{font-size:17px;margin-top:14px}\n.single-story{padding:38px 34px;font-size:20px;line-height:1.55}\n.single-offer{border:1px solid var(--line);border-radius:16px;padding:32px 30px 16px}\n.single-portrait{width:68px;height:68px}\n.single-lead .single-line:first-of-type{font-size:23px;min-height:68px}\n}\n[data-extra-unit] .single-title strong{display:inline-block;white-space:nowrap}\n[data-extra-unit] .single-title{font-size:clamp(26px,7.75vw,53px);line-height:1.1}\n.single-name{white-space:pre-line}\n.single-row .single-unit{height:146px}\n.single-line,.single-detail{text-wrap:pretty}\n@media(min-width:680px){.single-row .single-unit{height:205px}.single-name{font-size:24px}.single-pricing{max-width:60%}}\n@media(max-width:365px){.single-name{font-size:16px}.single-regular{font-size:13px}.single-save{font-size:12px;padding:4px}.single-now{gap:6px}.single-price{font-size:35px}.single-kicker:before,.single-kicker:after{width:14px}}\n";
    const make=(el,tag,cls,text)=>{
      const n=document.createElement(tag);
      n.className='single-'+cls;
      if(text) text.replaceAll('30-day','30\u2011day').split('**').forEach((s,i)=>{
        if(i%2){const b=document.createElement('strong');b.textContent=s;n.append(b);}
        else n.append(document.createTextNode(s));
      });
      el.append(n);
      return n;
    };
    card.append(style);
    const intro=make(card,'div','intro');
    make(intro,'p','kicker',content.kicker);
    const title=make(intro,'h1','title',content.headline);
    title.tabIndex=-1;
    make(intro,'p','deck',content.deck);
    function showPrice(where){
      const row=make(where,'div','row');
      const img=make(row,'img','unit');
      img.onerror=()=>{img.onerror=null;img.src=photo===checkoutPhoto?localPhoto:checkoutPhoto;};
      img.src=photo; img.alt='';
      const pricing=make(row,'div','pricing');
      make(pricing,'div','name',content.product.replace('30-Day','30\u2011Day').replace(' of ',' of\n'));
      const regular=make(pricing,'div','regular',content.regular+' ');
      make(regular,'s','was','$97');
      const now=make(pricing,'div','now');
      make(now,'span','price',content.price);
      make(now,'span','save',content.savings);
      return row;
    }
    const banner=showPrice(intro);
    const story=make(card,'article','story');
    const opening=make(story,'div','lead');
    const headshot=make(opening,'img','portrait');
    const portrait='aag-dan-avatar.jpg';
    headshot.onerror=()=>{headshot.onerror=null;headshot.src=new URL(portrait,localPhoto).href;};
    headshot.src=new URL(portrait+'?v=99917761781153607661796865870',checkoutPhoto).href;
    headshot.alt='';
    content.lead.flatMap(s=>s.startsWith("Hey, it's Dan. ")?[s.slice(0,14),s.slice(15)]:[s]).forEach(s=>make(opening,'p','line',s));
    content.sections.forEach(part=>{
      const chunk=make(story,'section','section');
      make(chunk,'h2','sub',part.heading);
      part.paragraphs.forEach(s=>make(chunk,'p','line',s));
    });
    const offer=make(card,'div','offer');
    const close=make(offer,'h2','close',content.close);
    close.tabIndex=-1;
    make(offer,'p','pitch',content.pitch);
    showPrice(offer);
    make(offer,'p','detail',content.detail);
    if(q?.tax) make(offer,'p','tax','Subtotal '+format(q.base)+' · Sales tax '+format(q.tax));
    const pay=make(offer,'button','pay',q?content.accept.replace('{total}',format(q.total)):'Checking total…');
    const skip=make(offer,'button','skip',content.decline);
    pay.type=skip.type='button';
    const message=make(offer,'div','status');
    message.setAttribute('role','status');
    const jump=make(intro,'a','jump',content.product);
    jump.href='#single-decision';
    offer.id='single-decision';
    jump.replaceChildren(banner);
    if(preview) {
      const note=make(card,'p','preview','Store preview · No charges or shipments');
      note.style.cssText='text-align:center;font:500 13px/1.5 Archivo,Arial,sans-serif;padding:6px';
      card.prepend(note);
    }
    jump.onclick=e=>{e.preventDefault();close.focus({preventScroll:true});offer.scrollIntoView({block:'center'});};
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
        if(preview) return advance({step:2,addon:{...item,state:action==='accept'?'done':'declined',chargedCents:action==='accept'?base:null}});
        const payload={step:decision};
        if(action==='accept') Object.assign(payload,{quantity:1,amount:base,total:q.total});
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
  const sample=()=>({step:decision,addon:{id:decision,state:'pending',quote:{base:4700,tax:0,total:4700}}});
  return {render,sample,track,copy};
}

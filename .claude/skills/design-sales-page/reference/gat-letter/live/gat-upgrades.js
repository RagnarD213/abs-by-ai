/* Post-purchase offers. The backend prices and fulfills every selection. The isolated
   theme preview uses local decisions, has no checkout session and never calls Stripe. */
(function () {
  'use strict';
  const host = document.querySelector('[data-gat-upgrades]');
  if (!host) return;
  const params = new URLSearchParams(location.search);
  const id = params.get('o');
  const preview = !id && (host.dataset.preview === 'true' || params.get('preview')==='1');
  /*EXTRA_UI*/
  const cfg = JSON.parse(host.querySelector('[data-catalog]').textContent);
  const receipt = document.getElementById('ty-done');
  let token, step = 1, monthly = true, busy = false, stripe, history = [];
  try { token = sessionStorage.getItem('gat-upgrades-' + id); } catch {}
  function el(tag, text, cls) {
    const node = document.createElement(tag);
    if (text) node.textContent = text;
    if (cls) node.className = cls;
    return node;
  }
  const format = cents => '$' + (cents/100).toFixed(2);
  const api = async (action, extra={}) => {
    const res = await fetch('https://absbyai.com/api/gat/order/'+encodeURIComponent(id)+'/offers',{
      method:'POST',headers:{'Content-Type':'application/json'},referrerPolicy:'no-referrer',cache:'no-store',
      body:JSON.stringify({action,step,token,supportsExtraUnit:true,...extra})
    });
    const data=await res.json();
    if (!res.ok) throw new Error(data.error || 'Please try again.');
    return data;
  };
  let addon;
  async function getStripe(){
    if (!stripe) {
      const conf=await (await fetch('https://absbyai.com/api/gat/config')).json();
      stripe=window.Stripe(conf.publishableKey);
    }
    return stripe;
  }
  const extra=extraUnitUI({f:'gat',id,preview,request:api,getStripe,advance:apply});
  function apply(data){
    step=data.step;
    history=data.history || history;
    monthly=data.monthly ?? monthly;
    addon=data.addon || addon;
    if(step==='extra-unit'){
      if(receipt) receipt.hidden=true;
      return extra.render(host,data);
    }
    extra.track(data);
    paint();
    window.scrollTo({top:0,behavior:'instant'});
  }
  function receiptLine(item){
    if(!receipt || !item?.chargedCents) return;
    const total=receipt.querySelector('.sum.'+(monthly?'trial-only':'single-only')+' .tot');
    if(!total || total.parentNode.querySelector('[data-extra-line]'))return;
    const base=Math.round(Number(total.cells[1].textContent.replace('$',''))*100);
    const row=el('tr');
    row.dataset.extraLine='1';
    row.insertCell().textContent=extra.copy.receipt+(item.taxCents?' (incl. '+format(item.taxCents)+' tax)':'');
    row.insertCell().textContent=format(item.chargedCents);
    total.before(row);
    total.cells[1].textContent=format(base+item.chargedCents);
  }
  function showReceipt() {
    host.replaceChildren(el('h2',preview ? 'Preview complete' : 'Your additional offers'));
    if (receipt) receipt.hidden = false;
    const paid = history.filter(item=>item.state==='done');
    if(addon?.state==='done'){
      if(preview) host.append(el('p',extra.copy.receipt+' · '+format(addon.chargedCents)));
      else receiptLine(addon);
    } else if (!paid.length) host.append(el('p','No upgrades added.'));
    for (const item of paid) {
      const offer=cfg[item.step];
      const details = item.charged_cents == null ? format(offer.packages[item.quantity]) :
        format(item.charged_cents)+' charged, including '+format(item.sales_tax_cents)+' sales tax';
      host.append(el('p',offer.title+' · '+item.quantity+' · '+details));
      if (item.step === 4 && !preview) {
        const link=el('a','Access Abs By AI'); link.href='https://absbyai.com/';
        host.append(link,el('p','Log in with your order email. Use Forgot password to set your password on your first visit.'));
      }
      if (item.step === 1 && monthly && !item.keep_monthly && receipt) {
        const terms=receipt.querySelector('.trial.trial-only');
        if (terms) terms.textContent='Your prepaid pack replaces monthly delivery. You have no further monthly charges.';
      }
    }
    host.hidden=false;
  }
  let apiReady;
  function captionsFor(frame) {
    if (!apiReady) apiReady = new Promise(resolve => {
      if (window.YT?.Player) return resolve(window.YT);
      const previous=window.onYouTubeIframeAPIReady;
      window.onYouTubeIframeAPIReady=()=>{ if(previous)previous(); resolve(window.YT); };
      const tag=el('script');tag.src='https://www.youtube.com/iframe_api';document.head.append(tag);
    });
    apiReady.then(YT=>{
      if(!frame.isConnected)return;
      const clear=event=>{try{event.target.setOption('captions','track',{});}catch{}};
      new YT.Player(frame,{events:{onReady:clear,onApiChange:clear}});
    });
  }
  function frameFor(offer) {
    const box=el('div',null,'gu-film');
    if (!offer.video) { box.append(el('p','Video upload pending.')); return box; }
    if (offer.video.startsWith('https://cdn.shopify.com/')) {
      const video=el('video'), sound=el('button','Tap for sound','gu-sound');
      video.muted=true;video.defaultMuted=true;video.autoplay=true;video.playsInline=true;video.loop=true;video.src=offer.video;
      video.setAttribute('aria-label',offer.title);sound.type='button';
      sound.onclick=()=>{video.currentTime=0;video.loop=false;video.controls=true;video.muted=false;sound.remove();video.play().catch(()=>{});};
      box.append(video,sound);return box;
    }
    function embed(muted) {
      const frame=el('iframe');
      const query=new URLSearchParams({autoplay:'1',mute:muted?'1':'0',playsinline:'1',rel:'0',enablejsapi:'1',origin:location.origin,cc_load_policy:'0',controls:muted?'0':'1'});
      frame.src='https://www.youtube-nocookie.com/embed/'+offer.video+'?'+query;
      frame.allow='autoplay; encrypted-media; fullscreen; picture-in-picture'; frame.allowFullscreen=true;
      frame.title=offer.title; frame.referrerPolicy='strict-origin-when-cross-origin';
      box.replaceChildren(frame); captionsFor(frame);
    }
    embed(true);
    const sound=el('button','Tap for sound','gu-sound'); sound.type='button';
    sound.onclick=()=>embed(false);
    box.append(sound);
    return box;
  }
  function paint() {
    if (step>4) return showReceipt();
    const offer=cfg[step], keys=Object.keys(offer.packages);
    host.hidden=false; if (receipt) receipt.hidden=true;
    const title=el('h1',offer.title); title.tabIndex=-1;
    const note=el('p',preview?'Store preview · No charges or shipments':'Your original order is confirmed','gu-note');
    const choices=el('fieldset'); choices.append(el('legend','Choose your package'));
    const submit=el('button','','gu-buy'), skip=el('button','No thanks, continue','gu-skip');
    const message=el('p',null,'gu-error'); message.setAttribute('role','alert');
    let selected=keys[0];
    const update=()=>{submit.textContent=offer.cta+' · '+format(offer.packages[selected]);};
    for(const key of keys){
      const label=el('label',null,'gu-choice'), input=el('input');input.type='radio';input.name='pack';input.value=key;
      input.checked=key===selected;input.onchange=()=>{selected=key;update();};
      label.append(input,el('span',offer.labels[key]),el('strong',format(offer.packages[key])));
      choices.append(label);
    }
    const keep=el('input');keep.type='checkbox';
    const keepLabel=el('label',null,'gu-keep');keepLabel.append(keep,' Keep my monthly shipments at $67 every 30 days.');
    const isTrialPack=step===1 && monthly;
    const detail=el('p',isTrialPack?'Leave the box unchecked to replace your monthly shipments with this prepaid pack.':'This is a one-time addition to your order.');
    host.replaceChildren(note,title,frameFor(offer),choices,detail,submit);
    if(isTrialPack) host.append(keepLabel);
    host.append(skip,message);update();title.focus({preventScroll:true});
    async function act(action){
      if(busy)return;busy=true;submit.disabled=skip.disabled=choices.disabled=keep.disabled=true;message.textContent='';
      try{
        const quantity=Number(selected);
        if(preview){
          if(step===1 && action==='decline')return apply(extra.sample());
          history.push({step,quantity,state:action==='accept'?'done':'declined',keep_monthly:keep.checked});
          apply({step:step+1});return;
        }
        let data=await api(action,{quantity,keepMonthly:keep.checked});
        if(data.clientSecret){
          await getStripe();
          if(data.quote && !window.confirm('Subtotal '+format(data.quote.base)+' · Sales tax '+format(data.quote.tax)+' · Pay '+format(data.quote.total)+'?')) return;
          const result=await stripe.confirmCardPayment(data.clientSecret,{payment_method:data.method});
          if(result.error) throw new Error(result.error.message);
          data=await api(action,{quantity,keepMonthly:keep.checked});
        }
        if(data.step===step) throw new Error('Your upgrade is processing. Retry to check its status.');
        apply(data);
      }catch(e){message.textContent=e.message || 'We could not confirm your selection. Try again.';}
      finally{busy=false;submit.disabled=skip.disabled=choices.disabled=keep.disabled=false;}
    }
    submit.onclick=()=>act('accept');skip.onclick=()=>act('decline');
  }
  async function start(){
    if(preview){
      monthly=params.get('plan')!=='once';
      document.querySelector('.ty-in')?.setAttribute('hidden','');
      return apply(params.get('show')==='extra-unit'?extra.sample():{step:1});
    }
    if(!id) return;
    if(!token) {
      const data=await fetch('https://absbyai.com/api/gat/order/'+encodeURIComponent(id),{cache:'no-store'}).then(r=>r.json()).catch(()=>null);
      monthly=data?.option==='trial';
      return receiptLine(data?.addon);
    }
    try {apply(await api('status'));}
    catch(e){
      if(receipt) receipt.hidden=false;
      const data=await fetch('https://absbyai.com/api/gat/order/'+encodeURIComponent(id),{cache:'no-store'}).then(r=>r.json()).catch(()=>null);
      monthly=data?.option==='trial';
      receiptLine(data?.addon);
      host.hidden=false;host.replaceChildren(el('p',e.message));
    }
  }
  window.addEventListener('pageshow',e=>{if(e.persisted && !preview && id && token)start();});
  if(preview)start(); else document.addEventListener('gat:order-confirmed',start);
})();

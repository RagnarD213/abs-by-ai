// One-click receipt UI. No purchase on mount, reload or status checks.
// The checkout supplies a verified session and confirms the resulting payment.
function receiptAddOn({target, imageUrl, onPurchase, paid, onStatus}) {
  const offers = {
    gat: {
      name: 'Great Again T',
      heading: 'Add Great Again T To Your Order - 50% Discount',
      intro: 'Get even better results with your All American Greens by adding Great Again T to your order. Adding Great Again T will give you:',
      bullets: ['Support for higher testosterone', 'More strength, masculinity, and drive', 'Improved athletic performance'],
      close: 'Great Again T normally costs $97, but you can add it to your order for just $47 today.',
      button: 'Add Great Again T for $47'
    },
    aag: {
      name: 'All American Greens',
      heading: 'Add All American Greens To Your Order - 50% Discount',
      intro: 'Get even better results with your Great Again T by adding All American Greens to your order. Adding All American Greens will give you:',
      bullets: ['Less bloating', 'Smoother digestion', 'Steady energy through the afternoon'],
      close: 'All American Greens normally costs $97, but you can add it to your order for just $47 today.',
      button: 'Add All American Greens for $47'
    }
  };
  const offer = offers[target];
  if (!Object.hasOwn(offers, target) || !imageUrl || typeof onPurchase !== 'function' || typeof onStatus !== 'function') return null;
  const panel = document.createElement('section');
  panel.setAttribute('aria-label', offer.name);
  panel.setAttribute('data-receipt-addon', target);
  // The two stores' receipt styles differ, especially list resets and table sizing.
  const root = panel.attachShadow({mode:'open'});
  const style = document.createElement('style');
  style.textContent = `
    :host{display:block;container-type:inline-size;margin:20px 0;text-align:left;color:#152e26;font:16px/1.48 Archivo,Arial,sans-serif;letter-spacing:normal}
    *{box-sizing:border-box}
    article{overflow:hidden;border:1px solid #ccd9cd;background:white;border-radius:16px;box-shadow:0 4px 15px #1334210b}
    header{display:grid;grid-template-columns:31% 1fr;gap:14px;align-items:center;padding:18px 16px 17px;background:radial-gradient(ellipse 50% 95% at 15% 49%,#fff 0%,transparent 95%),linear-gradient(115deg,#e3eddf,#f4f8ee);border-bottom:1px solid #dbe5d7}
    img{display:block;width:100%;height:134px;object-fit:contain;filter:drop-shadow(0 5px 4px #11382622)}
    h2{margin:0;font-size:clamp(21px,6.6cqi,29px);letter-spacing:-.038em;font-weight:800;line-height:1.12;color:#0b402e;text-wrap:balance}
    h2 .order{display:block} .together{white-space:nowrap}
    h2 .discount{display:block;color:#915008;font-size:.81em;letter-spacing:-.02em;margin-top:8px}
    .body{padding:18px}
    p{margin:0;text-wrap:pretty}
    ul{display:grid;gap:10px;margin:15px 0 16px;padding:0;list-style:none}
    li{display:grid;grid-template-columns:19px 1fr;align-items:start;gap:9px;font-weight:700;line-height:1.32;font-size:16px;letter-spacing:-.015em}
    li:before{content:'';display:block;margin-top:1px;width:19px;height:19px;border-radius:50%;background:#e2f2e4 url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 20 20'%3E%3Cpath d='M5 10l3 3 7-7' fill='none' stroke='%23166440' stroke-width='2.2' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") center/100% no-repeat}
    .price{padding-top:15px;border-top:1px solid #dde6de}
    s{color:#59665f}strong{font-weight:800;color:#0a5939;white-space:nowrap}
    button{display:flex;align-items:center;justify-content:center;gap:12px;width:100%;margin:16px 0 0;min-height:52px;padding:13px 9px;border:1px solid #d5a133;box-shadow:0 2px 0 #b48124;border-radius:10px;background:linear-gradient(#ffdc80,#f8c04c);color:#162c20;font:800 clamp(16px,4.7cqi,19px)/1.25 Archivo,Arial,sans-serif;letter-spacing:-.02em;cursor:pointer}
    button:after{content:'';width:7px;height:7px;border:solid currentColor;border-width:2px 2px 0 0;transform:rotate(45deg);flex:none}
    button:disabled{opacity:.72;cursor:wait}
    .body[role=status]:focus{outline:none}
    .note{font-size:14px;text-align:center;color:#43594c;margin:12px 0 0}
    .summary{display:flex;align-items:baseline;justify-content:space-between;gap:10px;padding:7px 0}
    .summary:last-child{border-top:1px solid #ccd9cd;margin-top:6px;padding-top:13px;font-weight:800}
    .confirmed{color:#126040;font-size:19px;font-weight:700}
    button:hover{background:#ffd775}button:active{transform:translateY(1px);box-shadow:none}button:focus-visible{outline:3px solid #146844;outline-offset:3px}
    @container (min-width:475px){
      header{grid-template-columns:120px 1fr;gap:22px;padding:20px 26px}img{height:148px}
      h2{font-size:30px}h2 .discount{font-size:22px}
      .body{padding:22px 28px 26px;font-size:17px}li{font-size:17px}
    }
    @container (max-width:315px){header{gap:10px;padding:14px 12px}.body{padding:15px}li{font-size:15px}img{height:118px}}
  `;
  const add = (parent, tag, text) => {
    const node = document.createElement(tag);
    if (text) node.textContent = text;
    parent.append(node);
    return node;
  };
  root.append(style);
  const article = add(root,'article');
  const header = add(article,'header');
  const photo = add(header,'img');
  photo.alt = '';
  photo.referrerPolicy = 'no-referrer';
  photo.src = imageUrl;
  // Keep the last word and T together even on narrow phones.
  const writeLine = (parent, text) => {
    for (const part of text.split(/(Again T\b)/)) {
      if (part === 'Again T') add(parent,'span',part).className = 'together';
      else parent.append(part);
    }
  };
  const split = offer.heading.indexOf(' - ');
  const order = offer.heading.indexOf(' To Your Order');
  const heading = add(header,'h2');
  writeLine(heading,offer.heading.slice(0,order));
  add(heading,'span',offer.heading.slice(order, split)).className = 'order';
  add(heading,'span',offer.heading.slice(split)).className = 'discount';
  const body = add(article,'div');
  body.className = 'body';
  writeLine(add(body,'p'),offer.intro);
  const list = add(body,'ul');
  offer.bullets.forEach(line => add(list,'li',line));
  const price = add(body,'p');
  price.className = 'price';
  for (const part of offer.close.split(/(\$97|\$47 today\.)/)) {
    if (part === '$97') add(price,'s',part);
    else if (part === '$47 today.') add(price,'strong',part);
    else writeLine(price,part);
  }
  const button = add(body,'button',offer.button);
  button.type = 'button';
  const note = add(body,'p','One-time charge to the card you just used.');
  note.className = 'note';
  note.setAttribute('role','status');
  let busy = false, pending = false;
  function confirmed(result) {
    if (result?.status !== 'paid' || result.target !== target || result.amountCents !== 4700 ||
        !Number.isSafeInteger(result.previousCents) || result.previousCents < 0) return false;
    panel.dataset.paid = 'true';
    heading.textContent = offer.name;
    add(heading,'span','Added to your order').className = 'order confirmed';
    body.replaceChildren();
    body.tabIndex = -1;
    body.setAttribute('role','status');
    if (result.orderName) add(body,'p','Order '+result.orderName);
    for (const [label,cents] of [['Previously paid',result.previousCents],[offer.name,4700],['Total paid today',result.previousCents+4700]]) {
      const row = add(body,'div');
      row.className = 'summary';
      add(row,'span',label);
      add(row,'strong','$'+(cents/100).toFixed(2));
    }
    return true;
  }
  if (paid) return confirmed(paid) ? panel : null;
  button.addEventListener('click', async () => {
    if (busy || panel.dataset.paid) return;
    busy = true;
    button.disabled = true;
    const check = pending;
    pending = true;
    button.textContent = check ? 'Checking payment…' : 'Processing $47…';
    note.textContent = 'Please wait.';
    let result;
    try {
      result = await (check ? onStatus : onPurchase)({target,amountCents:4700});
    } catch { /* A lost response is not permission to request a new payment. */ }
    if (confirmed(result)) {
      if (panel.isConnected) body.focus({preventScroll:true});
      return;
    }
    if (result?.status === 'unavailable') {
      button.remove();
      note.textContent = 'This offer is unavailable. Your original order is unchanged.';
      return;
    }
    if (result?.status === 'declined' || (check && result?.status === 'ready')) {
      pending = false;
      note.textContent = result.status === 'declined' ? 'Payment declined. Your original order is unchanged.' : 'Payment incomplete. Tap to retry.';
    } else {
      note.textContent = 'Waiting for payment confirmation.';
    }
    button.textContent = pending ? 'Check payment status' : offer.button;
    busy = false;
    button.disabled = false;
  });
  return panel;
}

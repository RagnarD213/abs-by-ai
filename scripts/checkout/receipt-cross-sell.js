// Included by both pay-script builders. The receipt never starts a checkout.
function receiptCrossSell(source, track) {
  const products = {
    gat: {name:'Great Again T', page:'great-again-t', handle:'great-again-t',
      variant:68049477796162, image:'gat-bottle-transparent.png', released:true},
    // Switch only after the single tub is routed to the supplier and verified.
    aag: {name:'All American Greens', page:'greens', handle:'all-american-greens',
      variant:68915171754306, image:'aag-web-front.png', released:false}
  };
  const target = source === 'gat' ? 'aag' : 'gat';
  const product = products[target];
  const script = document.currentScript?.src;
  const assetBase = script && script.includes('/assets/') ? script : location.origin + '/cdn/shop/t/3/assets/';
  const href = '/pages/' + product.page;
  const clickKey = 'sixpack-receipt-click';
  const bought = key => 'sixpack-receipt-bought-' + key;
  const incoming = id => 'sixpack-receipt-from-' + source + '-' + id;
  const read = key => { try { return sessionStorage.getItem(key); } catch { return null; } };
  const save = (key, value) => {
    try {
      if (value == null) sessionStorage.removeItem(key);
      else sessionStorage.setItem(key, value);
    } catch {}
  };
  function capture(action, from, to, mode, option) {
    track('receipt_cross_sell_' + action + (mode === 'live' ? '' : '_test'),
      {direction:from + '_to_' + to, source_product:from, target_product:to, option});
  }

  // Bind the short-lived click to a new checkout, never to a revisited receipt.
  function bind(id) {
    const [to, time] = (read(clickKey) || '').split('|');
    if (to === source && Date.now() - Number(time) < 2 * 60 * 60 * 1000)
      save(incoming(id), target);
  }
  function converted(id, order) {
    // Only called when the existing server-side /tracked claim succeeds.
    if (order.status !== 'paid' || read(incoming(id)) !== target) return;
    save(clickKey, null);
    capture('paid', target, source, order.mode, order.option);
  }

  async function get(url, json = true) {
    const result = await fetch(url, {cache:'no-store', referrerPolicy:'no-referrer', redirect:'error', credentials:'omit'});
    if (!result.ok) throw new Error('Unavailable');
    return json ? result.json() : result.text();
  }
  async function available() {
    const config = await get('https://absbyai.com/api/' + target + '/config');
    if (!config.open || config.mode !== 'live' || !config.publishableKey) return false;
    const catalog = await get('/products/' + product.handle + '.js');
    if (!catalog.variants.some(v => v.id === product.variant && v.available === true)) return false;
    // Fetch text only. No player, scripts or tracking from the destination run here.
    const page = await get(href, false);
    return page.includes('data-' + target + '="sales"') && page.includes(href + '-order');
  }
  let revision = 0, seen = false, confirmed;
  function clear() {
    revision++;
    document.getElementById('receipt-cross-sell')?.remove();
  }
  async function display(order, history) {
    clear();
    const current = revision;
    if (!product.released || read(bought(target)) || read(incoming(confirmed.id)) === target) return;
    if (source === 'gat' && (!Array.isArray(history) ||
        history.concat(order.history || []).some(item => item.state === 'done' && item.product_id === 'all-american-greens'))) return;
    const done = document.getElementById('ty-done');
    const anchor = done?.querySelector(source === 'gat' ? '.sum.single-only' : '.receipt-sheet');
    if (!anchor || done.hidden || !await available()) return;
    const link = document.createElement('a');
    link.id = 'receipt-cross-sell';
    link.href = href;
    link.referrerPolicy = 'no-referrer';
    link.style.cssText = 'display:flex;align-items:center;justify-content:center;gap:clamp(10px,4vw,28px);padding:16px 12px;margin:20px 0;box-sizing:border-box;border-radius:14px;background:#073d2e;color:white;text-decoration:none;text-align:left;line-height:1.15';
    const image = new Image();
    image.alt = '';
    image.style.cssText = 'display:block;width:clamp(76px,23vw,114px);height:116px;object-fit:contain;flex:none';
    image.referrerPolicy = 'no-referrer';
    image.src = new URL(product.image, assetBase).href;
    await image.decode();
    if (current !== revision || done.hidden || read(bought(target))) return;
    const label = document.createElement('span');
    const title = document.createElement('strong');
    title.style.cssText = 'display:block;font-size:clamp(20px,5.4vw,26px);font-weight:800;color:white;margin:0 0 10px';
    title.textContent = product.name;
    const control = document.createElement('span');
    control.style.cssText = 'display:inline-block;padding:13px 14px;border-radius:8px;color:#142b20;background:#f4ca6d;font-size:15px;font-weight:800';
    control.textContent = 'View presentation ›';
    label.append(title, control);
    link.append(image, label);
    link.addEventListener('click', () => {
      save(clickKey, target + '|' + Date.now());
      capture('click', source, target, order.mode, order.option);
    });
    anchor.after(link);
    if (!seen) {
      seen = true;
      capture('impression', source, target, order.mode, order.option);
    }
  }

  async function receipt(id, order, api) {
    clear();
    if (!id || order.status !== 'paid' || !['live','test'].includes(order.mode)) return;
    confirmed = {id, order, api};
    save(bought(source), '1');
    const token = read(source + '-upgrades-' + id);
    if (!product.released) return;
    if (!token) return display(order, order.history);
    if (source === 'gat') return; // Same page. Wait for the final offer response.
    const current = revision;
    try {
      const state = await api('/order/' + encodeURIComponent(id) + '/offers', {action:'status', token});
      if (state.step !== 5 || state.processing) return;
    } catch (error) {
      if (error.status !== 410) return; // Expired offers can no longer be accepted.
    }
    if (current === revision) return display(order);
  }
  if (source === 'gat') document.addEventListener('gat:offers-complete', event => {
    if (confirmed && confirmed.id === event.detail.order)
      display(confirmed.order, event.detail.history).catch(clear);
  });
  window.addEventListener('pagehide', clear);
  window.addEventListener('pageshow', event => {
    if (event.persisted && confirmed) receipt(confirmed.id, confirmed.order, confirmed.api).catch(clear);
  });
  return {bind, converted, receipt};
}

/* The quiz picks up where the ad left off: same set, same promise. The ad code is in the campaign tags
   (utm_campaign=gat-l23-..., or utm_content=gat-l23-... for the remarketing copies). Runs in the page head: the picture starts downloading before the styles do. */
(function () {
  var t = '', a = {}, p = new URLSearchParams(location.search);
  try { a = JSON.parse(sessionStorage.getItem('gat_attr') || '{}'); } catch (e) {}
  t = p.get('utm_campaign') || p.get('utm_content') ? (p.get('utm_campaign') || '') + '_' + (p.get('utm_content') || '') : (a.utm_campaign || '') + '_' + (a.utm_content || '');
  var m = /(?:^|[-_])([ls]\d\d)(?=[-_]|$)/i.exec(t), ad = m ? m[1].toLowerCase() : '';
  var video = /^(l04|l05|l22|s05)$/.test(ad), frog = /^(l23|s21)$/.test(ad);
  var pic = frog ? 'frog' : ad === 'l04' ? 'white' : ad === 'l07' ? 'lowfat' : 'base';
  window.gatAd = { code: ad || 'none', promise: video ? 'video' : frog ? 'frog' : 'plan', pic: pic, src: PIC[pic] };
  var k = document.createElement('link'); k.rel = 'preload'; k.as = 'image'; k.href = PIC[pic]; k.setAttribute('fetchpriority', 'high'); document.head.appendChild(k);
})();

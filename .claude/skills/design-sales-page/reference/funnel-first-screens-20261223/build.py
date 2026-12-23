#!/usr/bin/env python3
"""Great Again T + All American Greens first-screen fix. Patches TODAY'S live theme files (theme-live/) into theme-new/.
Every edit must match exactly once or the build stops, so a changed live file can never be overwritten blindly.
   python3 build.py            -> theme-new/ (only the changed or new files)
"""
import pathlib, shutil, re
H=pathlib.Path(__file__).resolve().parent; L=H/'theme-live'; N=H/'theme-new'; S=H/'src'
if N.exists(): shutil.rmtree(N)
def rd(p): return (L/p).read_text(encoding='utf-8')
def wr(p,t): f=N/p; f.parent.mkdir(parents=True,exist_ok=True); f.write_text(t,encoding='utf-8')
def sub(t,old,new,what):
    n=t.count(old)
    if n!=1: raise SystemExit(f'STOP: {what}: expected 1 match, found {n}')
    return t.replace(old,new)
src=lambda n:(S/n).read_text(encoding='utf-8')

EARLY=lambda sel:"""<script>{% raw %}window.__early=0;document.addEventListener('click',function(e){if(window.__early==='done'||!e.target.closest)return;var t=e.target.closest('SEL');if(!t)return;window.__early=t;var a=t.querySelector('.sb-sub,.sound-sub'),b=t.querySelector('#soundBox strong,.sound-main');if(b){if(a)a.textContent='One second';b.textContent='Loading your video'}else t.style.opacity='.7'},true);{% endraw %}</script>""".replace('SEL',sel)   # remembers a tap made before the page's script has arrived
TAKE="""  /* a tap made before this script arrived */
  function earlyTap(sel) { var t = window.__early; window.__early = 'done'; return t && t.matches && t.matches(sel) ? t : null; }
"""
# ---- gat.js
g=rd('assets/gat.js')
MARK="""  /* visits to an unpublished copy of the theme are marked, so tests never mix with real visitors */
  try { if (window.Shopify && window.Shopify.theme && window.Shopify.theme.role !== 'main') window.posthog.register_for_session ? window.posthog.register({ theme_preview: true }) : window.posthog.register({ theme_preview: true }); else window.posthog.unregister('theme_preview'); } catch (e) {}
""".replace("window.posthog.register_for_session ? window.posthog.register({ theme_preview: true }) : ","")
g=sub(g,"  function store(",TAKE+MARK+"""  /* sent at once: these must arrive even if the visitor leaves in the first seconds */
  function trackNow(name, props) {
    try { if (window.posthog && window.posthog.capture) window.posthog.capture(name, props || {}, { send_instantly: true }); } catch (e) {}
  }
  var LAYOUT = { layout: window.innerWidth > window.innerHeight && window.innerHeight <= 520 ? 'sideways' : window.innerWidth < 768 ? 'upright' : 'wide',
                 in_app: /iPhone|iPad/.test(navigator.userAgent) && !/Version\\/|CriOS|FxiOS/.test(navigator.userAgent) || /; wv\\)/.test(navigator.userAgent), screen: 'first-screen-2' };
  function store(""",'gat.js track helper')
g=sub(g,"  track('gat_' + (page || 'page') + '_view', { info: body.getAttribute('data-info') || undefined });",
"""  trackNow('gat_' + (page || 'page') + '_view', { info: body.getAttribute('data-info') || undefined, layout: LAYOUT.layout, in_app: LAYOUT.in_app, screen: LAYOUT.screen });

  /* how long the page is really looked at (counts only while it is on screen) */
  if (page === 'quiz' || page === 'sales') {
    var stayed = 0, stays = [3, 10, 30], stayTimer = window.setInterval(function () {
      if (document.visibilityState !== 'visible') return;
      stayed++;
      if (stays.length && stayed >= stays[0]) trackNow('gat_stay', { page: page, seconds: stays.shift(), layout: LAYOUT.layout });
      if (!stays.length) window.clearInterval(stayTimer);
    }, 1000);
  }""",'gat.js view event')
i=g.index("  if (page === 'quiz') {"); j=g.index("  /* ---------------- sales page ---------------- */")
g=g[:i]+src('gat-quiz-block.js')+g[j:]
i=g.index("  /* ---------------- quiz ---------------- */"); g=g[:i]+src('gat-plan.js')+g[i:]
a="    } else if (player && film && film.youtubeId) {"; b="    } else if (box) {\n      box.setAttribute('aria-hidden'"
assert g.count(a)==1 and g.count(b)==1
g=g[:g.index(a)]+src('gat-player-branch.js')+g[g.index(b):]
k="  /* ---------------- order page ---------------- */"; assert g.count(k)==1
i=g.index(k); head=g[:i].rstrip(); assert head.endswith('}')
g=head[:-1].rstrip()+'\n\n'+src('gat-sales-plan.js').rstrip()+'\n  }\n\n'+g[i:]
wr('assets/gat.js',g)

# ---- layout + templates
t=rd('layout/gat.liquid')
t=sub(t,"{% if gat == 'quiz' %}{{ 'gat-quiz.css' | asset_url | stylesheet_tag }}{% else %}{{ 'gat.css' | asset_url | stylesheet_tag }}{% endif %}",
"{% if gat == 'quiz' %}{{ 'gat-quiz.css' | asset_url | stylesheet_tag }}{% else %}{{ 'gat.css' | asset_url | stylesheet_tag }}{% endif %}\n{% if gat == 'quiz' or gat == 'sales' %}{{ 'gat-first-screen.css' | asset_url | stylesheet_tag }}{% endif %}\n{% if gat == 'sales' %}<link rel=\"preconnect\" href=\"https://www.youtube-nocookie.com\"><link rel=\"preconnect\" href=\"https://www.youtube.com\"><script async src=\"https://www.youtube.com/iframe_api\"></script>{% endif %}",'gat.liquid css')
k='<body data-gat="{{ gat }}" class="{% case gat %}{% when \'sales\' %}pre bar-top{% when \'order\' or \'thanks\' or \'account\' %}checkout{% when \'info\' %}info-page{% endcase %}">'
t=sub(t,k,k+"\n{% if gat == 'quiz' or gat == 'sales' %}"+EARLY('#player,.answer')+'{% endif %}','gat.liquid early tap')
wr('layout/gat.liquid',t)
q=rd('templates/page.gat-quiz.liquid')
q=sub(q,'<section class="quiz-content">','<section class="quiz-content"><p class="quiz-promise"><strong>Free T Quiz For Men Over 40</strong><span>Answer 4 quick questions to get your personalized plan and watch the free video.</span></p>','quiz promise')
q=sub(q,'<div class="answers">','<div class="answers ph-no-capture">','quiz answers')
q=sub(q,'<p class="quiz-hint">Answer 4 quick questions to watch the free video.</p>','<a class="quiz-skip" id="quiz-skip" href="/pages/great-again-t" hidden>Came for the video? Watch it now.</a><figure class="quiz-pic"><img src="{{ \'gat-food-food-egg-whites.jpg\' | asset_url }}" width="520" height="520" alt="Egg whites"><img src="{{ \'gat-food-food-whole-eggs.jpg\' | asset_url }}" width="520" height="520" alt="Whole eggs"><figcaption>Egg whites or whole eggs? The free video shows you which one is better for your T.</figcaption></figure>','quiz hint')
wr('templates/page.gat-quiz.liquid',q)
s=rd('templates/page.gat-sales.liquid')
s=sub(s,'<div class="player" id="player">','<div class="player" id="player" data-preview="{{ \'gat-preview-muted.mp4\' | asset_url }}">','sales player')
s=sub(s,"{{ 'gat-poster.jpg' | asset_url }}","{{ 'gat-poster-clean.jpg' | asset_url }}",'sales poster')
s=sub(s,'<span>Your video is playing<strong>Tap for sound</strong></span>','<span><span class="sb-sub">Your video is playing</span><strong>Tap for sound</strong></span>','sales sound box')
wr('templates/page.gat-sales.liquid',s)
wr('assets/gat-first-screen.css',src('gat-first-screen.css'))

# ---- All American Greens: early-tap fix + sideways layout only
if (S/'aag-edits.py').exists(): exec(compile(src('aag-edits.py'),'aag-edits.py','exec'))
for f in sorted((H/'new'/'assets').glob('*')): shutil.copy2(f,(N/'assets')/f.name)
for f in sorted(N.rglob('*')):
    if f.is_file(): print(f.relative_to(N),f.stat().st_size)

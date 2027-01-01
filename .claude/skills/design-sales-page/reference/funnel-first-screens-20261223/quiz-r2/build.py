#!/usr/bin/env python3
"""Great Again T quiz, first screen round 2 (2026-12-28). Rebased 2027-01-01 on the live theme 198106284354 (Speed Dec 30), pulled into live-20270101/. Writes out/.
Every edit must match exactly once or the build stops."""
import pathlib,re,shutil
H=pathlib.Path(__file__).resolve().parent; L=H/'live-20270101'; O=H/'out'
def one(t,a,b,w):
    n=t.count(a)
    if n!=1: raise SystemExit(f'STOP: {w}: expected 1 match, found {n}')
    return t.replace(a,b)
s=lambda n:(H/'src'/n).read_text(encoding='utf-8').strip()
q=(L/'templates/page.gat-quiz.liquid').read_text(encoding='utf-8')
q=one(q,'<main class="c1 quiz">','<main class="c1 quiz"><div class="quiz-screen">','screen open')
i=q.index('<p class="quiz-promise">'); j=q.index('<p class="quiz-label"'); q=q[:i]+s('hero.html')+'<script>{% raw %}'+s('pick-ad.js')+'{% endraw %}</script><div class="quiz-ask"><div class="quiz-step">'+q[j:]
q=one(q,'<h1 id="question"','</div><div class="quiz-q"><p class="quiz-longest" aria-hidden="true">If there was a way to get your energy and drive back without spending more time in the gym, would that interest you?</p><h1 id="question"','step close')
q=one(q,'</h1>','</h1></div>','question close')
i=q.index('<figure class="quiz-pic">'); j=q.index('</figure>',i)+9; q=q[:i]+'</div>'+q[j:]
q=one(q,'</section><footer','</section></div><footer','screen close')
(O/'templates').mkdir(parents=True,exist_ok=True); (O/'assets').mkdir(exist_ok=True)
(O/'templates/page.gat-quiz.liquid').write_text(q,encoding='utf-8')
c=(L/'assets/gat-first-screen.css').read_text(encoding='utf-8')
i=c.index('/* ---- quiz ---- */'); j=c.index('/* ---- a phone held sideways'); c=c[:i]+c[j:]
i=c.index('  /* quiz: question on the left, answers on the right */'); j=c.index('}\n@media(prefers-reduced-motion',i); c=c[:i]+c[j:]
c=c.rstrip()+'\n'+s('quiz.css')+'\n'
(O/'assets/gat-first-screen.css').write_text(c,encoding='utf-8')
l=(L/'layout/gat.liquid').read_text(encoding='utf-8')
PIC="{"+','.join(f"{k}:'{{{{ 'gat-quiz-{f}.webp' | asset_url }}}}'" for k,f in (('base','kitchen'),('frog','frog'),('white','white'),('lowfat','lowfat')))+"}"
k="{% if gat == 'quiz' %}{{ 'gat-quiz.css' | asset_url | stylesheet_tag }}"
l=one(l,k,"{% if gat == 'quiz' %}<script>var PIC="+PIC+";{% raw %}"+s('pick-ad-head.js')+"{% endraw %}</script>{% endif %}\n"+k,'layout head script')
(O/'layout').mkdir(exist_ok=True); (O/'layout/gat.liquid').write_text(l,encoding='utf-8')
g=(L/'assets/gat.js').read_text(encoding='utf-8')
g=one(g,"/(^|-)(l04|l05|s05)(-|$)/.test(campaign.utm_campaign || '')","window.gatAd && window.gatAd.promise === 'video'",'skip link')
g=one(g,"/* These ads promise the video, not a quiz. Their visitors also get a plain link straight to it. */","/* These ads (L04, L05, L22, S05 and their remarketing copies) promise the video. Their visitors also get a plain link straight to it. */",'skip note')
g=one(g,"screen: LAYOUT.screen };","screen: page === 'quiz' ? 'quiz-ad-match' : LAYOUT.screen, ad: window.gatAd ? window.gatAd.code : undefined, promise: window.gatAd ? window.gatAd.promise : undefined };",'view event')
g=one(g,"trackNow('gat_quiz_start');","trackNow('gat_quiz_start', window.gatAd ? { ad: window.gatAd.code, promise: window.gatAd.promise } : {});",'start event')
g=one(g,"        body.classList.add('past-first');","        body.classList.add('past-first');\n        body.setAttribute('data-q', cur + 1);",'question number')
(O/'assets/gat.js').write_text(g,encoding='utf-8')
for f in (H/'assets').glob('*.webp'): shutil.copy2(f,O/'assets'/f.name)
for f in sorted(O.rglob('*')):
    if f.is_file(): print(f.relative_to(O),f.stat().st_size)

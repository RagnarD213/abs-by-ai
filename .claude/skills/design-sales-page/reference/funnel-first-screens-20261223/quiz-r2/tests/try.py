"""Tap-through copies of the new quiz for the review page: same template, styles and pictures, no store code and no analytics."""
import h,re,shutil
O=h.O; L=O.parent.parent; T=L/'review/try'; T.mkdir(exist_ok=True)
for f in (O/'assets').glob('*.webp'): shutil.copy2(f,T/f.name)
shutil.copy2(L/'theme-live/assets/gat-logo-sixpackabs-logo-horizontal-gold.svg',T/'logo.svg')
css=(L/'theme-live/assets/gat-quiz.css').read_text()+'\n'+(O/'assets/gat-first-screen.css').read_text(); (T/'quiz.css').write_text(css+'\n.try-end{grid-area:1/1;font-size:19px;line-height:1.35;font-weight:600}.quiz-ask.ended .answers,.quiz-ask.ended .quiz-step,.quiz-ask.ended .quiz-skip{display:none}.quiz-ask.ended button{margin-top:16px;width:100%}\n')
m=(O/'templates/page.gat-quiz.liquid').read_text().replace("{% layout 'gat' %}",'').replace('{% raw %}','').replace('{% endraw %}','')
m=re.sub(r"\{\{ 'gat-logo[^']*' \| asset_url \}\}",'logo.svg',m); m=re.sub(r"\{\{ '([^']+)' \| asset_url \}\}",r'\1',m); m=re.sub(r'href="/pages[^"]*"','href="#"',m); assert '{{' not in m
Q=re.search(r'"quiz":(\[.*?\])',(O/'assets/gat.js').read_text()).group(1)
S='''<script>{const qs=%s;let cur=0,last=0;const $=s=>document.querySelector(s),b=document.body,ask=$('.quiz-ask'),skip=$('#quiz-skip');skip.hidden=gatAd.promise!=='video';
document.querySelectorAll('a').forEach(a=>a.addEventListener('click',e=>{e.preventDefault();if(a===skip)end()}));
function end(){ask.classList.add('ended');b.classList.add('past-first');ask.innerHTML='<p>'+(gatAd.promise==='video'&&cur<4?'On the real page, his video opens here.':'On the real page, his video opens here with his plan right under it.')+'</p><button class="answer" type="button">Start Over</button>';ask.querySelector('p').className='try-end';ask.querySelector('button').onclick=()=>location.reload()}
document.querySelectorAll('.answer').forEach(x=>x.addEventListener('click',()=>{const n=Date.now();if(n-last<350)return;last=n;if(++cur>=qs.length)return end();$('.answer[hidden]')?.removeAttribute('hidden');b.classList.add('past-first');b.dataset.q=cur+1;$('#question').textContent=qs[cur];$('#progress-label').textContent='Question '+(cur+1)+' of 4';$('.progress span').style.width=(cur+1)*25+'%%'}))}</script>'''%Q
for n,code,prom,pic in (('frog','l23','frog','frog'),('plan','l20','plan','kitchen'),('lowfat','l07','plan','lowfat'),('video','l04','video','white')):
    (T/f'{n}.html').write_text(f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Quiz preview, {n}</title><meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;650;700;750;800;850&display=swap"><link rel="stylesheet" href="quiz.css">
<script>window.gatAd={{code:'{code}',promise:'{prom}',src:'gat-quiz-{pic}.webp'}};var PIC={{base:'gat-quiz-kitchen.webp'}};</script></head>
<body data-gat="quiz">{m.strip()}{S}</body></html>''',encoding='utf-8')
print([f.name for f in sorted(T.iterdir())])

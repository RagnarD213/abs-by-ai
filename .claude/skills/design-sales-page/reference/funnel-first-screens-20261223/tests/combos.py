import asyncio,itertools,re,json
from playwright.async_api import async_playwright
from shotcfg import *
U='https://shop.sixpackabs.com/pages/great-again-t?preview_theme_id=197756453186&pb=0'
codes=[''.join(x) for x in itertools.product('yn','yns','yns','yns')]
async def main():
  async with async_playwright() as p:
    b=await p.webkit.launch(); out={}; bad=[]; q=list(codes)
    async def worker():
      c=await b.new_context(viewport={'width':390,'height':664},is_mobile=True,has_touch=True,user_agent=IUA)
      async def rt(r):
        u=r.request.url
        await (r.abort() if any(k in u for k in BLOCK) or 'youtube' in u or u.split('?')[0].endswith('.mp4') or ('/assets/' in u and '.jpg' in u and 'plan' not in u and 'food' not in u) else r.continue_())
      await c.route('**/*',rt); pg=await c.new_page(); await pg.goto(U,wait_until='domcontentloaded')
      while q:
        k=q.pop(0); await pg.evaluate("k=>sessionStorage.setItem('gat_plan',k)",k); await pg.reload(wait_until='domcontentloaded'); await pg.wait_for_selector('.plan')
        await pg.evaluate("()=>document.querySelectorAll('.plan img').forEach(i=>i.loading='eager')"); await pg.wait_for_timeout(500)
        d=await pg.evaluate("""()=>{const s=document.querySelector('.plan');return {h:s.querySelector('h2').innerText,said:s.querySelector('.plan-said').innerText,rows:[...s.querySelectorAll('.plan-rows li')].map(l=>[l.querySelector('h3').innerText,l.querySelector('p').innerText]),imgs:[...s.querySelectorAll('img')].map(i=>[i.src.split('/').pop().split('?')[0],i.naturalWidth]),btn:s.querySelector('.plan-go').innerText,h2:Math.round(s.getBoundingClientRect().height),over:document.documentElement.scrollWidth>innerWidth}}""")
        out[k]=d; t=json.dumps(d,ensure_ascii=False)
        if len(d['rows'])!=4 or 'undefined' in t or re.search('[—–]',t) or any(n==0 for _,n in d['imgs']) or d['over']: bad.append((k,d['imgs'],d['over'],len(d['rows'])))
      await c.close()
    await asyncio.gather(*[worker() for _ in range(5)])
    json.dump(out,open('combos.json','w'),ensure_ascii=False,indent=1)
    print(len(out),'combinations; problems:',bad[:5]); hs=[d['h2'] for d in out.values()]; print('plan height px',min(hs),max(hs))
    print('distinct first sentences',len({d['said'] for d in out.values()}),'distinct plans',len({json.dumps(d['rows']) for d in out.values()}))
    await b.close()
asyncio.run(main())

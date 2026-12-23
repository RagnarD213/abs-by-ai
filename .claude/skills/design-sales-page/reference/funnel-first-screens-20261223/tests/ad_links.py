import asyncio,json
from playwright.async_api import async_playwright
from shotcfg import *
R=[r for r in json.load(open('../rows.json')) if r['url']]; U={}
for r in R: U.setdefault(r['url'],[]).append(r['name'][:22] or r['id'])
async def one(b,u,names):
    c=await b.new_context(viewport=dict(width=390,height=664),is_mobile=True,has_touch=True,user_agent=AUA)
    async def rt(r): await (r.abort() if any(k in r.request.url for k in BLOCK) or r.request.resource_type in('image','media','font') else r.continue_())
    await c.route('**/*',rt); pg=await c.new_page()
    try:
        s=await pg.goto(u,wait_until='domcontentloaded',timeout=25000); await pg.wait_for_timeout(700)
        h=await pg.evaluate("()=>[document.body.dataset.gat||document.body.dataset.aag||'',(document.querySelector('#question,#quiz-q-heading')||document.querySelector('h1')||{innerText:''}).innerText.replace(/\\s+/g,' ').slice(0,60),!!document.querySelector('#player,#hero-player-btn'),(e=>e?!e.hidden:null)(document.querySelector('#quiz-skip'))]")
        print(s.status,pg.url.split('?')[0].replace('https://',''),h,'tags kept' if '?' not in u or all(x in pg.url for x in u.split('?')[1].split('&')) else 'TAGS '+pg.url[-60:],'|',names[0],'x%d'%len(names) if len(names)>1 else '',flush=True)
    except Exception as e: print('ERR',u[:90],str(e)[:120],flush=True)
    await c.close()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome',args=['--mute-audio']); s=asyncio.Semaphore(5)
        async def g(u,n):
            async with s: await one(b,u,n)
        await asyncio.gather(*[g(u,n) for u,n in U.items()]); await b.close()
asyncio.run(main())

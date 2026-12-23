import asyncio
from playwright.async_api import async_playwright
from shotcfg import *
J=[('great-again-t-quiz',(390,664)),('great-again-t-quiz',(750,390)),('great-again-t',(390,664)),('great-again-t',(750,390)),('greens',(390,664)),('greens',(750,390)),('greens-quiz',(390,664)),('greens-quiz',(750,390)),('great-again-t',(1440,900)),('great-again-t-quiz',(1440,900))]
async def one(b,p,vp):
    m=vp[0]<1000; c=await b.new_context(viewport=dict(width=vp[0],height=vp[1]),device_scale_factor=1.5 if m else 1,is_mobile=m,has_touch=m,**({'user_agent':AUA} if m else {}))
    er=[]
    async def rt(r): await (r.abort() if any(k in r.request.url for k in BLOCK) else r.continue_())
    await c.route('**/*',rt); pg=await c.new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:90])); bad=[]; pg.on('response',lambda r:bad.append((r.status,r.url[-60:])) if r.status>=400 else None)
    await pg.goto('https://shop.sixpackabs.com/pages/'+p+'?cb=look',wait_until='domcontentloaded'); await pg.wait_for_timeout(2600)
    v=await pg.evaluate("()=>[Shopify.theme.id,Shopify.theme.role,document.documentElement.scrollWidth>innerWidth,[...document.querySelectorAll('.answer,.quiz-answer-btn')].filter(e=>e.offsetParent).map(e=>e.getBoundingClientRect().bottom<=innerHeight).join()]")
    await pg.screenshot(path=f'shots/look-{p}-{vp[0]}.png'); print(p,vp,v,'errors',er,'bad',bad[:2],flush=True); await c.close()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome',args=['--mute-audio']); s=asyncio.Semaphore(4)
        async def g(*a):
            async with s: await one(b,*a)
        await asyncio.gather(*[g(*j) for j in J]); await b.close()
asyncio.run(main())

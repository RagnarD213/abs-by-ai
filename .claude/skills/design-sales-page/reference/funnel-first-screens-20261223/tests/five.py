import asyncio
from playwright.async_api import async_playwright
from shotcfg import *
CSS='/Users/danrrose/Projects/Claude/Projects/Abs By AI/Media/research/funnel-fix-20261223/src/aag-first-screen.css'
U='https://shop.sixpackabs.com/pages/greens-quiz?preview_theme_id=197756453186&pb=0'
async def one(b,vp,css,js,tag):
    c=await b.new_context(viewport=dict(width=vp[0],height=vp[1]),device_scale_factor=1.5,is_mobile=True,has_touch=True,user_agent=IUA)
    async def rt(r):
        u=r.request.url
        if '/assets/aag.js' in u and js: await r.fulfill(path=js,content_type='application/javascript')
        elif 'aag-first-screen.css' in u: await r.fulfill(path=css,content_type='text/css')
        elif any(k in u for k in BLOCK): await r.abort()
        else: await r.continue_()
    await c.route('**/*',rt); pg=await c.new_page(); await pg.goto(U,wait_until='domcontentloaded'); await pg.wait_for_timeout(1500); out=[]
    for q in range(1,5):
        m=await pg.evaluate("()=>{const a=[...document.querySelectorAll('.quiz-answer-btn')].filter(e=>e.offsetParent);const h=document.querySelector('.quiz-question').getBoundingClientRect();return [a.length,a.filter(e=>e.getBoundingClientRect().bottom<=innerHeight).length,Math.min(...a.map(e=>Math.round(e.getBoundingClientRect().height))),a.some(e=>e.scrollWidth>e.clientWidth+1),document.documentElement.scrollWidth>innerWidth]}")
        out.append(f'Q{q}: {m[1]}/{m[0]} answers visible, min {m[2]}px'+(' OVERFLOW' if m[3] or m[4] else ''))
        if q in(1,3): await pg.screenshot(path=f'shots/five-{tag}-{vp[0]}-q{q}.png')
        if q<4: await pg.locator('.quiz-answer-btn').first.tap(); await pg.wait_for_timeout(900); await pg.evaluate('scrollTo(0,0)')
    print(tag,vp,' | '.join(out),flush=True); await c.close()
async def main():
    async with async_playwright() as p:
        b=await p.webkit.launch(); J='comb-mine-first.js'
        await asyncio.gather(*[one(b,vp,css,js,t) for vp in ((750,390),(667,331),(832,428)) for css,js,t in (('aagfs-before.css',J,'old5'),(CSS,J,'new5'))],one(b,(750,390),CSS,None,'newlive'),one(b,(390,664),CSS,J,'upright'))
        await b.close()
asyncio.run(main())

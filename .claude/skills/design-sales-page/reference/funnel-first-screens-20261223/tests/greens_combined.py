import asyncio
from playwright.async_api import async_playwright
from shotcfg import *
P='preview_theme_id=197756453186&pb=0&gclid=TEST9&utm_campaign=ra99-s04'
async def one(b,vp,comb):
    c=await b.new_context(viewport=dict(width=vp[0],height=vp[1]),is_mobile=True,has_touch=True,user_agent=AUA); er=[]
    async def rt(r):
        u=r.request.url
        if '/assets/aag.js' in u and comb: await r.fulfill(path='comb-mine-first.js',content_type='application/javascript')
        elif any(k in u for k in BLOCK): await r.abort()
        else: await r.continue_()
    await c.route('**/*',rt); pg=await c.new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:120]))
    await pg.goto('https://shop.sixpackabs.com/pages/greens-quiz?'+P,wait_until='domcontentloaded'); await pg.wait_for_timeout(1200)
    for q in range(4): await pg.locator('.quiz-answer-btn').first.tap(); await pg.wait_for_timeout(900)
    print(comb,vp,pg.url[:110],await pg.evaluate("()=>[(document.querySelector('#quiz-step-label')||{}).textContent,document.body.dataset.aag]"),er[:3],flush=True); await pg.wait_for_selector('#hero-player-btn',timeout=8000); await pg.wait_for_timeout(2500)
    under=await pg.evaluate("()=>{const v=document.querySelector('#hero-player-btn').getBoundingClientRect();const els=[...document.querySelectorAll('main section, main > div')].filter(e=>e.offsetParent&&e.getBoundingClientRect().top>=v.bottom-5).sort((a,b)=>a.getBoundingClientRect().top-b.getBoundingClientRect().top);const n=els[0];return n?(n.id+'.'+n.className+' | '+n.innerText.slice(0,60).replace(/\\s+/g,' ')+' | gap '+Math.round(n.getBoundingClientRect().top-v.bottom)+' | attr '+JSON.stringify(__aag.getAttribution()).slice(0,140)):''}")
    await pg.screenshot(path=f'shots/comb-{vp[0]}-{int(comb)}.png'); await pg.locator('.sound-box-btn').first.tap(force=False) if vp[0]>vp[1] else await pg.tap('#hero-player-btn'); await pg.wait_for_timeout(4500)
    y=await pg.evaluate("()=>{const f=document.querySelector('.yt-box iframe');const y=f&&YT.get(f.id);return y?[y.getPlayerState(),y.isMuted(),Math.round(y.getCurrentTime()*10)/10]:null}")
    print('combined' if comb else 'mine only',vp,'| tags',('gclid=TEST9' in pg.url),'| under video:',under,'| player',y,'| errors',er[:2],flush=True); await c.close()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome',args=['--mute-audio'])
        await asyncio.gather(one(b,(390,664),True),one(b,(750,390),True),one(b,(750,390),False)); await b.close()
asyncio.run(main())

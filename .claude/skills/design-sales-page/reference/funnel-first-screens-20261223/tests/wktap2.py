import asyncio,time
from playwright.async_api import async_playwright
from shotcfg import *
APP='Mozilla/5.0 (iPhone; CPU iPhone OS 18_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 Safari/604.1'
P='?preview_theme_id=197756453186&pb=0'
async def one(b,p,sel,at,vp):
    c=await b.new_context(viewport=dict(width=vp[0],height=vp[1]),device_scale_factor=2,is_mobile=True,has_touch=True,user_agent=APP)
    async def rt(r): await (r.abort() if any(k in r.request.url for k in BLOCK) else r.continue_())
    await c.route('**/*',rt); pg=await c.new_page(); await pg.goto('https://shop.sixpackabs.com/pages/'+p+P,wait_until='commit'); await pg.wait_for_selector(sel,state='visible'); await pg.wait_for_timeout(int(at*1000)); t=time.time(); await pg.tap(sel); last='';r=[]
    while time.time()-t<18:
        v=await pg.evaluate("""()=>{const f=document.querySelector('.yt-box iframe');const y=window.YT&&YT.get&&f&&YT.get(f.id);const b=document.querySelector('#soundBox,#hero-player-btn');return [(y&&y.getPlayerState?y.getPlayerState()+(y.isMuted()?' muted':' SOUND'):'no player')+' | '+(b&&b.offsetParent?b.innerText.replace(/\\s+/g,' ').trim():'gone'),y&&y.getCurrentTime?y.getCurrentTime():0]}""")
        if v[0]!=last: r.append(f'{time.time()-t:.1f}s {v[0]}'); last=v[0]
        if 'SOUND' in v[0] and v[1]>4.5: break
        if 'is ready' in v[0] and not any('2nd' in x for x in r): await pg.wait_for_timeout(600); await pg.tap(sel); r.append(f'2nd tap {time.time()-t:.1f}s')
        await pg.wait_for_timeout(250)
    await pg.screenshot(path=f'shots/wk-{p}-{vp[0]}.png'); print(p,vp,f'tap at {at}s:',' > '.join(r),f'| film {v[1]:.1f}s',flush=True); await c.close()
async def main():
    async with async_playwright() as p:
        b=await p.webkit.launch()
        for J in ([('great-again-t','#soundBox',.1,(390,664)),('great-again-t','#soundBox',.1,(750,390)),('greens','#hero-player-btn',.1,(390,664))],[('great-again-t','#soundBox',3,(390,664)),('greens','#hero-player-btn',3,(390,664))]):
            await asyncio.gather(*[one(b,*j) for j in J])
        await b.close()
asyncio.run(main())

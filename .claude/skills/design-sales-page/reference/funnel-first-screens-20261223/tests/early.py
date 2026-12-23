import asyncio
from playwright.async_api import async_playwright
from shotcfg import *
import flow
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(channel='chrome',args=['--mute-audio'])
    ev,er=[],[]; c,pg=await flow.ctx(b,(390,664),ev,er,wk=False); cdp=await c.new_cdp_session(pg)
    await cdp.send('Network.enable'); await cdp.send('Network.emulateNetworkConditions',dict(offline=False,downloadThroughput=2e5,uploadThroughput=1e5,latency=300))
    await pg.goto(flow.B+'great-again-t-quiz?'+flow.P,wait_until='commit'); await pg.wait_for_selector('.answer',state='visible')
    print('script ready when tapped:',await pg.evaluate("()=>window.__early")); await pg.tap('.answer >> nth=0')
    for i in range(6):
        await pg.wait_for_timeout(700); print(await pg.inner_text('#progress-label'),'|',await pg.evaluate("()=>String(window.__early)"),'|',[e for e,_ in ev if e[0]!='$'])
    # upsell pages of the Greens funnel share the player
    for n in (1,2,3,4):
        ev,er=[],[]; c2,g=await flow.ctx(b,(390,664),ev,er,wk=False); await g.goto(flow.B+f'greens-offer-{n}?'+flow.P,wait_until='domcontentloaded'); await g.wait_for_timeout(2500)
        st=await g.evaluate("()=>{const s=document.querySelector('.player-stage');return [location.pathname,!!s,s&&s.getAttribute('data-mp4')||'' ,!!document.querySelector('.yt-box iframe')]}"); print(n,st)
        if st[1]:
            await g.tap('.player-stage'); await g.wait_for_timeout(5000)
            print('   ',await g.evaluate("()=>{const f=document.querySelector('.yt-box iframe');const y=f&&YT.get(f.id);return y?[y.getPlayerState(),y.isMuted(),y.getCurrentTime()]:'none'}"),er[:2]); await g.screenshot(path=f'shots/up-{n}.png')
        await c2.close()
    await b.close()
asyncio.run(main())

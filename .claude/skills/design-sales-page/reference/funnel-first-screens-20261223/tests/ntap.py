# does the video actually play after a tap at T seconds, on a normal phone connection? audio device muted
import asyncio,sys
from playwright.async_api import async_playwright
from shotcfg import *
U='https://shop.sixpackabs.com/pages/'
NET={'4G':(9e6/8,170),'slow4G':(1.6e6/8,300)}
async def one(b,p,sel,n,at,vp=(390,690)):
    c=await b.new_context(viewport=dict(width=vp[0],height=vp[1]),device_scale_factor=1,is_mobile=True,has_touch=True,user_agent=AUA)
    pg=await c.new_page(); cdp=await c.new_cdp_session(pg)
    await cdp.send('Network.enable'); await cdp.send('Network.setBlockedURLs',{'urls':['*posthog.com*','*googletagmanager*','*monorail*','*doubleclick*']})
    await cdp.send('Network.emulateNetworkConditions',dict(offline=False,downloadThroughput=NET[n][0],uploadThroughput=NET[n][0]/2,latency=NET[n][1]))
    await cdp.send('Emulation.setCPUThrottlingRate',{'rate':4})
    await pg.goto(U+p+'?preview_theme_id=197756453186&pb=0',wait_until='commit')
    await pg.wait_for_selector(sel,state='visible'); await pg.wait_for_timeout(int(at*1000))
    import time; t0=time.time(); await pg.tap(sel); r=[]; last=''
    while time.time()-t0<26:
        await pg.wait_for_timeout(350)
        v=await pg.evaluate("""()=>{const f=document.querySelector('.yt-box iframe');const y=window.YT&&YT.get&&f&&YT.get(f.id);const S={'-1':'unstarted',0:'ended',1:'PLAYING',2:'PAUSED',3:'buffering',5:'cued'};
          const b=document.querySelector('#soundBox,#hero-player-btn');const st=!y||!y.getPlayerState?'no player':S[y.getPlayerState()]+(y.isMuted()?' muted':' SOUND');
          return [(window.__gatPlayer?__gatPlayer.phase()+' | ':'')+st+' | prompt: '+(b&&b.offsetParent&&getComputedStyle(b).opacity!='0'?b.innerText.replace(/\\s+/g,' ').trim():'gone'),y&&y.getCurrentTime?y.getCurrentTime():0]}""")
        if v[0]!=last: r.append(f"{time.time()-t0:4.1f}s {v[0]}"); last=v[0]
        if 'SOUND' in v[0] and v[1]>5: break
    await pg.screenshot(path=f'shots/ntap-{p}-{n}-{at}-{vp[0]}.png')
    print(f"## {p} {n} {vp} tap {at}s after prompt\n   "+"\n   ".join(r)+f"\n   film at {v[1]:.1f}s",flush=True)
    await c.close()
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(channel='chrome',args=['--mute-audio','--autoplay-policy=document-user-activation-required'])
        sem=asyncio.Semaphore(3)
        async def g(*a):
            async with sem:
                try: await asyncio.wait_for(one(b,*a),58)
                except Exception as e: print(a,'ERR',type(e).__name__,str(e)[:160],flush=True)
        J=[]
        for p,q in (('great-again-t','#soundBox'),('greens','#hero-player-btn')):
            J+=[(p,q,'4G',.4),(p,q,'4G',4),(p,q,'slow4G',.4),(p,q,'slow4G',3),(p,q,'4G',2,(750,390)),(p,q,'slow4G',.4,(750,390))]
        J+=[('greens-upgrade','.player-stage','4G',.4),('greens-upgrade','.player-stage','4G',3)] if 0 else []
        J=[j for j in J if sys.argv[1] in j[0]][int(sys.argv[2]):int(sys.argv[3])]
        await asyncio.gather(*[g(*j) for j in J])
        await b.close()
asyncio.run(main())

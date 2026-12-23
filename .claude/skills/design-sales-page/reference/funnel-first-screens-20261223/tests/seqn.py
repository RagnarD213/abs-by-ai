import asyncio,sys,time
from playwright.async_api import async_playwright
from PIL import Image,ImageDraw
from shotcfg import *
async def one(b,url,sel,tag,vp):
    c=await b.new_context(viewport=dict(width=vp[0],height=vp[1]),device_scale_factor=1,is_mobile=True,has_touch=True,user_agent=AUA)
    async def rt(r): await (r.abort() if any(k in r.request.url for k in BLOCK) else r.continue_())
    await c.route('**/*',rt); pg=await c.new_page(); await pg.goto(url,wait_until='commit'); fr=[]
    await pg.wait_for_selector(sel,state='visible'); t0=time.time()
    for s in (0.3,1.5,3.5):
        await asyncio.sleep(max(0,s-(time.time()-t0))); await pg.screenshot(path=f'shots/sq.{tag}.{len(fr)}.png'); fr.append(f'open +{s}s')
    await pg.tap(sel); t0=time.time()
    for s in (0.3,0.9,1.6,2.6,3.6,4.6,6.0):
        await asyncio.sleep(max(0,s-(time.time()-t0))); await pg.screenshot(path=f'shots/sq.{tag}.{len(fr)}.png'); fr.append(f'tap +{time.time()-t0:.1f}s')
    ims=[Image.open(f'shots/sq.{tag}.{i}.png').convert('RGB') for i in range(len(fr))]; w=300 if vp[0]<vp[1] else 420; h=round(ims[0].height*w/ims[0].width)
    n=10 if vp[0]<vp[1] else 5; rows=(len(ims)+n-1)//n; s=Image.new('RGB',((w+6)*n,(h+18)*rows),'white'); d=ImageDraw.Draw(s)
    for i,(im,l) in enumerate(zip(ims,fr)): x,y=(i%n)*(w+6),(i//n)*(h+18); d.text((x+4,y+3),l,fill='black'); s.paste(im.resize((w,h)),(x,y+18))
    s.save(f'seqn-{tag}.png'); await c.close()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome',args=['--mute-audio']); B='https://shop.sixpackabs.com/pages/'; P='?preview_theme_id=197756453186&pb=0'
        await asyncio.gather(one(b,B+'great-again-t'+P,'#soundBox','new-up',(390,664)),one(b,B+'great-again-t'+P,'#soundBox','new-side',(750,390)),one(b,B+'great-again-t','#soundBox','old-up',(390,664)))
        await b.close()
asyncio.run(main())

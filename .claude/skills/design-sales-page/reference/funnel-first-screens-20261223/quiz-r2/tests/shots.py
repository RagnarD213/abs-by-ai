import h; from playwright.sync_api import sync_playwright; from PIL import Image; import io,sys
V=h.O.parent.parent/'review/img'
def save(pg,n,w): 
    im=Image.open(io.BytesIO(pg.screenshot())).convert('RGB'); im.resize((w,round(im.height*w/im.width)),Image.LANCZOS).save(V/f'{n}.jpg',quality=80,optimize=True,progressive=True)
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--mute-audio'])
    for new,n,ad,w,hh,out,clicks in ((0,'q2-now-up','frog',390,664,780,0),(0,'q2-now-side','frog',750,390,1300,0),(0,'q2-now-desk','frog',1200,750,1300,0),(1,'q2-new-up','frog',390,664,780,0),(1,'q2-new-side','frog',750,390,1300,0),(1,'q2-new-desk','frog',1200,750,1300,0),(1,'q2-new-q3','frog',390,664,780,2),(1,'q2-new-video','video',390,664,780,0),(1,'q2-new-plan','plan',390,664,780,0),(1,'q2-new-lowfat','lowfat',390,664,780,0)):
        c=h.ctx(b,w,hh,new=bool(new),fast=True,mobile=w<1000); pg=c.new_page(); pg.goto(h.QUIZ+h.AD[ad],wait_until='load'); pg.wait_for_timeout(600)
        for i in range(clicks): pg.locator('.answer').first.click(); pg.wait_for_timeout(420)
        save(pg,n,out); c.close()
    b.close()

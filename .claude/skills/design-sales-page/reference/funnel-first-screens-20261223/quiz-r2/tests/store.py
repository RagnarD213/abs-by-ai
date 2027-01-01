"""The quiz exactly as the store serves it (no local files). python3 store.py <theme id> [preview]"""
import h,sys,re; from playwright.sync_api import sync_playwright
T=sys.argv[1]; pv='&preview_theme_id='+T+'&pb=0' if 'preview' in sys.argv else ''; bad=0
W={'frog':('frog','Fight Back With A Plan Built For You',False),'video':('white','Answer 4 Quick Questions And Your Free Video Starts',True),'lowfat':('lowfat','Get Your Personalized Plan To Boost Your T',False),'plan':('kitchen','Get Your Personalized Plan To Boost Your T',False),'none':('kitchen','Get Your Personalized Plan To Boost Your T',False)}
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--mute-audio'])
    for ad,w,hh in (('frog',390,664),('video',390,664),('lowfat',412,700),('plan',750,390),('none',1200,750)):
        er=[]; c=h.ctx(b,w,hh,new=False,mobile=w<1000); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e)[:100]))
        q=h.AD[ad]; r=pg.goto(h.QUIZ+q+(pv if q else pv.replace('&','?',1)),wait_until='domcontentloaded'); pg.wait_for_function('window.gatAd',timeout=12000); pg.wait_for_timeout(1500)
        g=pg.evaluate("[Shopify.theme.id+'',document.querySelector('#hero-pic').src.match(/gat-quiz-(\\w+)/)[1],document.querySelector('#hero-head').textContent,!document.querySelector('#quiz-skip').hidden,document.querySelector('#hero-pic').naturalWidth,document.documentElement.scrollWidth-innerWidth,[...document.querySelectorAll('.answer:not([hidden])')].every(a=>a.getBoundingClientRect().bottom<=innerHeight),/Liquid error/.test(document.documentElement.outerHTML),getComputedStyle(document.querySelector('#question')).fontFamily.slice(0,10)]")
        pg.locator('.answer').first.click(); pg.wait_for_timeout(450); q2=pg.locator('#progress-label').inner_text()
        ok=r.status==200 and g[0]==T and (g[1],g[2],g[3])==W[ad] and g[4]==860 and g[5]<=0 and g[6] and not g[7] and q2=='Question 2 of 4' and not er; bad+=not ok
        print('ok ' if ok else 'BAD',ad,f'{w}x{hh}',g,q2,er); pg.screenshot(path=f"shots/store-{'pv' if pv else 'live'}-{ad}.png"); c.close()
    b.close()
print('bad',bad); sys.exit(1 if bad else 0)

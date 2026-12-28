import json,h; from playwright.sync_api import sync_playwright
L=json.load(open(h.O.parent/'tests/quiz-links.json'))
WANT={'l04':('white','video'),'l05':('kitchen','video'),'l22':('kitchen','video'),'s05':('kitchen','video'),'l23':('frog','frog'),'s21':('frog','frog'),'l07':('lowfat','plan'),'l17':('kitchen','plan'),'l20':('kitchen','plan'),'s11':('kitchen','plan')}
import re
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--mute-audio']); bad=0
    for n,u in L+[['no ad',h.QUIZ],['unknown',h.QUIZ+'?utm_campaign=something-else']]:
        m=re.search(r'gat-([ls]\d\d)',n); w=WANT[m.group(1)] if m else ('kitchen','plan')
        c=h.ctx(b,390,664,fast=True); pg=c.new_page(); pg.goto(u,wait_until='domcontentloaded'); pg.wait_for_function('window.gatAd'); pg.wait_for_timeout(250)
        g=pg.evaluate("[document.querySelector('#hero-pic').src.match(/gat-quiz-(\\w+)/)[1],gatAd.promise,!document.querySelector('#quiz-skip').hidden,document.querySelector('#hero-head').textContent,document.querySelector('#hero-pic').naturalWidth]")
        ok=(g[0],g[1])==w and g[2]==(w[1]=='video') and g[4]==860; bad+=not ok; print('ok ' if ok else 'BAD',n,g); c.close()
    b.close(); print('bad',bad,'of',len(L)+2)

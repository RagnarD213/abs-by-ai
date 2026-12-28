import sys; from playwright.sync_api import sync_playwright; import h
from concurrent.futures import ThreadPoolExecutor
S=[(390,664),(390,797),(412,700),(375,548),(320,568),(440,860),(750,390),(832,428),(667,331),(740,300),(1200,750),(1470,752),(768,1024)]
MEAS='''()=>{const o={},H=innerHeight,W=innerWidth,b=e=>{const r=e.getBoundingClientRect();return [Math.round(r.left),Math.round(r.top),Math.round(r.right),Math.round(r.bottom)]};
const v=[...document.querySelectorAll('.answer:not([hidden]),#question,.hero-head,.hero-line,#quiz-skip:not([hidden]),#progress-label')].filter(e=>e.offsetParent);const bad=v.filter(e=>{const r=e.getBoundingClientRect();return r.bottom>H+.5||r.top<-.5||r.right>W+.5||r.left<-.5||e.scrollWidth>e.clientWidth+1}).map(e=>(e.id||e.className||e.textContent)+b(e));
o.bad=bad;o.sx=document.documentElement.scrollWidth-W;o.pic=b(document.querySelector('.hero-frame'));o.yes=b(document.querySelector('.answer'));o.h=v.map(e=>e.offsetHeight);return o}'''
def run(sz):
    out=[]; w,hh=sz
    with sync_playwright() as p:
        b=p.chromium.launch(channel='chrome',args=['--mute-audio'])
        for ad in ('frog','video'):
            c=h.ctx(b,w,hh,mobile=w<1000,fast=True); pg=c.new_page(); pg.goto(h.QUIZ+h.AD[ad],wait_until='domcontentloaded'); pg.wait_for_function('window.gatAd&&document.fonts.ready.then(()=>true)'); pg.wait_for_timeout(500)
            ys=[]
            for q in range(4):
                m=pg.evaluate(MEAS); ys.append((m['yes'][1],m['pic'][3]-m['pic'][1]))
                if m['bad'] or m['sx']>0: out.append(f'  BAD {ad} q{q+1} {m["bad"]} sx{m["sx"]}')
                pg.screenshot(path=f'shots/{w}x{hh}-{ad}-q{q+1}.png')
                if q<3: pg.locator('.answer').first.click(); pg.wait_for_timeout(420)
            out.append(f'{w}x{hh} {ad}: Yes top / picture height by question {ys}'); c.close()
        b.close()
    return '\n'.join(out)
if __name__=='__main__':
    import os; os.chdir(h.O.parent); os.makedirs('shots',exist_ok=True)
    with ThreadPoolExecutor(4) as x:
        for r in x.map(run,S): print(r)

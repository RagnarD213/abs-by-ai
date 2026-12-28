import h; from playwright.sync_api import sync_playwright; import fit
with sync_playwright() as p:
    b=p.webkit.launch(); n=0; bad=0
    for w,hh in ((390,664),(375,548),(440,860),(750,390),(667,331)):
        for ad in ('frog','video'):
            c=h.ctx(b,w,hh,fast=True); pg=c.new_page(); pg.goto(h.QUIZ+h.AD[ad],wait_until='domcontentloaded'); pg.wait_for_function('window.gatAd'); pg.wait_for_timeout(450); ys=[]
            for q in range(4):
                m=pg.evaluate(fit.MEAS); n+=1; ys.append(m['yes'][1]); bad+=bool(m['bad'] or m['sx']>0)
                if m['bad']: print('BAD',w,hh,ad,q+1,m['bad'])
                if q==0: pg.screenshot(path=f'shots/wk-{w}x{hh}-{ad}.png')
                if q<3: pg.locator('.answer').first.tap(); pg.wait_for_timeout(400)
            print('webkit',w,hh,ad,'Yes top',ys); c.close()
    b.close(); print('checked',n,'bad',bad)

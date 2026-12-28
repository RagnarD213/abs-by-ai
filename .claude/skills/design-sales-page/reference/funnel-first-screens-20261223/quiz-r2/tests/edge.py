"""The things that broke before: a tap before the script arrives, a double tap, Back from the video page, the menu, plan and low-fat looks."""
import h,re; from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--mute-audio'])
    # early tap: gat.js held back 2 s
    c=h.ctx(b,390,664,fast=True); held=[]; js=(h.O/'assets/gat.js').read_bytes()
    pg=c.new_page(); import time
    pg.route(re.compile(r'/assets/gat\.js'),lambda r:(pg.wait_for_timeout(0),held.append(r)))
    pg.goto(h.QUIZ+h.AD['frog'],wait_until='commit'); pg.wait_for_selector('.answer'); pg.wait_for_timeout(600); pg.locator('.answer').first.tap(); pg.wait_for_timeout(500)
    for r in held: r.fulfill(body=js,content_type='application/javascript')
    pg.wait_for_timeout(700); print('early tap counted:',pg.locator('#progress-label').inner_text()); c.close()
    # double tap counts once
    c=h.ctx(b,390,664,fast=True); pg=c.new_page(); pg.goto(h.QUIZ+h.AD['frog'],wait_until='load'); pg.wait_for_timeout(400); pg.locator('.answer').first.dblclick(); pg.wait_for_timeout(300); print('double tap:',pg.locator('#progress-label').inner_text())
    # menu opens over the picture and its links can be reached
    pg.locator('.menu summary').click(); pg.wait_for_timeout(200); bx=pg.locator('.menu nav').bounding_box(); top=pg.evaluate("()=>{const r=document.querySelector('.menu nav a:nth-child(3)').getBoundingClientRect();return document.elementFromPoint(r.left+20,r.top+r.height/2).textContent}"); print('menu',bx,'on top:',top); pg.screenshot(path='shots/menu.png'); c.close()
    # Back from the video page, then change the last answer
    c=h.ctx(b,390,664); pg=c.new_page(); pg.goto(h.QUIZ+h.AD['video'],wait_until='domcontentloaded'); pg.wait_for_function('window.gatAd'); pg.wait_for_timeout(700)
    for i in range(4): pg.locator('.answer').first.click(); pg.wait_for_timeout(430)
    pg.wait_for_url(re.compile(r'/pages/great-again-t(\?|$)')); pg.wait_for_timeout(1200); pg.go_back(wait_until='domcontentloaded'); pg.wait_for_timeout(1500)
    print('after Back:',pg.locator('#progress-label').inner_text(),'|',pg.locator('#hero-head').inner_text().replace('\n',' '),'| picture',pg.evaluate("document.querySelector('#hero-pic').naturalWidth"))
    pg.get_by_role('button',name='No',exact=True).click(); pg.wait_for_timeout(1500); print('then No ->',pg.url[:60],pg.locator('#progress-label').inner_text() if 'quiz' in pg.url else pg.evaluate("sessionStorage.getItem('gat_plan')")); c.close()
    for ad,w,hh in (('plan',390,664),('lowfat',390,664),('video5',390,664),('plan',750,390)):
        c=h.ctx(b,w,hh,fast=True); pg=c.new_page(); pg.goto(h.QUIZ+h.AD[ad],wait_until='load'); pg.wait_for_timeout(600); pg.screenshot(path=f'shots/{ad}-{w}.png'); c.close()
    b.close()

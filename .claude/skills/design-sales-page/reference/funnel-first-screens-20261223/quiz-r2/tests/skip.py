"""Live page: how soon after the page appears can he tap the video link and still be counted?"""
import h,re; from concurrent.futures import ThreadPoolExecutor; from playwright.sync_api import sync_playwright; import path as P
def run(ms):
    log=[]
    with sync_playwright() as p:
        b=p.chromium.launch(channel='chrome',args=['--mute-audio']); c=h.ctx(b,390,797,log=log,user_agent=P.UA); c.add_init_script("Object.defineProperty(navigator,'webdriver',{get:()=>false})"); pg=c.new_page()
        pg.goto(h.QUIZ+h.AD['video'],wait_until='domcontentloaded'); pg.wait_for_function('window.gatAd'); pg.wait_for_timeout(ms); ready=pg.evaluate("!!(window.posthog&&posthog.__loaded)"); pg.locator('#quiz-skip').click(); pg.wait_for_url(re.compile(r'/pages/great-again-t(\?|$)'),timeout=20000); pg.wait_for_timeout(2500)
        n=[x['event'] for x in P.ev(log) if x['event'].startswith('gat_quiz')]; b.close()
    return ms,'tracking ready' if ready else 'tracking not loaded yet',n
if __name__=='__main__':
    with ThreadPoolExecutor(2) as x:
        for r in x.map(run,(700,700,1500,1500,3000,3000)): print(*r)

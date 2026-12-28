"""Quiz to order page on the real store, new quiz files swapped in locally. Stops before payment. Analytics caught, never sent."""
import h,json,gzip,base64,urllib.parse,re,sys
from concurrent.futures import ThreadPoolExecutor
from playwright.sync_api import sync_playwright
UA='Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148'
UD='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36'
RUNS=[('frog upright all yes','frog',390,664,'yyyy'),('remarketing L04 sideways mixed','video',750,390,'ynsy'),('L20 upright no then not sure','plan',412,700,'nsss'),('L07 computer all no','lowfat',1200,750,'nnnn'),('L04 upright video link','video',390,797,'skip')]
def ev(reqs):
    o=[]
    for r in reqs:
        b=r.post_data_buffer or b''
        try: t=gzip.decompress(b).decode()
        except Exception: t=b.decode('utf-8','ignore')
        if t.startswith('data='): t=base64.b64decode(urllib.parse.unquote(t[5:])).decode('utf-8','ignore')
        try: d=json.loads(t)
        except Exception: continue
        for e in (d if isinstance(d,list) else d.get('batch',[d])):
            if isinstance(e,dict) and e.get('event'): o.append(e)
    return o
def run(a):
    n,ad,w,hh,ans=a; log=[]; errs=[]
    with sync_playwright() as p:
        b=p.chromium.launch(channel='chrome',args=['--mute-audio']); c=h.ctx(b,w,hh,mobile=w<1000,log=log,user_agent=UA if w<1000 else UD); c.add_init_script("Object.defineProperty(navigator,'webdriver',{get:()=>false})"); pg=c.new_page(); pg.on('pageerror',lambda e:errs.append(str(e)[:120]))
        pg.goto(h.QUIZ+h.AD[ad],wait_until='domcontentloaded'); pg.wait_for_function('window.gatAd'); pg.wait_for_timeout(700)
        if ans=='skip': pg.locator('#quiz-skip').click()
        else:
            for ch in ans: pg.locator('.answer',has_text={'y':'Yes','n':'No','s':'Not Sure'}[ch]).first.click() if ch!='n' else pg.get_by_role('button',name='No',exact=True).click(); pg.wait_for_timeout(430)
        pg.wait_for_url(re.compile(r'/pages/great-again-t(\?|$)'),timeout=20000); pg.wait_for_timeout(1800)
        plan=pg.evaluate("sessionStorage.getItem('gat_plan')"); rows=pg.locator('.plan-rows li').count(); url=pg.url
        pg.goto(re.sub(r'\?.*','',url)+'?offer=1',wait_until='domcontentloaded'); pg.wait_for_timeout(1200)
        href=pg.evaluate("[...document.querySelectorAll('a[href*=\"great-again-t-order\"],a[href*=\"order\"]')].map(a=>a.href)[0]||''")
        e=ev(log); names=[x['event'] for x in e if x['event'].startswith('gat_')]
        view=[x['properties'] for x in e if x['event']=='gat_quiz_view'][:1]; st=[x['properties'] for x in e if x['event']=='gat_quiz_start'][:1]
        leak=[x['event'] for x in e if x['event'].startswith('gat_quiz') and any(k in x['properties'] for k in ('answer','answers','plan','value'))]
        txt=[x['properties'].get('$el_text') for x in e if x['event']=='$autocapture' and x['properties'].get('$el_text') in ('Yes','No','Not Sure')]
        b.close()
    v=view[0] if view else {}
    return (f"{n}: plan {plan} rows {rows} | tags kept {'gclid' in url or 'utm_campaign' in url} | order link {'yes' if href else 'NO'} | view ad={v.get('ad')} promise={v.get('promise')} screen={v.get('screen')} layout={v.get('layout')} | start ad={(st or [{}])[0].get('ad')} | events {sorted(set(names))} | answers in analytics {leak+txt} | page errors {errs}")
if __name__=='__main__':
    with ThreadPoolExecutor(3) as x:
        for r in x.map(run,RUNS): print(r)

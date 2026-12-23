# full quiz-to-order runs on the preview theme. PostHog is answered locally, so nothing reaches the real records.
import asyncio,json,sys,gzip,base64,urllib.parse,re
from playwright.async_api import async_playwright
from shotcfg import *
P='preview_theme_id=197756453186&pb=0'; B='https://shop.sixpackabs.com/pages/'
TAGS='gclid=TESTCLICK123&utm_source=google&utm_medium=cpc&utm_campaign=ra99-l04-r1&utm_content=c1'
NOPH=[b for b in BLOCK if b!='posthog.com']
def dec(req):
    d=req.post_data_buffer or b''
    for f in (lambda:gzip.decompress(d),lambda:base64.b64decode(urllib.parse.parse_qs(d.decode())['data'][0]),lambda:d):
        try:
            j=json.loads(f()); j=j if isinstance(j,list) else j.get('batch',[j]); return j
        except Exception: pass
    return []
async def ctx(b,vp,ev,errs,ua=None,wk=True):
    c=await b.new_context(viewport=dict(width=vp[0],height=vp[1]),device_scale_factor=1,is_mobile=vp[0]<1000,has_touch=vp[0]<1000,user_agent=ua or (IUA if wk and vp[0]<1000 else AUA if vp[0]<1000 else 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36'))
    await c.add_init_script("Object.defineProperty(navigator,'webdriver',{get:()=>false})")
    async def rt(r):
        u=r.request.url
        if 'posthog.com' in u and '/static/' not in u and r.request.method=='POST':
            for e in dec(r.request):
                if e.get('event') and e['event'][0]!='$' or e.get('event')=='$pageview': ev.append((e['event'],{k:v for k,v in e.get('properties',{}).items() if not k.startswith('$') and k not in('token','distinct_id')}))
            await r.fulfill(status=200,content_type='application/json',body='{"status":1,"featureFlags":{},"supportedCompression":["gzip-js"]}')
        elif any(k in u for k in NOPH) or 'clarity.ms' in u: await r.abort()
        else: await r.continue_()
    await c.route('**/*',rt); pg=await c.new_page()
    pg.on('pageerror',lambda e:errs.append('PAGEERR '+str(e)[:140]))
    pg.on('console',lambda m:errs.append(m.text[:140]) if m.type=='error' and not re.search('ERR_FAILED|Failed to load|shop.app|post message|Beacon|due to access control|blocked by|Refused to apply a stylesheet',m.text) else None)
    return c,pg
async def answer(pg,seq,mobile):
    out=[]
    for a in seq:
        q=await pg.inner_text('#question'); t={'y':'Yes','n':'No','s':'Not Sure'}[a]
        vis=await pg.eval_on_selector_all('.answer','e=>e.filter(x=>x.offsetParent).map(x=>x.textContent.trim())')
        out.append((q,vis)); await pg.wait_for_timeout(420)
        s=pg.locator('.answer',has_text=re.compile('^\\s*'+t+'\\s*$',re.I)).first
        await (s.tap() if mobile else s.click())
    return out
async def run(b,name,seq,vp,wk,extra=''):
    ev,errs=[],[]; c,pg=await ctx(b,vp,ev,errs,wk=wk); R=[name]
    try:
        await pg.goto(f'{B}great-again-t-quiz?{P}&{TAGS}{extra}',wait_until='domcontentloaded'); await pg.wait_for_timeout(1500)
        qs=await answer(pg,seq,vp[0]<1000)
        R.append('Q1 choices '+'/'.join(qs[0][1])+' Q2 '+'/'.join(qs[1][1]))
        if 'plan=screen' in extra:
            await pg.wait_for_selector('.has-plan .plan'); R.append('plan screen shown'); await pg.screenshot(path=f'shots/fl-{name}-screen.png'); 
            await pg.click('.plan-go')
        await pg.wait_for_url('**/great-again-t?**',wait_until='domcontentloaded',timeout=15000); await pg.wait_for_selector('.plan'); u=pg.url
        R.append('tags kept' if all(x in u for x in TAGS.split('&')) else 'TAGS LOST '+u)
        R.append('H1 first: '+await pg.inner_text('.plan h2')); R.append('answers in address: '+str('gat_plan' in u or 'yyyy' in u))
        below=await pg.evaluate("()=>document.querySelector('section.hero').nextElementSibling.classList.contains('plan')"); R.append('plan right under video: '+str(below))
        await pg.evaluate("()=>document.querySelector('.plan').scrollIntoView()"); await pg.wait_for_timeout(900)
        await pg.reload(wait_until='domcontentloaded'); await pg.wait_for_timeout(500); R.append('after refresh plan: '+str(await pg.locator('.plan').count()))
        if name.endswith('back'):
            await pg.go_back(wait_until='domcontentloaded'); await pg.wait_for_timeout(1500); R.append('Back shows: '+(await pg.inner_text('#progress-label')))
            left=4-int(re.search(r'Question (\d)',await pg.inner_text('#progress-label')).group(1))+1
            await answer(pg,'n'+'n'*(left-1),vp[0]<1000); await pg.wait_for_url('**/great-again-t?**',timeout=15000); await pg.wait_for_selector('.plan'); R.append('second run plan: '+await pg.inner_text('.plan h2'))
        # offer reveal + order link
        await pg.goto(pg.url.split('#')[0]+'&offer=1',wait_until='domcontentloaded'); await pg.wait_for_timeout(1200)
        R.append('after offer opens, order is: '+await pg.evaluate("()=>[...document.querySelectorAll('.hero,#offer,.plan')].map(e=>e.id||(e.classList.contains('plan')?'plan':'video')).join(' > ')"))
        h=await pg.evaluate("()=>{const a=[...document.querySelectorAll('#offer a')].find(a=>/order|checkout/.test(a.href)&&a.offsetParent);return a&&a.href}"); R.append('order link tags '+str(bool(h and 'gclid=TESTCLICK123' in h)))
        if h:
            await pg.goto(h,wait_until='domcontentloaded'); await pg.wait_for_timeout(2500); R.append('order page: '+(await pg.title())+' | '+pg.url.split('?')[0]); await pg.screenshot(path=f'shots/fl-{name}-order.png')
        await pg.wait_for_timeout(3200)
    except Exception as e: R.append('FAIL '+str(e)[:300]); await pg.screenshot(path=f'shots/fl-{name}-fail.png')
    print('\n'.join(['== '+R[0]]+['   '+x for x in R[1:]])); print('   events:',' '.join(e+(json.dumps({k:v for k,v in p.items() if k in('step','place','layout','screen','theme_preview','seconds','in_app','wait_ms')}) if e!='$pageview' else '') for e,p in ev)); print('   errors:',errs[:5]); 
    leak=[p for e,p in ev if any(re.fullmatch('[yn][yns]{3}',str(v)) for v in p.values())]; print('   answers sent to analytics:',bool(leak),flush=True); await c.close()
RUNS={'a':[('yes-ph','yyyy',(390,664),1,''),('no-ph-back','nnnn',(390,664),1,''),('sure-ph','ysss',(390,664),1,'')],
      'b':[('mix1-side','ynsy',(750,390),1,''),('mix2-ph-screen','nysn',(390,664),1,'&plan=screen')],
      'c':[('yes-desk','yyyy',(1440,900),0,''),('no-desk-back','nnnn',(1440,900),0,''),('sure-desk-screen','ysss',(1440,900),0,'&plan=screen')]}
async def main():
    async with async_playwright() as p:
        R=RUNS[sys.argv[1]]; b=await (p.webkit.launch() if R[0][3] else p.chromium.launch(channel='chrome',args=['--mute-audio']))
        await asyncio.gather(*[run(b,*r) for r in R]); await b.close()
if __name__=='__main__': asyncio.run(main())

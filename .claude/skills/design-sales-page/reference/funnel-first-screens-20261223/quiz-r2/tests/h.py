"""Real store pages with only the quiz files swapped for the local build. Nothing is uploaded; analytics are caught and dropped."""
import re,json,pathlib,urllib.parse,os
O=pathlib.Path(__file__).resolve().parent.parent/'out'
SHOP='https://shop.sixpackabs.com'; QUIZ=SHOP+'/pages/great-again-t-quiz'
MT={'.js':'application/javascript','.css':'text/css','.jpg':'image/jpeg','.webp':'image/webp'}
def ctx(b,w,h,new=True,log=None,mobile=True,fast=False,**k):
    if os.environ.get('LIVE'): new=False   # LIVE=1: the store's own files, nothing swapped
    c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=k.pop('dpr',2),is_mobile=mobile,has_touch=mobile,**k)
    def analytics(r):
        if log is not None and r.request.method=='POST': log.append(r.request)
        r.fulfill(status=200,body='{}',content_type='application/json') if r.request.method=='POST' else r.abort()
    c.route(re.compile(r'google-analytics|googletagmanager|doubleclick|googleads|google\.com/(ccm|pagead)|monorail|facebook'),lambda r:r.abort())
    c.route(re.compile(r'i\.posthog\.com/(?!static)'),analytics)
    if new:
        def asset(r):
            f=O/'assets'/re.sub(r'\?.*','',r.request.url).split('/')[-1]
            r.fulfill(body=f.read_bytes(),content_type=MT[f.suffix],headers={'access-control-allow-origin':'*'}) if f.exists() else r.continue_()
        c.route(re.compile(r'/assets/gat(\.js|-first-screen\.css|-quiz-\w+\.webp)'),asset)
        def doc(r):
            r.fulfill(status=200,content_type='text/html; charset=utf-8',body=patched((O.parent/'tests/live-quiz.html').read_text()))
        c.route(re.compile(r'^https://shop\.sixpackabs\.com/pages/great-again-t-quiz(\?|$)'),doc)
    if fast: c.route(re.compile(r'web-pixels|shop\.app|/cdn/shopifycloud|shopifysvc|/checkouts|perf-kit|trekkie|fonts\.googleapis\.com/css2\?family=x'),lambda r:r.abort())
    return c
def patched(t):
    '''the saved live page with the new template and the new head script, exactly as Shopify would write them'''
    base=re.search(r'(//[^"\']+/assets/)gat-logo',t).group(1); url=lambda s:re.sub(r"\{\{ '([^']+)' \| asset_url \}\}",lambda x:base+x.group(1),s).replace('{% raw %}','').replace('{% endraw %}','')
    m=url((O/'templates/page.gat-quiz.liquid').read_text().replace("{% layout 'gat' %}",'')); assert '{{' not in m and '{%' not in m
    L=(O/'layout/gat.liquid').read_text(); i=L.index('<script>var PIC='); hs=url(L[i:L.index('</script>',i)+9]); assert '{{' not in hs and '{%' not in hs
    i=t.index('<main class="c1 quiz">'); j=t.index('</main>',i)+7; t=t[:i]+m.strip()+t[j:]
    k=re.search(r'<link[^>]*gat-quiz\.css[^>]*>',t); return t[:k.start()]+hs+t[k.start():]
AD={'frog':'?utm_source=google&utm_medium=video_ad&utm_campaign=gat-l23-frog-study&utm_content=16x9-full&gclid=TESTCLICK','video':'?utm_source=google&utm_campaign=gat-rmktg-other&utm_content=gat-l04-stop-throwing-out-the-yolk_16x9-full&gclid=TESTCLICK','lowfat':'?utm_campaign=gat-l07-low-fat-diet','plan':'?utm_campaign=gat-l20-men-over-40','video5':'?utm_campaign=great-again-t-l05&utm_content=landscape','none':''}

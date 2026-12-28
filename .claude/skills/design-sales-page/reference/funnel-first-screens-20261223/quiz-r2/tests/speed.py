"""Slow 4G phone (1.6 Mbps, 150 ms), 4x slower processor, cold cache. Both versions come off a local server, so the slow-network setting applies to both alike."""
import h,re,threading,http.server,sys; from playwright.sync_api import sync_playwright
from concurrent.futures import ThreadPoolExecutor
O=h.O; L=O.parent.parent/'theme-new'; T=(O.parent/'tests/live-quiz.html').read_text(); base=re.search(r'(//[^"\']+/assets/)gat-logo',T).group(1)
def page(new):
    t=T
    if new:
        t=h.patched(t)
    v='new' if new else 'live'
    return re.sub(re.escape(base)+r'(gat(?:\.js|-first-screen\.css|-quiz\.css|-quiz-\w+\.webp|-food-food-egg-whites\.jpg|-food-food-whole-eggs\.jpg))[^"\']*',lambda x:f'/{v}/{x.group(1)}',t).replace('https:/new','/new').replace('https:/live','/live')
class S(http.server.BaseHTTPRequestHandler):
    protocol_version='HTTP/1.1'
    def log_message(s,*a): pass
    def do_GET(s):
        p=s.path.split('?')[0]
        if p in ('/n','/l'): b=page(p=='/n').encode(); ct='text/html; charset=utf-8'
        else:
            v,n=p.strip('/').split('/')[:2] if p.count('/')>1 else ('',''); f=next((x for x in ([O/'assets'/n] if v=='new' else [])+[L/'assets'/n,L.parent/'theme-live/assets'/n] if n and x.exists()),None)
            if not f: s.send_response(404); s.send_header('Content-Length','0'); s.end_headers(); return
            b=f.read_bytes(); ct=h.MT.get(f.suffix,'application/octet-stream')
        s.send_response(200); s.send_header('Content-Type',ct); s.send_header('Content-Length',str(len(b))); s.end_headers(); s.wfile.write(b)
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),S); threading.Thread(target=srv.serve_forever,daemon=True).start(); PORT=srv.server_port
def one(new):
    r=[]
    with sync_playwright() as p:
        b=p.chromium.launch(channel='chrome',args=['--mute-audio'])
        for i in range(3):
            c=h.ctx(b,390,664,new=False,fast=True); pg=c.new_page(); s=c.new_cdp_session(pg); s.send('Network.enable'); s.send('Network.emulateNetworkConditions',{'offline':False,'latency':150,'downloadThroughput':200000,'uploadThroughput':94000}); s.send('Emulation.setCPUThrottlingRate',{'rate':4})
            pg.goto(f'http://127.0.0.1:{PORT}/'+('n' if new else 'l')+h.AD['frog'],wait_until='commit'); pg.wait_for_function("performance.getEntriesByType('resource').some(e=>/gat\\.js/.test(e.name)&&e.responseEnd)"+("&&document.querySelector('#hero-pic').complete" if new else ''),timeout=20000); pg.wait_for_timeout(400)
            r.append(pg.evaluate("()=>{const R=performance.getEntriesByType('resource'),e=x=>{const f=R.find(r=>x.test(r.name));return f?Math.round(f.responseEnd):null};const f=performance.getEntriesByName('first-contentful-paint')[0];return {words:f&&Math.round(f.startTime),picture:e(/gat-quiz-\\w+\\.webp|egg-whites/),buttons:e(/gat\\.js/)}}")); c.close()
        b.close()
    return ('new ' if new else 'live',r)
with ThreadPoolExecutor(2) as x:
    for r in x.map(one,(False,True)): print(*r)

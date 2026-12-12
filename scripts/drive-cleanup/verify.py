import json,sys,concurrent.futures,urllib.request
from pathlib import Path
def check(f):
    try:
        with urllib.request.urlopen('http://127.0.0.1:'+f.stem+'/__review_health',timeout=3) as r:
            return f.stem,[r.status,json.load(r).get('root')]
    except Exception as e:return f.stem,[str(e)]
files=list((Path.home()/'Library/Application Support/AbsByAI Review Hub/pages').glob('*.json'))
with concurrent.futures.ThreadPoolExecutor(5) as pool:
    state=dict(pool.map(check,files))
p=Path.home()/'.absbyai-space'/('reviews-'+sys.argv[1]+'.json')
p.write_text(json.dumps(state))
print(len(state),[k for k,v in state.items() if v[0]!=200][:15])
if sys.argv[1]!='before':
    old=json.loads(p.with_name('reviews-before.json').read_text())
    print('new failures', [k for k,v in old.items() if v[0]==200 and state.get(k,[0])[0]!=200])

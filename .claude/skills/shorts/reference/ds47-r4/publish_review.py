from pathlib import Path
import shutil,json,hashlib,subprocess,urllib.request,urllib.parse,re
R=Path('/Users/danielrose/Projects/Claude/Projects/Abs By AI');W=Path(__file__).resolve().parents[1];S=W.parent/'round3/review';D=S/'round4-media';D.mkdir(exist_ok=True)
# Existing registered root is retained; original R3 page and every reviewed media file remain preserved.
backup=S/'index-r3-preserved.html'
if not backup.exists():shutil.copy2(W/'records/prior-r3-page.html',backup)
assert backup.read_bytes()==(W/'records/prior-r3-page.html').read_bytes()
for p in (W/'review/media').iterdir():
 if p.is_file() and not p.name.startswith('._'):shutil.copy2(p,D/p.name)
s=(W/'review/index.html').read_text().replace('media/','round4-media/')
(S/'index.html').write_text(s)
subprocess.run(['python3',str(R/'.claude/skills/_shared/review_server.py'),'9214',str(S)],check=True)
base='http://127.0.0.1:9214/'
refs=set(re.findall(r'(?:src|href|poster)="([^"]+)"',s));checks=[]
for f in sorted(refs):
 if f.startswith(('http','#')):continue
 url=base+urllib.parse.quote(f,safe='/')
 with urllib.request.urlopen(url) as q:checks.append({'file':f,'status':q.status,'bytes':len(q.read())})
url=base+urllib.parse.quote('round4-media/V-Taper Exercises SFC R4 - revised intro - REVIEW 540p.mp4',safe='/')
with urllib.request.urlopen(urllib.request.Request(url,headers={'Range':'bytes=0-99'})) as q:
 b=q.read();bytecheck={'status':q.status,'length':len(b),'range':q.headers.get('Content-Range')};assert q.status==206 and len(b)==100
with urllib.request.urlopen(base) as q:served=q.read().decode()
# Normal shared player helper injection is expected, preserve exact served bytes as evidence.
(W/'records/served-page.html').write_text(served)
(W/'records/http-verification.json').write_text(json.dumps({'files':checks,'range':bytecheck,'sourceRoot':str(S),'r4Source':str(W/'review'),'priorPagePreserved':str(backup),'priorPageSha256':hashlib.sha256(backup.read_bytes()).hexdigest()},indent=2)+'\n')
shutil.copy2(Path.home()/'Library/Application Support/AbsByAI Reviews/9214/manifest.json',W/'records/published-review-manifest.json')
print('REVIEW_HTTP_VERIFIED',len(checks),bytecheck,flush=True)

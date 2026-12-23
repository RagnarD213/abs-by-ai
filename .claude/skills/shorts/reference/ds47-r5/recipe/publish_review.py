from pathlib import Path
import json,hashlib,shutil,subprocess,re,urllib.parse,urllib.request
W=Path(__file__).resolve().parents[1];R=Path('/Users/danielrose/Projects/Claude/Projects/Abs By AI');S=W.parent/'round3/review';D=S/'round5-media';D.mkdir(exist_ok=True)
prior=S/'index-r4-preserved.html'
if not prior.exists():shutil.copy2(S/'index.html',prior)
names=['V-Taper Exercises SFC R5 - full film v2.mp4','V-Taper Exercises SFC R5 - full film v2 - REVIEW 540p.mp4','Intro.jpg','Warning.jpg','Vacuum.jpg','Closing.jpg','Voice comparison.mp4','Captions.srt']
for name in names:
 src=W/'review/media'/name;assert src.is_file(),src;shutil.copy2(src,D/name)
 for ext in ['.audio_gate.json','.deliver_gate.json']:
  stamp=Path(str(src)+ext)
  if stamp.exists():shutil.copy2(stamp,D/stamp.name)
status=(W/'records/page-check-status.html').read_text()
html=(W/'review/index-template.html').read_text().replace('CHECK_STATUS',status);(W/'review/index.html').write_text(html);page=html.replace('media/','round5-media/');(S/'index.html').write_text(page)
subprocess.run(['python3',str(R/'.claude/skills/_shared/review_server.py'),'9214',str(S)],check=True)
base='http://127.0.0.1:9214/';checks=[]
for f in sorted(set(re.findall(r'(?:src|href|poster)="([^"]+)"',page))):
 if f.startswith(('http','#')):continue
 url=base+urllib.parse.quote(f,safe='/')
 with urllib.request.urlopen(url) as q:checks.append({'file':f,'status':q.status,'bytes':len(q.read())})
bytechecks=[]
for f in names[:2]:
 url=base+urllib.parse.quote('round5-media/'+f,safe='/')
 with urllib.request.urlopen(urllib.request.Request(url,headers={'Range':'bytes=0-99'})) as q:
  b=q.read();assert q.status==206 and len(b)==100;bytechecks.append({'file':f,'status':q.status,'length':len(b),'range':q.headers.get('Content-Range')})
with urllib.request.urlopen(base) as q:served=q.read().decode()
(W/'records/served-r5-page.html').write_text(served);(W/'records/http-verification.json').write_text(json.dumps({'files':checks,'ranges':bytechecks,'priorR4Page':str(prior),'priorSha256':hashlib.sha256(prior.read_bytes()).hexdigest(),'sourceRoot':str(S)},indent=2))
shutil.copy2(Path.home()/'Library/Application Support/AbsByAI Reviews/9214/manifest.json',W/'records/published-review-manifest.json')
print('MANAGED_R5_HTTP_VERIFIED',len(checks))


from pathlib import Path
import sys,json,hashlib,urllib.request,subprocess,argparse
ROOT=Path(__file__).resolve().parents[3];sys.path.insert(0,str(ROOT/'scripts/blotato'))
import tiktok_cover as tc
from danrosefit_migration import api_key,call
SAVE=ROOT/'Short-form video content/covers/approved-ds61';MASTER=ROOT/'Short-form video content/How To Do Bodyweight Squats - DS-61/Bodyweight Squats SFC R2 - DS-61 - 1080p.mp4';WORK=Path('/Volumes/Expansion/_edit_work/DS-61/setup');WORK.mkdir(parents=True,exist_ok=True);TIKTOK=WORK/'ds61-r2-tiktok-cover-first.mp4'
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
def dump(p,v):Path(p).write_text(json.dumps(v,indent=2)+'\n')
def ah(p):
 r=subprocess.run([tc.FFMPEG,'-v','error','-i',str(p),'-map','0:a:0','-c','copy','-f','adts','-'],capture_output=True,check=True);return hashlib.sha256(r.stdout).hexdigest()
a=argparse.ArgumentParser();a.add_argument('phase',choices=['build','upload']);args=a.parse_args();app=json.loads((SAVE/'APPROVAL.json').read_text());assert sha(MASTER)==app['master_sha256'];files={}
for row in app['files']:
 p=Path(row['path']);assert sha(p)==row['sha256'];files[row['platform']]=p
if args.phase=='build':
 r=tc.build(str(MASTER.resolve()),str(files['instagram'].resolve()),str(TIKTOK.resolve()));r.update(path=str(TIKTOK),sha256=sha(TIKTOK),bytes=TIKTOK.stat().st_size,master_sha256=sha(MASTER),cover_sha256=sha(files['instagram']),audio_sha256_master=ah(MASTER),audio_sha256_tiktok=ah(TIKTOK));r['audio_payload_identical']=r['audio_sha256_master']==r['audio_sha256_tiktok'];assert r['ok'] and r['audio_payload_identical'];dump(SAVE/'tiktok-verification.json',r);tc.run([tc.FFMPEG,'-v','error','-y','-i',str(TIKTOK),'-frames:v','1',str(SAVE/'tiktok-frame-zero.png')]);print(json.dumps(r),flush=True)
else:
 ver=json.loads((SAVE/'tiktok-verification.json').read_text());assert ver['ok'] and ver['audio_payload_identical'] and sha(TIKTOK)==ver['sha256'];files.update(master=MASTER,tiktok=TIKTOK);sp=SAVE/'uploads.json';state=json.loads(sp.read_text()) if sp.exists() else {}
 for label,p in files.items():
  digest=sha(p)
  if state.get(label,{}).get('sha256')==digest and state[label].get('verified'):continue
  data=p.read_bytes();mime={'.jpg':'image/jpeg','.mp4':'video/mp4'}[p.suffix];result=call('POST','/media/uploads',api_key(),{'filename':f'ds61-r2-{label}{p.suffix}'});urllib.request.urlopen(urllib.request.Request(result['presignedUrl'],data=data,method='PUT',headers={'Content-Type':mime}),timeout=240).read()
  with urllib.request.urlopen(result['publicUrl'],timeout=240) as response:back=response.read()
  assert len(back)==len(data) and hashlib.sha256(back).hexdigest()==digest
  state[label]={'url':result['publicUrl'],'path':str(p),'sha256':digest,'bytes':len(data),'verified':True};dump(sp,state);print('Uploaded/hash verified',label,len(data),flush=True)

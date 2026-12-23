from pathlib import Path
import os,sys,json,hashlib,subprocess
import numpy as np
from PIL import Image,ImageDraw
R=Path('/Users/danielrose/Projects/Claude/Projects/Abs By AI');W=Path(__file__).resolve().parents[1];P=W.parent/'round1';F=R/'Media/video_edit/bin/ffmpeg';os.environ['PATH']=str(F.parent)+':'+os.environ['PATH'];sys.path.insert(0,str(R/'.claude/skills/_shared/hyperframes'));import composite as C
V=W/'review/media/DS-47 R2 - opening checked.mp4';fps=30000/1001
# Sequential native decode is authoritative; no arbitrary OpenCV seek.
want=[12,96,225,432,516,648,672,756,885];got={}
for i,im in enumerate(C.reader(str(V),wh=(1080,1920))):
 if i in want:got[i]=im.copy()
 if i==max(want):break
ref={};need=[12,96,225]
cmd=[str(F),'-v','error','-i',str(P/'review/media/B0450-graded.mp4'),'-vf','crop=1300:1080:310:0,scale=1008:836:in_color_matrix=bt709:in_range=tv,format=rgb24','-f','rawvideo','-'];p=subprocess.Popen(cmd,stdout=subprocess.PIPE)
for i in range(226):
 b=p.stdout.read(1008*836*3);assert len(b)==1008*836*3
 if i in need:ref[i]=np.frombuffer(b,np.uint8).reshape(836,1008,3).copy()
p.kill();p.stdout.close();p.wait();rows=[];proof=[]
for n in [12,96,225,672,756,885]:
 rn=n if n<240 else n-660;a=got[n][518:1322,52:1028].astype(float);b=ref[rn][16:820,16:992].astype(float);corr=float(np.corrcoef(a.ravel(),b.ravel())[0,1]);rows.append(dict(kind='real lateral raise action',frame=n,sourceFrame=rn,corr=corr,independentSource=str(P/'review/media/B0450-graded.mp4')));assert corr>.97,(n,corr)
 im=Image.fromarray(got[n]).resize((270,480));ImageDraw.Draw(im).text((5,5),f'{n/fps:.2f}s',fill='#ffff00');proof.append(im)
for n in [432,516,648]:
 rn=n-420;rf=next(C.reader(str(P/'hf/renders/G01.mov'),start=rn,n=1,wh=(1080,1920)));a=got[n][180:1360].astype(float);b=rf[180:1360].astype(float);corr=float(np.corrcoef(a.ravel(),b.ravel())[0,1]);rows.append(dict(kind='moving study card',frame=n,sourceFrame=rn,corr=corr,independentSource=str(P/'hf/renders/G01.mov')));assert corr>.97,(n,corr)
 im=Image.fromarray(got[n]).resize((270,480));ImageDraw.Draw(im).text((5,5),f'{n/fps:.2f}s',fill='#ffff00');proof.append(im)
sheet=Image.new('RGB',(270*3,500*3),'#111111')
for i,im in enumerate(proof):sheet.paste(im,((i%3)*270,(i//3)*500))
sheet.save(W/'evidence/scene-content-proof.jpg');(W/'evidence/scene-content.json').write_text(json.dumps(dict(video=str(V),sha256=hashlib.sha256(V.read_bytes()).hexdigest(),checkedScenes=3,samples=rows,sourceHashes={str(q):hashlib.sha256(q.read_bytes()).hexdigest() for q in [P/'review/media/B0450-graded.mp4',P/'hf/renders/G01.mov']},notes=['Reference action comes from independent original graded library clip; study from original independent shared HyperFrames component. Not extracted from the candidate. Samples establish scene content at entrance/interior/exit; full native watch scan remains separate.']),indent=2)+'\n');print('SCENES_VERIFIED',len(rows),flush=True)

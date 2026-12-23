from pathlib import Path
import os,sys,json,subprocess
import numpy as np
from PIL import Image
R=Path('/Users/danielrose/Projects/Claude/Projects/Abs By AI');W=Path(__file__).resolve().parents[1];F=R/'Media/video_edit/bin/ffmpeg';S=Path('/Volumes/Extreme/10:15 dan rose fitness shoot - green screen, outdoor shorts, outdoor b roll, studio backdrop/C1756.MP4');os.environ['PATH']=str(F.parent)+':'+os.environ['PATH'];sys.path.insert(0,str(R/'.claude/skills/_shared/hyperframes'));import composite as C
fps=30000/1001;P=json.loads((W/'edit-plan.json').read_text());M=W/'review/media';O=W/'review/context';O.mkdir(exist_ok=True);Q=W/'context-cache';Q.mkdir(exist_ok=True)
rec=json.loads((W/'records/recommendation.json').read_text());voice=W/f'audio/voice-{rec["voice"]}.wav';grade={'A':'colorbalance=rs=-0.015:bs=0.012,eq=contrast=1.04:saturation=1.02','B':'colorbalance=rs=-0.015:bs=0.012,eq=contrast=1.09:saturation=1.10','C':'colorbalance=rs=-0.015:bs=0.012,eq=contrast=1.025:brightness=0.012:saturation=1.04'}[rec['colour']]
def ff(a):subprocess.run([str(F),'-nostdin','-v','error','-y']+list(map(str,a)),check=True)
def base(a,b,gid):
 paths=[]
 for i,p in enumerate(P['pieces']):
  l=max(a,p['out']);r=min(b,p['out']+p['frames']/fps)
  if r<=l:continue
  path=Q/f'{gid}-base{i}.mp4';n=round((r-l)*fps);start=p['start']+l-p['out'];crop='crop=2000:3556:80:0,' if i in [1,2,4,6] else ''
  key=dict(start=start,n=n,crop='near-top0' if i in [1,2,4,6] else 'native',grade=rec['colour']);stamp=path.with_suffix('.cache.json')
  if path.exists() and stamp.exists() and json.loads(stamp.read_text())==key:paths.append(path);continue
  ff(['-ss',start,'-i',S,'-an','-frames:v',n,'-vf',crop+grade+',scale=1080:1920:in_color_matrix=bt709:in_range=tv','-r','30000/1001','-c:v','libx264','-crf',18,'-preset','fast','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',path]);stamp.write_text(json.dumps(key));paths.append(path)
 concat=Q/f'{gid}-concat.txt';concat.write_text(''.join("file '"+str(x)+"'\n" for x in paths));out=Q/f'{gid}-base.mp4';ff(['-f','concat','-safe',0,'-i',concat,'-c','copy',out]);return out
# These are isolated context previews, never a full placeholder video. Times live on the proposed 60.427s cut.
items=[dict(id='G01',a=10.8,b=25.9,on=14.0,off=22.008,kind='study'),dict(id='G02',a=19.4,b=35.3,on=22.812,off=30.82,kind='lateral'),dict(id='B02',a=35.3,b=51.45,on=38.355,off=47.63,kind='vacuum')]
if len(sys.argv)>1:items=[it for it in items if it['id'] in sys.argv[1:]]
for it in items:
 a,b=it['a'],it['b'];p=base(a,b,it['id']);n=round((b-a)*fps);aud=Q/f'{it["id"]}.wav';ff(['-ss',a,'-i',voice,'-t',n/fps,'-c:a','pcm_s16le',aud])
 out=O/f'{it["id"]}-context - REVIEW 540p.mp4';cmd=[str(F),'-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-framerate','30000/1001','-i','-','-i',str(aud),'-map','0:v','-map','1:a','-frames:v',str(n),'-vf','scale=540:960:out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','fast','-crf','19','-c:a','aac','-b:a','192k','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-movflags','+faststart',str(out)];enc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 g0=round(a*fps);on=round(it['on']*fps);off=round(it['off']*fps)
 head=C._Track(str(W/'hf/renders/T01.mov'),0,round(P['duration']*fps),False,(1080,150))
 graph=C.Compositor([dict(id='G01',a=it['on'],b=it['off'],mov=str(W/'hf/renders/G01.mov'),kind='opaque')],wh=(1080,1920)) if it['kind']=='study' else None
 if it['kind']=='lateral':
  geo=json.loads((W/'hf/G02W-meta.json').read_text());x0,y0,x1,y1=geo['box'];bw,bh=x1-x0,y1-y0;clip=M/'B0450-graded.mp4';vf=f'crop=1300:1080:310:0,scale={bw}:{bh}:in_color_matrix=bt709:in_range=tv,format=rgb24';src=subprocess.Popen([str(F),'-v','error','-i',str(clip),'-vf',vf,'-f','rawvideo','-'],stdout=subprocess.PIPE);plate=C._Track(str(W/'hf/renders/G02W.mov'),on,off-on,True,(1080,1920))
 elif it['kind']=='vacuum':
  bw,bh=1920,1080;clip=M/'B0428-graded.mp4';track=json.loads((W/'records/vacuum-track.json').read_text())['crop_center'];src=subprocess.Popen([str(F),'-v','error','-i',str(clip),'-vf','scale=in_color_matrix=bt709:in_range=tv,format=rgb24','-f','rawvideo','-'],stdout=subprocess.PIPE)
 for i,frame in enumerate(C.reader(str(p),wh=(1080,1920))):
  if i>=n:break
  g=g0+i
  if graph:frame=graph.apply(frame,g)
  if it['kind'] in ['lateral','vacuum'] and on<=g<off:
   buf=src.stdout.read(bw*bh*3)
   if len(buf)!=bw*bh*3:raise RuntimeError('Demonstration exhausted before its interval')
   im=np.frombuffer(buf,np.uint8).reshape(bh,bw,3)
   if it['kind']=='lateral':
    frame=np.zeros((1920,1080,3),np.uint8);frame[y0:y1,x0:x1]=im;frame=C.over(frame,plate.frame(g))
   else:
    cx=track[min(g-on,len(track)-1)];left=round(cx-330);stage=np.array(Image.fromarray(im[:,left:left+660]).resize((1080,1768),Image.Resampling.LANCZOS));frame=np.zeros((1920,1080,3),np.uint8);frame[152:]=stage
  frame=frame.copy();frame[:150]=head.frame(g);enc.stdin.write(np.ascontiguousarray(frame).tobytes())
 enc.stdin.close();assert enc.wait()==0
 if it['kind'] in ['lateral','vacuum']:src.kill();src.stdout.close();src.wait()
 ff(['-ss',min(it['on']-a+2,(b-a)-1),'-i',out,'-frames:v',1,O/f'{it["id"]}-poster.jpg']);print('CONTEXT_READY',it['id'],flush=True)
(W/'records/context-plan.json').write_text(json.dumps(items,indent=2))

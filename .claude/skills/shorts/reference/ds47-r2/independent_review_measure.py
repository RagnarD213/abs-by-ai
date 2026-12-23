from pathlib import Path
import json,hashlib,os,subprocess
import numpy as np,cv2
from PIL import Image,ImageDraw
R=Path('/Users/danielrose/Projects/Claude/Projects/Abs By AI');W=Path(__file__).resolve().parents[1];F=R/'Media/video_edit/bin/ffmpeg';V=W/'review/media/DS-47 R2 - opening checked.mp4';O=W/'evidence';os.environ['PATH']=str(F.parent)+':'+os.environ['PATH']
cmd=[str(F),'-v','error','-i',str(V),'-vf','scale=540:960:in_color_matrix=bt709:in_range=tv,format=rgb24','-f','rawvideo','-'];p=subprocess.Popen(cmd,stdout=subprocess.PIPE);rows=[];prev=None;imgs=[]
for i in range(928):
 b=p.stdout.read(540*960*3);assert len(b)==540*960*3
 a=np.frombuffer(b,np.uint8).reshape(960,540,3)
 active=(i<240 or 660<=i<900)
 if active:
  # Direct exercise body region only, excluding the moving field, card border and all captions.
  crop=a[270:660,55:490];blur=cv2.GaussianBlur(cv2.cvtColor(crop,cv2.COLOR_RGB2GRAY),(5,5),0)
  if prev is not None and i in [r['frame']+1 for r in rows[-1:]]:rows.append(dict(frame=i,bodyMeanDiff=float(np.mean(np.abs(blur.astype(float)-prev))),bodyP99Diff=float(np.percentile(np.abs(blur.astype(float)-prev),99))))
  else:rows.append(dict(frame=i,bodyMeanDiff=None,bodyP99Diff=None))
  prev=blur
  if i<240 and i%8==0:
   im=Image.fromarray(a[245:675]).resize((270,215));ImageDraw.Draw(im).text((4,4),f'f{i} {i*1001/30000:.2f}s',fill='yellow');imgs.append(im)
 else:prev=None
p.stdout.close();assert p.wait()==0
sheet=Image.new('RGB',(270*5,235*6),'#111111')
for i,im in enumerate(imgs):sheet.paste(im,((i%5)*270,(i//5)*235))
sheet.save(O/'independent-exercise-motion-sheet.jpg')
vals=[x['bodyMeanDiff'] for x in rows if x['bodyMeanDiff'] is not None];data=dict(video=str(V),sha256=hashlib.sha256(V.read_bytes()).hexdigest(),exerciseFrames=480,adjacentPairs=len(vals),bodyMeanDiffMin=min(vals),bodyMeanDiffP50=float(np.median(vals)),bodyMeanDiffP90=float(np.percentile(vals,90)),pairs_below_0_05=sum(x<.05 for x in vals),method='Sequential decode every native candidate frame, blur and measure body ROI independently of moving HyperFrames field. Each exercise scene has 240 frames. No random seeking.',rows=rows)
(O/'independent-exercise-motion.json').write_text(json.dumps(data,indent=2)+'\n');print({k:v for k,v in data.items() if k!='rows'})

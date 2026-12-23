from pathlib import Path
import os,sys,json,subprocess,hashlib
import numpy as np
R=Path('/Users/danielrose/Projects/Claude/Projects/Abs By AI');W=Path(__file__).resolve().parents[1];P=W.parent/'round1';F=R/'Media/video_edit/bin/ffmpeg';os.environ['PATH']=str(F.parent)+':'+os.environ['PATH'];sys.path.insert(0,str(R/'.claude/skills/_shared/hyperframes'));import composite as C
fps=30000/1001;plan=json.loads((P/'edit-plan.json').read_text());originaln=sum(p['frames'] for p in plan['pieces'][:4]);endn=originaln-24;dur=endn/fps;V=W/'review/media';Q=W/'cache'
grade='colorbalance=rs=-0.015:bs=0.012,eq=contrast=1.09:saturation=1.10'
def ff(a):subprocess.run([str(F),'-nostdin','-v','error','-y']+list(map(str,a)),check=True)
if not (Q/'base.mp4').exists():
 paths=[]
 for i,p in enumerate(plan['pieces'][:4]):
  out=Q/f'base-{i}.mp4'
  ff(['-ss',p['start'],'-i',plan['source'],'-an','-frames:v',p['frames'],'-vf',grade+',scale=1080:1920:in_color_matrix=bt709:in_range=tv,setsar=1','-r','30000/1001','-c:v','libx264','-crf',17,'-preset','fast','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',out]);paths.append(out)
 c=Q/'concat.txt';c.write_text(''.join("file '"+str(p)+"'\n" for p in paths));ff(['-f','concat','-safe',0,'-i',c,'-c','copy',Q/'base.mp4'])
# Baseline is exact original portrait size. Full-width source has no spare horizontal pixels for a landing translation.
# Library motion hides every source discontinuity, including the hook/study join; no unapproved tighter crop is introduced.
latn=240;study0=420;study1=660;lat2=660;latend=900
scenes=[dict(id='B01',startFrame=0,endFrame=latn,kind='real lateral raise opener'),dict(id='P01',startFrame=latn,endFrame=study0,kind='original portrait'),dict(id='G01',startFrame=study0,endFrame=study1,kind='moving study card'),dict(id='B02',startFrame=lat2,endFrame=latend,kind='real lateral raise instruction'),dict(id='P02',startFrame=latend,endFrame=endn,kind='original portrait')]
(W/'records/opening-scenes.json').write_text(json.dumps(dict(fps=fps,frames=endn,duration=dur,scenes=scenes,joins=[p['out'] for p in json.loads((W/'edit-plan.json').read_text())['pieces'][1:4]],note='Proposed contextual opening. Visual choices are not Dan-approved yet. B01 and B02 are distinct uses of an instructional demonstration, kept at real speed.'),indent=2)+'\n')
head=C._Track(str(P/'hf/renders/T01.mov'),0,endn,False,(1080,150))
study=C._Track(str(P/'hf/renders/G01.mov'),study0,240,False,(1080,1920))
geo=json.loads((P/'hf/G02W-meta.json').read_text());x0,y0,x1,y1=geo['box'];bw,bh=x1-x0,y1-y0
lat=[]
for a,b in [(0,latn),(lat2,latend)]:
 src=subprocess.Popen([str(F),'-v','error','-i',str(P/'review/media/B0450-graded.mp4'),'-vf',f'crop=1300:1080:310:0,scale={bw}:{bh}:in_color_matrix=bt709:in_range=tv,format=rgb24','-frames:v','240','-f','rawvideo','-'],stdout=subprocess.PIPE)
 plate=C._Track(str(P/'hf/renders/G02W.mov'),a,b-a,True,(1080,1920));lat.append((a,b,src,plate))
out=Q/'opening-picture-timed.mp4';enc=subprocess.Popen([str(F),'-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-framerate','30000/1001','-i','-','-frames:v',str(endn),'-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','16','-preset','fast','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',str(out)],stdin=subprocess.PIPE)
i=-1
for source_i,im in enumerate(C.reader(str(Q/'base.mp4'),wh=(1080,1920))):
 if 196<=source_i<220:continue
 i+=1
 if i>=endn:break
 if study0<=i<study1:im=study.frame(i)
 for a,b,src,plate in lat:
  if a<=i<b:
   buf=src.stdout.read(bw*bh*3);assert len(buf)==bw*bh*3,'Action ended early';demo=np.frombuffer(buf,np.uint8).reshape(bh,bw,3);im=np.zeros((1920,1080,3),np.uint8);im[y0:y1,x0:x1]=demo;im=C.over(im,plate.frame(i))
 im=im.copy();im[:150]=head.frame(i);enc.stdin.write(np.ascontiguousarray(im).tobytes())
 if i%150==0:print('COMPOSITE',i,'/',endn,flush=True)
enc.stdin.close();assert enc.wait()==0
for a,b,src,plate in lat:src.stdout.close();src.wait()

import wave
with wave.open(str(P/'audio/voice-A.wav'),'rb') as a:
 params=a.getparams();sr=a.getframerate();maps=json.loads((W/'records/audio-cut-map.json').read_text());chunks=[]
 for m in maps:
  lo,hi=round(m['oldStart']*sr),round(m['oldEnd']*sr);a.setpos(lo);chunks.append(a.readframes(hi-lo))
with wave.open(str(W/'cache/voice-A-cut.wav'),'wb') as b:b.setparams(params);b.writeframes(b''.join(chunks))

# Only mux/encode approved audio. Do not apply another voice chain or loudness adjustment.
ff(['-i',out,'-i',W/'cache/voice-A-cut.wav','-map','0:v:0','-map','1:a:0','-t',dur,'-vf',f"ass={W/'captions.ass'}",'-c:v','libx264','-crf',17,'-preset','fast','-c:a','aac','-b:a','256k','-ar','48000','-ac','2','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-movflags','+faststart',V/'DS-47 R2 - opening checked.mp4'])
ff(['-i',V/'DS-47 R2 - opening checked.mp4','-vf','scale=540:960:in_color_matrix=bt709:out_color_matrix=bt709:in_range=tv:out_range=tv','-c:v','libx264','-crf',19,'-preset','fast','-c:a','copy','-movflags','+faststart',V/'DS-47 R2 - opening checked - REVIEW 540p.mp4'])
print('OPENING_READY',dur,flush=True)

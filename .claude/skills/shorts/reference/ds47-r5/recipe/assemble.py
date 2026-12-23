from pathlib import Path
import os,sys,json,subprocess,hashlib
import numpy as np
from PIL import Image
R=Path('/Users/danielrose/Projects/Claude/Projects/Abs By AI');W=Path(__file__).resolve().parents[1];A=W.parent/'round1';B=W.parent/'round2';D=W.parent/'round3';E=W.parent/'round4'
F=R/'Media/video_edit/bin/ffmpeg';P=F.with_name('ffprobe');os.environ['PATH']=str(F.parent)+':'+os.environ['PATH'];os.environ['GATE_GROUP']='DS-47'
sys.path.insert(0,str(R/'.claude/skills/_shared/hyperframes'));import composite as C
fps=30000/1001;N=1769;dur=N/fps;Q=W/'cache';M=W/'review/media';plan=json.loads((B/'edit-plan.json').read_text())
assert sum(x['frames'] for x in plan['pieces'])==N
def ff(a):subprocess.run([str(F),'-nostdin','-v','error','-y']+list(map(str,a)),check=True)
def valid(p,n):
 d=json.loads(subprocess.check_output([str(P),'-v','error','-select_streams','v:0','-show_entries','stream=width,height,pix_fmt,r_frame_rate,nb_frames','-of','json',str(p)]))['streams'][0]
 assert (d['width'],d['height'],d['pix_fmt'],d['r_frame_rate'],int(d['nb_frames']))==(1080,1920,'yuv420p','30000/1001',n),(p,d)
# Keep every decoded pixel of the approved 300-frame intro/context, without a new picture encode.
prefix=Q/'approved-intro-300.mp4'
if not prefix.exists():ff(['-i',E/'review/media/V-Taper Exercises SFC R4 - revised intro.mp4','-map','0:v:0','-an','-c:v','copy',prefix])
valid(prefix,300)
rest=Q/'rest-captioned-v2.mp4'
if not rest.exists():
 # Shift cue data instead of picture timestamps: fractional setpts caused a duplicated first frame in candidate1.
 def sec(t):
  h,m,s=t.split(':');return int(h)*3600+int(m)*60+float(s)
 def ts(t):
  n=round(t*100);return f'{n//360000}:{n//6000%60:02d}:{n//100%60:02d}.{n%100:02d}'
 lines=[]
 for line in (W/'captions.ass').read_text().splitlines():
  if line.startswith('Dialogue:'):
   p=line.split(',',9);a,b=sec(p[1])-300/fps,sec(p[2])-300/fps
   if b<=0:continue
   p[1],p[2]=ts(max(a,0)),ts(b);line=','.join(p)
  lines.append(line)
 localass=Q/'rest-captions-v2.ass';localass.write_text('\n'.join(lines)+'\n')
 enc=subprocess.Popen([str(F),'-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-framerate','30000/1001','-i','-','-frames:v',str(N-300),'-vf',f"ass={localass},scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setsar=1",'-fps_mode','passthrough','-c:v','libx264','-crf','17','-preset','fast','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',str(rest)],stdin=subprocess.PIPE)
 title=C._Track(str(A/'hf/renders/T01.mov'),0,N,False,(1080,150))
 base=C.reader(str(B/'cache/base.mp4'),start=324,n=628,wh=(1080,1920));opening=C.reader(str(B/'cache/opening-picture-timed.mp4'),start=300,n=628,wh=(1080,1920))
 for i in range(300,928):
  raw=next(base);old=next(opening)
  im=raw.copy() if i<420 or i>=900 else old.copy()
  im[:130]=title.frame(i)[:130];enc.stdin.write(np.ascontiguousarray(im).tobytes())
 for i,im in enumerate(C.reader(str(D/'body-cache/near-warning-4.mp4'),wh=(1080,1920)),928):
  assert i<1108;im=im.copy();im[:130]=title.frame(i)[:130];enc.stdin.write(np.ascontiguousarray(im).tobytes())
 track=json.loads((A/'records/vacuum-track.json').read_text())['crop_center']
 src=subprocess.Popen([str(F),'-v','error','-i',str(A/'review/media/B0428-graded.mp4'),'-vf','scale=in_color_matrix=bt709:in_range=tv,format=rgb24','-f','rawvideo','-'],stdout=subprocess.PIPE)
 for j in range(278):
  b=src.stdout.read(1920*1080*3);assert len(b)==1920*1080*3
  im=np.frombuffer(b,np.uint8).reshape(1080,1920,3);cx=track[j];left=round(cx-330)
  stage=np.array(Image.fromarray(im[:,left:left+660]).resize((1080,1768),Image.Resampling.LANCZOS));frame=np.zeros((1920,1080,3),np.uint8);frame[152:]=stage;frame[:130]=title.frame(1108+j)[:130];enc.stdin.write(frame.tobytes())
 src.kill();src.stdout.close();src.wait()
 for i,im in enumerate(C.reader(str(D/'body-cache/original-portrait-6.mp4'),wh=(1080,1920)),1386):
  assert i<N;im=im.copy();im[:130]=title.frame(i)[:130];enc.stdin.write(np.ascontiguousarray(im).tobytes())
 enc.stdin.close();assert enc.wait()==0
valid(rest,N-300)
con=Q/'picture-concat-v2.txt';con.write_text(''.join("file '"+str(x)+"'\n" for x in [prefix,rest]));picture=Q/'picture-v2.mp4'
if not picture.exists():ff(['-f','concat','-safe','0','-i',con,'-an','-c:v','copy',picture])
valid(picture,N)
out=M/'V-Taper Exercises SFC R5 - full film v2.mp4'
if not out.exists():ff(['-i',picture,'-i',B/'cache/voice-A-cut.wav','-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','256k','-ar','48000','-ac','2','-t',dur,'-movflags','+faststart',out])
valid(out,N)
phone=M/'V-Taper Exercises SFC R5 - full film v2 - REVIEW 540p.mp4'
if not phone.exists():ff(['-i',out,'-vf','scale=540:960:in_color_matrix=bt709:out_color_matrix=bt709:in_range=tv:out_range=tv','-c:v','libx264','-crf','19','-preset','fast','-c:a','copy','-movflags','+faststart',phone])
(W/'records/render-v2.json').write_text(json.dumps({'master':str(out),'sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'frames':N,'duration':dur,'prefix':'Exact approved R4 300 video frames stream copied','voice':'Exact R2 voice-A-cut.wav, AAC encoding only; prior cuts not repeated','newGeneration':False},indent=2))
print('FULL_FILM_RENDERED',dur,flush=True)

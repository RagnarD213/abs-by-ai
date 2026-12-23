from pathlib import Path
import subprocess,json,os,hashlib,sys
import numpy as np,cv2
from PIL import Image,ImageDraw
R=Path('/Users/danielrose/Projects/Claude/Projects/Abs By AI');W=Path(__file__).resolve().parents[1];F=R/'Media/video_edit/bin/ffmpeg';V=W/'review/media/DS-47 R2 - opening checked.mp4';D=Path('/tmp/absbyai-scratch/DS-47/r2-opening');D.mkdir(parents=True,exist_ok=True);E=W/'evidence';os.environ['PATH']=str(F.parent)+':'+os.environ['PATH']
def ff(a):subprocess.run([str(F),'-nostdin','-v','error','-y']+list(map(str,a)),check=True)
# Native index selections, sufficient decode lead-in by sequential decode from frame zero.
ff(['-i',V,'-vf',r'select=between(n\,240\,419)+between(n\,900\,927),scale=540:960:in_color_matrix=bt709:in_range=tv','-vsync','0',D/'talk-%04d.jpg'])
paths=sorted(D.glob('talk-*.jpg'));indices=list(range(240,420))+list(range(900,928));assert len(paths)==len(indices)==208
r=subprocess.run([str(Path.home()/'.cache/absbyai/facebox')]+list(map(str,paths)),capture_output=True,text=True,check=True);(E/'opening-faces-native.txt').write_text(r.stdout);rows=[]
for g,line in zip(indices,r.stdout.splitlines()):
 p,b=line.split('\t');assert b not in ['none','error'],(g,b);box=list(map(int,b.split()));x0,y0,x1,y1=box;rows.append(dict(frame=g,t=g*1001/30000,box=box,crown_bound=y0-.65*(x1-x0)))
pick=sorted(set(list(range(0,len(paths),7))+[int(np.argmin([x['crown_bound'] for x in rows]))]));MD=D/'masks';MD.mkdir(exist_ok=True)
subprocess.run([str(R/'.claude/skills/shorts/reference/recentre/personmask'),str(MD)]+[str(paths[i]) for i in pick],capture_output=True,text=True,check=True);hair=[];thumb=[]
for i in pick:
 im=Image.open(paths[i]).convert('RGB');m=np.array(Image.open(MD/(paths[i].stem+'.mask.png')).convert('L'));n,l,s,c=cv2.connectedComponentsWithStats((m>127).astype('uint8'),8);comp=1+int(np.argmax(s[1:,cv2.CC_STAT_AREA]));person=l==comp;ys=np.where(person.sum(1)>=10)[0];assert len(ys);top=int(ys[0]);hair.append(dict(frame=indices[i],hair_top_1080=top*2,title_gap_1080=top*2-150));di=ImageDraw.Draw(im);di.line([150,top,400,top],fill='#ff77ff',width=2);di.line([0,75,540,75],fill='#00ffff',width=2);im=im.crop((100,0,440,350)).resize((272,280));ImageDraw.Draw(im).text((5,5),f'{indices[i]/29.97003:.2f}s',fill='white');thumb.append(im)
sheet=Image.new('RGB',(272*5,300*((len(thumb)+4)//5)),'#111111')
for i,im in enumerate(thumb):sheet.paste(im,((i%5)*272,(i//5)*300))
sheet.save(E/'opening-hair-proof.jpg');data=dict(video=str(V),sha256=hashlib.sha256(V.read_bytes()).hexdigest(),presenterFrames=208,faceDetections=len(rows),min_actual_hair_1080=min(x['hair_top_1080'] for x in hair),min_title_gap_1080=min(x['title_gap_1080'] for x in hair),actual_mask_frames=hair,all_frame_conservative_crown_min_1080=2*min(x['crown_bound'] for x in rows),notes=['All actual full-screen presenter frames receive a native-frame face envelope. Actual crown segmentation every seven frames plus worst envelope frame. Editor must inspect crown proof and motion. Original portrait size is preserved. No crop tracking translation possible at full source width.'])
(E/'opening-framing.json').write_text(json.dumps(data,indent=2)+'\n');print('FRAMING', {k:v for k,v in data.items() if k not in ['actual_mask_frames','notes']},flush=True)
for t,n in [(2.8,'opening-poster.jpg'),(17.0,'study-poster.jpg')]:ff(['-ss',t,'-i',V,'-frames:v',1,'-vf','scale=540:960:in_color_matrix=bt709:in_range=tv',W/'review/media'/n])
# Stream all frames to decode validation; explicit PCM compare to selected, sample-cut Voice A.
ff(['-i',V,'-f','null','-']);audio=W/'cache/opening-audio.wav';ff(['-i',V,'-vn','-c:a','pcm_s24le',audio])
from scipy.io import wavfile
sr,x=wavfile.read(str(audio));sy,y=wavfile.read(str(W/'cache/voice-A-cut.wav'));n=min(len(x),round(928*1001/30000*sr));x=x[:n];y=y[:n];lag=[]
for st in [0,8,15,23,28]:
 a=int(st*sr);b=min(a+sr,n);lag.append(float(np.corrcoef(x[a:b,0],y[a:b,0])[0,1]))
(E/'opening-audio-preservation.json').write_text(json.dumps(dict(selectedVoice='A Natural Warmth',sample_cut_only=True,source_sha256=hashlib.sha256((W.parent/'round1/audio/voice-A.wav').read_bytes()).hexdigest(),source_rate=sy,render_rate=sr,stereo=x.shape[1],aac_pcm_correlation_by_window=lag,min_correlation=min(lag)),indent=2)+'\n');assert min(lag)>.98
print('AUDIO_PRESERVED',min(lag),flush=True)

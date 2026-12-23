from pathlib import Path
import os,sys,json,subprocess,hashlib
import numpy as np,cv2
from PIL import Image,ImageDraw
from scipy.io import wavfile
R=Path('/Users/danielrose/Projects/Claude/Projects/Abs By AI');W=Path(__file__).resolve().parents[1];F=R/'Media/video_edit/bin/ffmpeg';P=F.with_name('ffprobe');os.environ['PATH']=str(F.parent)+':'+os.environ['PATH'];E=W/'evidence';C=W/'cache';fps=30000/1001
records=[];refsr,ref=wavfile.read(W.parent/'round2/cache/voice-A-cut.wav');payload=None
for k in 'D':
 v=W/'review/media/V-Taper Exercises SFC R4 - revised intro.mp4';info=json.loads(subprocess.check_output([str(P),'-v','error','-show_streams','-show_format','-of','json',str(v)]));vi=next(s for s in info['streams'] if s['codec_type']=='video');au=next(s for s in info['streams'] if s['codec_type']=='audio');assert(vi['width'],vi['height'],vi['nb_frames'],vi['r_frame_rate'])==(1080,1920,'300','30000/1001');assert au['channels']==2 and au['sample_rate']=='48000'
 out=C/f'audio-{k}.wav';subprocess.run([str(F),'-v','error','-y','-i',str(v),'-vn','-c:a','pcm_s24le',str(out)],check=True);sr,a=wavfile.read(out);assert sr==refsr;n=min(len(a),len(ref),480480);cor=[float(np.corrcoef(a[i:i+sr,0],ref[i:i+sr,0])[0,1]) for i in [0,2*sr,5*sr,8*sr]];assert min(cor)>.99
 # Exact compressed audio packet payload, independent of mp4 container metadata.
 b=subprocess.check_output([str(F),'-v','error','-i',str(v),'-vn','-c:a','copy','-f','adts','-']);h=hashlib.sha256(b).hexdigest();old=subprocess.check_output([str(F),'-v','error','-i',str(W.parent/'round3/review/media-v2/Intro-D.mp4'),'-vn','-c:a','copy','-f','adts','-']);assert hashlib.sha256(old).hexdigest()==h
 cmd=[str(F),'-v','error','-i',str(v),'-vf','scale=540:960:in_color_matrix=bt709:in_range=tv,format=rgb24','-f','rawvideo','-'];p=subprocess.Popen(cmd,stdout=subprocess.PIPE);prev=None;motion=[];picked={};field=[]
 picks=[0,40,74,76,80,86,109,111,116,119,121,128,140,170,194,195,196,197,205,220,240,260,280,299]
 for i in range(300):
  b=p.stdout.read(540*960*3);assert len(b)==540*960*3;(a:=np.frombuffer(b,np.uint8).reshape(960,540,3))
  # Field patch excludes title/photograph/lines/label/captions. Continuous colour motion is intentional.
  patch=a[830:850,15:90].astype(float)
  if i<196:
   if prev is not None:field.append(float(np.mean(np.abs(patch-prev))))
   prev=patch
  if i in picks:picked[i]=Image.fromarray(a).copy()
 p.stdout.close();assert p.wait()==0
 sh=Image.new('RGB',(270*6,500*4),'#152233');d=ImageDraw.Draw(sh)
 for j,i in enumerate(picks):
  im=picked[i];im.thumbnail((270,480));x=j%6*270;y=j//6*500;sh.paste(im,(x,y+20));d.text((x+5,y+3),f'{k} f{i} {i/fps:.3f}s',fill='white')
 sh.save(E/f'{k}-native-sequence.jpg')
 for i in [74,80,109,116,119,128,140,195,196,197]:picked[i].save(E/f'{k}-native-{i:03d}.png')
 records.append(dict(id=k,sha256=hashlib.sha256(v.read_bytes()).hexdigest(),frames=300,width=1080,height=1920,fps=vi['r_frame_rate'],audio_sha256=h,aac_pcm_correlations=cor,field_adjacent_mean_min=min(field),field_adjacent_mean_median=float(np.median(field)),field_pairs=len(field),note='Still photograph is intentionally static. Blue field motion measured separately. Labels and V lines are word-timed; exact native-index sequence retained for visual review.'))
 print('CHECKED',k,'audio',min(cor),'field',min(field),flush=True)
# Common return-to-camera gets an all-native-frame head envelope and actual hair masks every7frames.
D=C/'camera-frames';D.mkdir(exist_ok=True);v=W/'review/media/V-Taper Exercises SFC R4 - revised intro.mp4';subprocess.run([str(F),'-v','error','-y','-i',str(v),'-vf',r'select=gte(n\,196),scale=540:960:in_color_matrix=bt709:in_range=tv','-vsync','0',str(D/'talk-%04d.jpg')],check=True)
paths=sorted(p for p in D.glob('talk-*.jpg') if not p.name.startswith('._'));assert len(paths)==104
r=subprocess.run([str(Path.home()/'.cache/absbyai/facebox')]+list(map(str,paths)),capture_output=True,text=True,check=True);rows=[]
for j,line in enumerate(r.stdout.splitlines()):
 name,b=line.split('\t');assert b not in ['none','error'];box=list(map(int,b.split()));x0,y0,x1,y1=box;rows.append(dict(frame=196+j,box=box,crown_bound=y0-.65*(x1-x0)))
pick=sorted(set(list(range(0,104,7))+[int(np.argmin([x['crown_bound'] for x in rows]))]));MD=D/'masks';MD.mkdir(exist_ok=True);subprocess.run([str(R/'.claude/skills/shorts/reference/recentre/personmask'),str(MD)]+[str(paths[i]) for i in pick],capture_output=True,text=True,check=True);hair=[];sh=Image.new('RGB',(272*4,300*((len(pick)+3)//4)),'#111111')
for j,i in enumerate(pick):
 im=Image.open(paths[i]).convert('RGB');m=np.array(Image.open(MD/(paths[i].stem+'.mask.png')).convert('L'));n,l,s,c=cv2.connectedComponentsWithStats((m>127).astype('uint8'),8);comp=1+int(np.argmax(s[1:,cv2.CC_STAT_AREA]));person=l==comp;ys=np.where(person.sum(1)>=10)[0];top=int(ys[0]);hair.append(dict(frame=196+i,hair_top_1080=top*2,title_gap_1080=top*2-130));d=ImageDraw.Draw(im);d.line([150,top,400,top],fill='#ff77ff',width=2);d.line([0,65,540,65],fill='#00ffff',width=2);im=im.crop((100,0,440,350)).resize((272,280));ImageDraw.Draw(im).text((4,4),f'{(196+i)/fps:.2f}s',fill='white');sh.paste(im,((j%4)*272,(j//4)*300))
sh.save(E/'camera-hair-proof.jpg');camera=dict(native_camera_frames=104,face_detections=len(rows),min_hair_top_1080=min(x['hair_top_1080'] for x in hair),min_title_gap_1080=min(x['title_gap_1080'] for x in hair),mask_frames=hair,all_face_envelopes=rows);assert camera['min_hair_top_1080']>=20 and camera['min_title_gap_1080']>=20
(E/'camera-framing.json').write_text(json.dumps(camera,indent=2)+'\n');(E/'options-checks.json').write_text(json.dumps(records,indent=2)+'\n');print('ALL_OPTIONS_CHECKED',flush=True)

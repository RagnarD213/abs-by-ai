from pathlib import Path
import os,sys,json,subprocess,hashlib
import numpy as np,cv2
from PIL import Image,ImageDraw
R=Path('/Users/danielrose/Projects/Claude/Projects/Abs By AI');W=Path(__file__).resolve().parents[1];F=R/'Media/video_edit/bin/ffmpeg';os.environ['PATH']=str(F.parent)+':'+os.environ['PATH'];os.environ['GATE_GROUP']='DS-47'
sys.path.insert(0,str(R/'.claude/skills/_shared/hyperframes'));import composite as C
V=W/'review/media/V-Taper Exercises SFC R5 - full film v2.mp4';E=W/'evidence-v2';S=Path('/tmp/absbyai-scratch/DS-47/r5-native-v2');S.mkdir(parents=True,exist_ok=True);fps=30000/1001;H=hashlib.sha256(V.read_bytes()).hexdigest()
camera=list(range(196,420))+list(range(900,1108))+list(range(1386,1769));demos=list(range(1108,1386));paths=[];inds=[];picks=set([0,1,2,1763,1764,1765,1766,1767,1768]);joins=[196,300,420,560,660,900,928,1108,1386]
for n in joins:picks.update(range(n-4,n+5))
thumbs={};motion=[];prev=None
def native_reader():
 p=subprocess.Popen([str(F),'-v','error','-i',str(V),'-vf','scale=540:960:in_color_matrix=bt709:in_range=tv,format=rgb24','-vsync','0','-f','rawvideo','-'],stdout=subprocess.PIPE)
 while True:
  b=p.stdout.read(540*960*3)
  if not b:break
  assert len(b)==540*960*3
  yield np.frombuffer(b,np.uint8).reshape(960,540,3)
 p.stdout.close();assert p.wait()==0
for i,im in enumerate(native_reader()):
 assert i<1769
 if i in camera or i in demos:
  p=S/f'n-{i:04d}.jpg';Image.fromarray(im).save(p,quality=95);paths.append(p);inds.append(i)
 if i in picks:thumbs[i]=im.copy()
 if prev is not None:motion.append(float(np.abs(im.astype(float)-prev).mean()))
 prev=im.astype(float)
assert i==1768
rows=[]
for k in range(0,len(paths),150):
 r=subprocess.run([str(Path.home()/'.cache/absbyai/facebox')]+list(map(str,paths[k:k+150])),capture_output=True,text=True,check=True)
 for n,line in zip(inds[k:k+150],r.stdout.splitlines()):
  name,b=line.split('\t');box=list(map(int,b.split())) if b not in ['none','error'] else None
  rows.append({'frame':n,'box':box,'conservative_crown':None if box is None else box[1]-.65*(box[2]-box[0])})
by={x['frame']:x for x in rows};maskinds=set(inds[::7]+[n for n in picks if n in inds])
for a,b in [(196,420),(900,928),(928,1108),(1108,1386),(1386,1769)]:
 valid=[x for x in rows if a<=x['frame']<b and x['box'] is not None]
 assert valid;(maskinds.add(min(valid,key=lambda x:x['conservative_crown'])['frame']))
MD=S/'masks';MD.mkdir(exist_ok=True);maskpaths=[S/f'n-{i:04d}.jpg' for i in sorted(maskinds)]
for k in range(0,len(maskpaths),100):subprocess.run([str(R/'.claude/skills/shorts/reference/recentre/personmask'),str(MD)]+list(map(str,maskpaths[k:k+100])),capture_output=True,text=True,check=True)
hair=[]
for n in sorted(maskinds):
 m=np.array(Image.open(MD/f'n-{n:04d}.mask.png').convert('L'));nn,l,s,c=cv2.connectedComponentsWithStats((m>127).astype('uint8'),8);assert nn>1
 comp=1+int(np.argmax(s[1:,cv2.CC_STAT_AREA]));person=l==comp;ys=np.where(person.sum(1)>=10)[0];assert len(ys)
 top=int(ys[0])*2;hair.append({'frame':n,'hair_top_1080':top,'gap_to_title':top-130});assert top-130>=20,(n,top)
# Independent second segmenter, every native presenter/demo frame; title ends at row65 in this decode.
import mediapipe as mp
seg=mp.solutions.selfie_segmentation.SelfieSegmentation(model_selection=0);edge=[]
for n in inds:
 box=by[n]['box'];im=np.array(Image.open(S/f'n-{n:04d}.jpg').convert('RGB'))
 if box is None:
  edge.append({'frame':n,'valid':False,'reason':'face missing'});continue
 x0,y0,x1,y1=box;lo=max(0,x0-25);hi=min(540,x1+25);crop=im[65:400,lo:hi];mask=seg.process(np.ascontiguousarray(crop)).segmentation_mask
 # Independent classifier is checked in the face-centre band, avoiding outstretched arms.
 band=mask[:,max(0,(hi-lo)//2-30):min(hi-lo,(hi-lo)//2+30)];frac=(band[:10]>.65).mean();edge.append({'frame':n,'valid':True,'head_at_header_edge_frac':float(frac)})
seg.close()
minhair=min(hair,key=lambda x:x['gap_to_title']);proofs=sorted(hair,key=lambda x:x['gap_to_title'])[:12];sh=Image.new('RGB',(340*4,350*3),'#111111')
for j,r in enumerate(proofs):
 n=r['frame'];im=Image.open(S/f'n-{n:04d}.jpg').convert('RGB');d=ImageDraw.Draw(im);d.line([0,65,540,65],fill='#00ffff',width=2);d.line([100,r['hair_top_1080']//2,440,r['hair_top_1080']//2],fill='#ff77ff',width=2);im=im.crop((80,0,440,350)).resize((340,330));ImageDraw.Draw(im).text((5,5),f'{n/fps:.3f}s gap {r["gap_to_title"]}px',fill='white');sh.paste(im,((j%4)*340,(j//4)*350))
sh.save(E/'tightest-hair.jpg')
for n in joins+[0,1768]:
 ns=sorted(i for i in range(n-4,n+5) if i in thumbs);sh=Image.new('RGB',(270*len(ns),500),'#101923')
 for j,k in enumerate(ns):
  im=Image.fromarray(thumbs[k]).resize((270,480));sh.paste(im,(270*j,20));ImageDraw.Draw(sh).text((270*j+4,2),f'f{k} {k/fps:.3f}s',fill='white')
 sh.save(E/f'native-boundary-{n:04d}.jpg')
report={'video_sha256':H,'native_frames':1769,'all_frame_face_rows':rows,'mask_measurements':hair,'minimum_gap':minhair,'independent_everyframe_edge':edge,'missing_faces':[x['frame'] for x in rows if x['box'] is None],'edge_candidates':[x for x in edge if x.get('head_at_header_edge_frac',0)>.1],'all_adjacent_motion_min':min(motion)}
(E/'native-framing.json').write_text(json.dumps(report,indent=2));print('NATIVE_CHECK',len(rows),'frames; masks',len(hair),'min_gap',minhair,'missing',report['missing_faces'],'edge_candidates',len(report['edge_candidates']),flush=True)

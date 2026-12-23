from pathlib import Path
import subprocess,json,os,hashlib
from PIL import Image,ImageDraw
import numpy as np,cv2
R=Path('/Users/danielrose/Projects/Claude/Projects/Abs By AI');W=Path(__file__).resolve().parents[1];F=R/'Media/video_edit/bin/ffmpeg';D=Path('/tmp/absbyai-scratch/DS-55/lookcheck');D.mkdir(exist_ok=True,parents=True);out=W/'evidence';V=W/'review/media/colour-A-silent.mp4';os.environ['PATH']=str(F.parent)+':'+os.environ['PATH']
subprocess.run([str(F),'-nostdin','-v','error','-y','-i',str(V),str(D/'frame-%04d.jpg')],check=True)
paths=sorted(D.glob('frame-*.jpg'));r=subprocess.run([str(Path.home()/'.cache/absbyai/facebox')]+list(map(str,paths)),capture_output=True,text=True,check=True);(out/'faces-native.txt').write_text(r.stdout);rows=[]
for i,line in enumerate(r.stdout.splitlines()):
 p,b=line.split('\t');box=None if b in ['none','error'] else list(map(int,b.split()));rows.append(dict(frame=i,t=i*1001/30000,box=box))
assert all(x['box'] is not None for x in rows), 'Unresolved missing face detection'
# Conservative crown envelope calibrated on actual sunlit source proof frames. Not the old bright-wall hair detector.
# Source crown runs ~0.35 face widths above Vision top; use 0.65 as a generous enclosing envelope, then inspect all proof frames.
for row in rows:
 x0,y0,x1,y1=row['box'];row['crown_envelope_y']=y0-.65*(x1-x0);row['head_x']=(x0+x1)/2
assert min(r['crown_envelope_y'] for r in rows)>10
sysroot=R/'.claude/skills/_shared/cut';import sys;sys.path.insert(0,str(sysroot));import landing
n=np.arange(len(rows));raw=np.array([r['head_x'] for r in rows]);ns,c,meta=landing.vertical_track(n,raw,[dict(n0=0,n1=len(n))],540)
stats=landing.motion_stats(n,raw,np.full_like(raw,270),[dict(n0=0,n1=len(n))],540)
# No reframing in this size-comparison sample. Record original camera offset instead of claiming a centred final track.
report=dict(video=str(V),sha256=hashlib.sha256(V.read_bytes()).hexdigest(),frames=len(rows),all_frame_face_detections=len(rows),conservative_min_crown_clearance_at1080=min(r['crown_envelope_y'] for r in rows)*2,calibration='Crown seen around 0.35 face widths above face-box top; conservative 0.65-width envelope inspected on 4 fps proof sheet. Final tracking not applied to look samples.',original_camera_offset=stats,planned_shared_track_stats=landing.motion_stats(ns,np.interp(ns,n,raw),c,[dict(n0=0,n1=len(n))],540),status='requires editor visual proof inspection',rows=rows)
pick=list(range(0,len(rows),7));MD=D/'masks';MD.mkdir(exist_ok=True)
subprocess.run([str(R/'.claude/skills/shorts/reference/recentre/personmask'),str(MD)]+[str(paths[i]) for i in pick],capture_output=True,text=True,check=True)
hair=[]
for i in pick:
 m=np.asarray(Image.open(MD/(paths[i].stem+'.mask.png')).convert('L'))
 ncomp,labs,stats,centroids=cv2.connectedComponentsWithStats((m>127).astype('uint8'),8)
 assert ncomp>1, 'Missing presenter mask'
 comp=1+int(np.argmax(stats[1:,cv2.CC_STAT_AREA]));person=labs==comp
 ys=np.where(person.sum(axis=1)>=10)[0];assert len(ys), 'No calibrated crown run'
 top=int(ys[0]);hair.append(dict(frame=i,t=i*1001/30000,top_px_540=top,top_px_1080=2*top,enclosing_bound_px_540=rows[i]['crown_envelope_y']))
 rows[i]['measured_hair_top']=top
assert min(r['top_px_1080'] for r in hair)>=20, 'Hair clipped in actual presenter mask'
assert all(r['top_px_540']>=r['enclosing_bound_px_540'] for r in hair), 'Conservative every-frame edge envelope contradicted by mask'
report['actual_hair_mask_4fps']=hair;report['actual_hair_min_px_at1080']=min(r['top_px_1080'] for r in hair)
report['edge_check_method']='Every-frame independent face/crown enclosing envelope, source-calibrated against 4fps actual hair masks; not used as the actual hair measurement.'
report['status']='measurements complete; editor must inspect actual crown proof'
(out/'look-framing.json').write_text(json.dumps(report,indent=2));thumbs=[]
for i in pick:
 im=Image.open(paths[i]).convert('RGB');d=ImageDraw.Draw(im);x0,y0,x1,y1=rows[i]['box'];d.rectangle([x0,y0,x1,y1],outline='#00ffff',width=2);d.line([x0,rows[i]['crown_envelope_y'],x1,rows[i]['crown_envelope_y']],fill='#00ff00',width=2);d.line([x0,rows[i]['measured_hair_top'],x1,rows[i]['measured_hair_top']],fill='#ff66ff',width=2);im=im.crop((110,0,410,350)).resize((240,280));ImageDraw.Draw(im).text((4,4),f'{i/29.97003:.2f}s',fill='white');thumbs.append(im)
sheet=Image.new('RGB',(240*6,300*((len(thumbs)+5)//6)), '#111111')
for i,im in enumerate(thumbs):sheet.paste(im,((i%6)*240,(i//6)*300))
sheet.save(out/'hair-proof.jpg');print(json.dumps({k:v for k,v in report.items() if k!='rows'}),flush=True)

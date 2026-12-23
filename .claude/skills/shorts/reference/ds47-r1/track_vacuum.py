from pathlib import Path
import subprocess,sys,json,numpy as np
R=Path('/Users/danielrose/Projects/Claude/Projects/Abs By AI');W=Path(__file__).resolve().parents[1];F=R/'Media/video_edit/bin/ffmpeg';D=Path('/tmp/absbyai-scratch/DS-47/vacuum-heads');D.mkdir(exist_ok=True,parents=True);P=W/'review/media/B0428-graded.mp4';subprocess.run([str(F),'-nostdin','-v','error','-y','-i',str(P),'-t','9.4','-q:v','3',str(D/'f%04d.jpg')],check=True)
paths=sorted(D.glob('f*.jpg'));r=subprocess.run([str(Path.home()/'.cache/absbyai/facebox')]+list(map(str,paths)),capture_output=True,text=True,check=True);(W/'evidence/vacuum-heads-native.txt').write_text(r.stdout);xs=[]
for line in r.stdout.splitlines():
 p,b=line.split('\t');box=None if b in ['none','error'] else list(map(int,b.split()));xs.append((box[0]+box[2])/2 if box else np.nan)
x=np.array(xs);assert np.isfinite(x[0]),'First-frame head not detected';valid=np.isfinite(x);assert valid.mean()>.98,'Missing head evidence';n=np.arange(len(x));x=np.interp(n,n[valid],x[valid]);sys.path.insert(0,str(R/'.claude/skills/_shared/cut'));import landing
ns,c,meta=landing.vertical_track(n,x,[dict(n0=0,n1=len(n))],608);cx=np.interp(n,ns,c);rep=dict(source=str(P),frames=len(x),detected_frames=int(valid.sum()),head_x=x.tolist(),crop_center=cx.tolist(),stats=landing.motion_stats(n,x,cx,[dict(n0=0,n1=len(n))],608),method='Shared landing.vertical_track at native frame rate, actual first-frame face centre; crop retains full source height.');(W/'records/vacuum-track.json').write_text(json.dumps(rep,indent=2));print(rep['stats'],flush=True)

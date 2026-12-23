from pathlib import Path
import json,subprocess,os,hashlib
R=Path('/Users/danielrose/Projects/Claude/Projects/Abs By AI');W=Path(__file__).resolve().parents[1];F=R/'Media/video_edit/bin/ffmpeg';os.environ['PATH']=str(F.parent)+':'+os.environ['PATH'];P=json.loads((W.parent/'round2/edit-plan.json').read_text());C=W/'body-cache';C.mkdir(exist_ok=True)
for i in [4,6]:
 p=P['pieces'][i];dest=C/f'original-portrait-{i}.mp4';key={'source':P['source'],'start':p['start'],'frames':p['frames'],'crop':'original portrait','grade':'B richer contrast'};stamp=dest.with_suffix('.cache.json')
 if dest.exists() and stamp.exists() and json.loads(stamp.read_text())==key:continue
 subprocess.run([str(F),'-nostdin','-v','error','-y','-ss',str(p['start']),'-i',P['source'],'-an','-frames:v',str(p['frames']),'-vf','colorbalance=rs=-0.015:bs=0.012,eq=contrast=1.09:saturation=1.10,scale=1080:1920:in_color_matrix=bt709:in_range=tv,setsar=1','-r','30000/1001','-c:v','libx264','-crf','17','-preset','fast','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',str(dest)],check=True);stamp.write_text(json.dumps(key,indent=2)+'\n');print('BODY_CACHE_READY',i,flush=True)
(C/'README.md').write_text('Prepared accepted original-portrait camera/grade components only, not a complete film or approved final assembly. The source join at30.964s still requires an intentional framing change or appropriate complete cover before full delivery. No same-framing naked cut is cleared by these caches. All other graphics and voice are preserved.\n')

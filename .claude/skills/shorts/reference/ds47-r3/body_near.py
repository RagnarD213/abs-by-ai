from pathlib import Path
import json,sys,subprocess,os
R=Path('/Users/danielrose/Projects/Claude/Projects/Abs By AI');W=Path(__file__).resolve().parents[1];F=R/'Media/video_edit/bin/ffmpeg';os.environ['GATE_GROUP']='DS-47';sys.path.insert(0,str(R/'.claude/skills/_shared/renderq'));import renderq
j=json.loads((W.parent/'round2/edit-plan.json').read_text());p=j['pieces'][4];out=W/'body-cache/near-warning-4.mp4'
with renderq.slot('DS47 warning fixed-near component six seconds',pool='quick',drives=[str(W),j['source']]):
 subprocess.run([str(F),'-nostdin','-v','error','-y','-ss',str(p['start']),'-i',j['source'],'-an','-frames:v',str(p['frames']),'-vf','crop=1926:3424:0:0,colorbalance=rs=-0.015:bs=0.012,eq=contrast=1.09:saturation=1.10,scale=1080:1920:in_color_matrix=bt709:in_range=tv,setsar=1','-r','30000/1001','-c:v','libx264','-crf','17','-preset','fast','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',str(out)],check=True)
print('NEAR_COMPONENT_RENDERED_NOT_JOIN_APPROVED',flush=True)

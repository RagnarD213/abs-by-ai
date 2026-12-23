from pathlib import Path
import subprocess,json,hashlib,os
from PIL import Image,ImageDraw,ImageFont
import numpy as np
R=Path('/Users/danielrose/Projects/Claude/Projects/Abs By AI');W=Path(__file__).resolve().parents[1];F=R/'Media/video_edit/bin/ffmpeg';os.environ['PATH']=str(F.parent)+':'+os.environ['PATH'];S=Path('/Volumes/Extreme/10:15 dan rose fitness shoot - green screen, outdoor shorts, outdoor b roll, studio backdrop/C1756.MP4');O=W/'review/media';O.mkdir(parents=True,exist_ok=True)
def ff(a):subprocess.run([str(F),'-nostdin','-v','error','-y']+list(map(str,a)),check=True)
G={'A':dict(name='Clean daylight',vf='colorbalance=rs=-0.015:bs=0.012,eq=contrast=1.04:saturation=1.02'), 'B':dict(name='Richer contrast',vf='colorbalance=rs=-0.015:bs=0.012,eq=contrast=1.09:saturation=1.10'), 'C':dict(name='Brighter skin',vf='colorbalance=rs=-0.015:bs=0.012,eq=contrast=1.025:brightness=0.012:saturation=1.04')}
C={'1':dict(name='Original portrait',crop=[0,0,2160,3840]),'2':dict(name='Slightly closer',crop=[80,100,2000,3556]),'3':dict(name='Closer still',crop=[140,140,1880,3342])}
# Same continuous, clean source passage in all moving look samples; voice is added after the audio bake-off.
for k,g in G.items():
 for t in [128.0,163.6]:
  ff(['-ss',t,'-i',S,'-an','-frames:v',1,'-vf',g['vf']+',scale=540:960:flags=lanczos:in_color_matrix=bt709:in_range=tv',O/f'colour-{k}-{t}.jpg'])
 ff(['-ss',200.62,'-i',S,'-t',12.7794,'-an','-vf',g['vf']+',scale=540:960:flags=lanczos:in_color_matrix=bt709:in_range=tv','-r','30000/1001','-c:v','libx264','-preset','fast','-crf','20','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-movflags','+faststart',O/f'colour-{k}-silent.mp4'])
 print('COLOUR',k,flush=True)
for k,c in C.items():
 for t in [128.0,163.6]:
  x,y,cw,ch=c['crop'];ff(['-ss',t,'-i',S,'-an','-frames:v',1,'-vf',f'crop={cw}:{ch}:{x}:{y},'+G['A']['vf']+',scale=540:960:flags=lanczos:in_color_matrix=bt709:in_range=tv',O/f'crop-{k}-{t}.jpg'])
 print('CROP',k,flush=True)
refs=[(R/'Claude Ad Videos/the cheat code for six pack abs - RA-14/the cheat code for six pack abs | claude | 9x16 | RA-14.mp4',6,'reference-pool.jpg'),(R/'Media/codex-video-trial/03a-organic-color-sample-v2/COLOR_SAMPLE_v2_30s.mp4',4,'reference-approved-colour.jpg')]
for p,t,n in refs:
 if p.exists():ff(['-ss',t,'-i',p,'-an','-frames:v',1,'-vf','scale=540:-2:in_color_matrix=bt709:in_range=tv',O/n])
(W/'look-options.json').write_text(json.dumps(dict(colours=G,crops=C,source_start=200.62,duration=12.7794,status='all_pending_Dan'),indent=2))
print('LOOK_READY',flush=True)

from pathlib import Path
import subprocess,json,os,sys
R=Path('/Users/danielrose/Projects/Claude/Projects/Abs By AI');W=Path(__file__).resolve().parents[1];F=R/'Media/video_edit/bin/ffmpeg';os.environ['PATH']=str(F.parent)+':'+os.environ['PATH'];sys.path.insert(0,str(R/'.claude/skills/_shared/hyperframes'));import vertical as V
j=json.loads((R/'Media/clip-library/catalog.json').read_text());rows=j['clips'];rows=rows.values() if isinstance(rows,dict) else rows;rows={r['id']:r for r in rows};L=Path('/Volumes/Extreme/_asset_library_stage/Abs By AI - Video Asset Library')
def ff(a):subprocess.run([str(F),'-nostdin','-v','error','-y']+list(map(str,a)),check=True)
for id in ['B0450','B0428']:
 r=rows[id];p=L/r['library_path'];out=W/f'review/media/{id}-graded.mp4'
 vf='eq=contrast=1.04:gamma=1.14:saturation=1.03,scale=1920:1080:in_color_matrix=bt709:in_range=tv'
 ff(['-i',p,'-t',r['duration'],'-an','-vf',vf,'-c:v','libx264','-crf',18,'-preset','fast','-r','30000/1001','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-movflags','+faststart',out])
 ff(['-ss',1.5,'-i',out,'-an','-frames:v',1,W/f'evidence/{id}-graded.jpg']);print('ASSET_READY',id,flush=True)
ss,box=V.media_card_scene('G02W',8.008,1300/1080,kicker='1. Side Laterals',caps=False);V.build([ss],W/'hf',render=True,snap=2)
(W/'hf/G02W-meta.json').write_text(json.dumps(dict(box=box,reason='The complete dumbbell raise spans wider than a portrait crop. Keep full source height and hand reach.',crop=[310,0,1300,1080]),indent=2))

from pathlib import Path
import os,sys,json,subprocess,hashlib,shutil
R=Path('/Users/danielrose/Projects/Claude/Projects/Abs By AI');W=Path(__file__).resolve().parents[1];F=R/'Media/video_edit/bin/ffmpeg';P=F.with_name('ffprobe');os.environ['PATH']=str(F.parent)+':'+os.environ['PATH'];os.environ['GATE_GROUP']='DS-47'
sys.path.insert(0,str(R/'.claude/skills/_shared/renderq'));import renderq
C=W/'cache';M=W/'review/media';M.mkdir(parents=True,exist_ok=True)
N=300;fps=30000/1001;dur=N/fps
# Exact R3 camera follow-through already repaired for130px header, not recomposed or reframed.
follow=W.parent/'round3/cache/follow-picture-v2.mp4';ass=W/'intro-captions.ass';shutil.copy2(W.parent/'round3/intro-captions.ass',ass)
s=ass.read_text();rows=[]
for line in s.splitlines():
 if line.startswith('Style: Intro,'):line=line.replace(',70,70,120,1',',70,70,90,1')
 rows.append(line)
ass.write_text('\n'.join(rows)+'\n')
def ff(a):subprocess.run([str(F),'-nostdin','-v','error','-y']+list(map(str,a)),check=True)
with renderq.slot('DS47 R4 narrated intro and phone copy',pool='quick',drives=[str(W)]):
 part=C/'intro-D-picture.mp4';ff(['-i',W/'hf/renders/V04D.mov','-an','-frames:v','196','-r','30000/1001','-vf','scale=in_color_matrix=bt601:in_range=tv:out_color_matrix=bt709:out_range=tv,format=yuv420p,setsar=1','-c:v','libx264','-crf','17','-preset','fast','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',part])
 for f in [part,follow]:
  d=json.loads(subprocess.check_output([str(P),'-v','error','-select_streams','v:0','-show_entries','stream=width,height,pix_fmt,r_frame_rate','-of','json',str(f)]))['streams'][0];assert(d['width'],d['height'],d['pix_fmt'],d['r_frame_rate'])==(1080,1920,'yuv420p','30000/1001'),d
 con=C/'concat.txt';con.write_text(''.join("file '"+str(f)+"'\n" for f in [part,follow]));joined=C/'context-picture.mp4';ff(['-f','concat','-safe','0','-i',con,'-c','copy',joined]);out=M/'V-Taper Exercises SFC R4 - revised intro.mp4'
 # Reuse the exact previously selected narration AAC packets, with no new sound processing.
 ff(['-i',joined,'-i',W.parent/'round3/review/media-v2/Intro-D.mp4','-map','0:v:0','-map','1:a:0','-frames:v',N,'-t',dur,'-vf',f'ass={ass}','-c:v','libx264','-crf','17','-preset','fast','-c:a','copy','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-movflags','+faststart',out])
 ff(['-i',out,'-vf','scale=540:960:in_color_matrix=bt709:out_color_matrix=bt709:in_range=tv:out_range=tv','-c:v','libx264','-crf','19','-preset','fast','-c:a','copy','-movflags','+faststart',M/'V-Taper Exercises SFC R4 - revised intro - REVIEW 540p.mp4'])
 ff(['-ss','4.9','-i',out,'-frames:v','1',M/'Photo-D.jpg'])
(W/'records/intro-render.json').write_text(json.dumps({'video':str(out),'sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'frames':N,'duration':dur,'introFrames':196,'cameraFrames':104,'audio':'stream-copied R3 selected A AAC; no processing','fullShortRendered':False},indent=2)+'\n');print('INTRO_READY',flush=True)

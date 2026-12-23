from pathlib import Path
import subprocess,json,sys,os
import numpy as np
from PIL import Image
R=Path('/Users/danielrose/Projects/Claude/Projects/Abs By AI');W=Path(__file__).resolve().parents[1];F=R/'Media/video_edit/bin/ffmpeg';os.environ['PATH']=str(F.parent)+':'+os.environ['PATH'];sys.path.insert(0,str(R/'.claude/skills/_shared/hyperframes'));import composite as C
P=json.loads((W/'edit-plan.json').read_text());rec=json.loads((W/'records/recommendation.json').read_text());voice=W/f'audio/voice-{rec["voice"]}.wav';offset=P['pieces'][-1]['out'];dur=P['duration']-offset;O=W/'review/media';fps=30000/1001;n=P['pieces'][-1]['frames']
def ff(a):subprocess.run([str(F),'-nostdin','-v','error','-y']+list(map(str,a)),check=True)
a=W/'audio/look-matched.wav';ff(['-ss',offset,'-i',voice,'-t',dur,'-c:a','pcm_s16le',a])
for k in 'ABC':
 v=O/f'colour-{k}-silent.mp4';out=O/f'colour-{k}.mp4';enc=subprocess.Popen([str(F),'-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','540x960','-framerate','30000/1001','-i','-','-i',str(a),'-map','0:v','-map','1:a','-frames:v',str(n),'-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','19','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',str(out)],stdin=subprocess.PIPE)
 h=C._Track(str(W/'hf/renders/T01.mov'),0,round(P['duration']*fps),False,(1080,150))
 for i,f in enumerate(C.reader(str(v),wh=(540,960))):
  if i>=n:break
  f=f.copy();f[:75]=np.asarray(Image.fromarray(h.frame(round(offset*fps)+i)).resize((540,75),Image.Resampling.LANCZOS));enc.stdin.write(f.tobytes())
 enc.stdin.close();assert enc.wait()==0;print('LOOK_MUX',k,flush=True)
ff(['-i',W/'review/media/reference-then-recommendation.m4a','-c:a','libmp3lame','-b:a','160k',O/'reference-then-recommendation.mp3'])

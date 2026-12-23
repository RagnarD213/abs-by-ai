from pathlib import Path
import subprocess,json,hashlib,os
R=Path('/Users/danielrose/Projects/Claude/Projects/Abs By AI');W=Path(__file__).resolve().parents[1];F=R/'Media/video_edit/bin/ffmpeg';O=W/'review/media';os.environ['PATH']=str(F.parent)+':'+os.environ['PATH'];rec=json.loads((W/'records/recommendation.json').read_text());voice=W/f'audio/voice-{rec["voice"]}.wav'
def ff(a):subprocess.run([str(F),'-nostdin','-v','error','-y']+list(map(str,a)),check=True)
for c in 'ABC':
 ff(['-i',O/f'colour-{c}-silent.mp4','-i',voice,'-map','0:v:0','-map','1:a:0','-t','12','-c:v','copy','-c:a','aac','-b:a','192k','-ar',48000,'-movflags','+faststart',O/f'colour-{c}.mp4'])
 # The silent intermediates are not linked from the review and are retained as picture caches.
ff(['-i',R/'.claude/skills/_shared/audio/reference/muhammad_16x9_voice.flac','-i',voice,'-filter_complex','[0:a]atrim=0:12,asetpts=PTS-STARTPTS,aformat=channel_layouts=stereo[r];[1:a]atrim=0:12,asetpts=PTS-STARTPTS[a];[r][a]concat=n=2:v=0:a=1[out]','-map','[out]','-c:a','libmp3lame','-b:a','160k',O/'reference-then-recommendation.mp3'])
files={p.name:dict(bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in O.iterdir() if p.suffix in ['.jpg','.mp3','.mp4'] and 'silent' not in p.name};(W/'records/media-hashes.json').write_text(json.dumps(files,indent=2));print('MUX_READY',flush=True)

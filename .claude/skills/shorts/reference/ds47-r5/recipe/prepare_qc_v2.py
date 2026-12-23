from pathlib import Path
import json,hashlib,subprocess,sys,os,wave
import numpy as np
from scipy.io import wavfile
R=Path('/Users/danielrose/Projects/Claude/Projects/Abs By AI');W=Path(__file__).resolve().parents[1];B=W.parent/'round2';E=W/'evidence-v2';Q=W/'cache';F=R/'Media/video_edit/bin/ffmpeg';os.environ['PATH']=str(F.parent)+':'+os.environ['PATH'];os.environ['GATE_GROUP']='DS-47'
V=W/'review/media/V-Taper Exercises SFC R5 - full film v2.mp4';H=hashlib.sha256(V.read_bytes()).hexdigest();fps=30000/1001;dur=1769/fps
def ff(a):return subprocess.run([str(F),'-nostdin','-v','error','-y']+list(map(str,a)),check=True)
def framehash(p):
 b=subprocess.check_output([str(F),'-v','error','-i',str(p),'-frames:v','300','-an','-pix_fmt','rgb24','-f','framemd5','-']);return [r.split(',')[-1].strip() for r in b.decode().splitlines() if not r.startswith('#')]
a=framehash(V);b=framehash(W.parent/'round4/review/media/V-Taper Exercises SFC R4 - revised intro.mp4');assert a==b and len(a)==300
(E/'approved-intro-preservation.json').write_text(json.dumps({'video_sha256':H,'decoded_native_RGB_frames_compared':300,'all_identical':True},indent=2))
# The metadata represents actual approved prefix caption positions, plus the new complete body.
ass=(W/'captions.ass').read_text();intro=(W.parent/'round4/intro-captions.ass').read_text();style=next(x for x in intro.splitlines() if x.startswith('Style: Intro'))
ass=ass if 'Style: Intro' in ass else ass.replace('[Events]',style+'\n[Events]');lines=[]
for line in ass.splitlines():
 if line.startswith('Dialogue:'):
  p=line.split(',',9);h,m,s=p[1].split(':');t=int(h)*3600+int(m)*60+float(s)
  if t<196/fps:p[3]='Intro'
  line=','.join(p)
 lines.append(line)
(W/'captions.ass').write_text('\n'.join(lines)+'\n')
words=json.loads((B/'words-final.json').read_text());words=[{'w':x['w'],'t':x['t0'],'e':x['t1']} for x in words]
(W/'words.json').write_text(json.dumps(words,indent=2))
cues=json.loads((W/'captions.json').read_text())
def st(t):
 n=round(t*1000);return f'{n//3600000:02d}:{n//60000%60:02d}:{n//1000%60:02d},{n%1000:03d}'
(W/'captions.srt').write_text('\n'.join(f'{i+1}\n{st(c["start"])} --> {st(c["end"])}\n{c["text"]}\n' for i,c in enumerate(cues)))
p=json.loads((B/'edit-plan.json').read_text());joins=[x['out'] for x in p['pieces'][1:]]
scenes=[(0,196,'APPROVED PHOTO D'),(196,420,'ORIGINAL PORTRAIT'),(420,660,'STUDY'),(660,900,'LATERAL DEMO'),(900,928,'ORIGINAL PORTRAIT'),(928,1108,'FIXED NEAR WARNING'),(1108,1386,'VACUUM DEMO'),(1386,1769,'ORIGINAL PORTRAIT')]
qp={'target_seconds':dur,'target_frames':1769,'fps':fps,'joins':sorted(set(joins+[300/fps,420/fps,660/fps,900/fps])),'audio_joins':joins,'covered':[[0,196/fps],[420/fps,900/fps],[1108/fps,1386/fps]],'punch':[[a/fps,b/fps,n] for a,b,n in scenes],'captions_ass':str(W/'captions.ass'),'srt':str(W/'captions.srt'),'words':words,'source_audio':str(B/'cache/voice-A-cut.wav'),'watch_log':str(E/'watch.json'),'evidence_contract':{'version':2,'video_sha256':H},'talking_head_windows':[{'beat':[a/fps,b/fps],'rect':[0,130,1080,1920],'motion':'fixed-wide'} for a,b,n in scenes if 'PORTRAIT' in n or 'WARNING' in n], 'graphic_regions':[{'name':'camera title','beat':[196/fps,dur],'rect':[0,0,1080,130]},{'name':'photo disclosure','beat':[0,196/fps],'rect':[150,1660,930,1722]}]}
(W/'qc-plan-v2.json').write_text(json.dumps(qp,indent=2));(W/'records/scenes.json').write_text(json.dumps(scenes,indent=2));(W/'records/audio-joins.json').write_text(json.dumps(joins))
ff(['-i',V,'-vn','-ac','1','-ar','48000','-c:a','pcm_s16le',Q/'delivered-mono.wav']);ff(['-i',V,'-vn','-c:a','pcm_s24le',Q/'delivered.wav'])
sr,a=wavfile.read(Q/'delivered.wav');sy,b=wavfile.read(B/'cache/voice-A-cut.wav');assert sr==sy
rows=[]
for t in range(59):
 lo=t*sr;hi=min((t+1)*sr,len(a),len(b));x=a[lo:hi,0].astype(float);y=b[lo:hi,0].astype(float);rows.append({'second':t,'correlation':float(np.corrcoef(x,y)[0,1]),'gain_db':float(20*np.log10(np.std(x)/np.std(y)))})
assert min(x['correlation'] for x in rows)>.99
(E/'voice-preservation.json').write_text(json.dumps({'video_sha256':H,'reference_sha256':hashlib.sha256((B/'cache/voice-A-cut.wav').read_bytes()).hexdigest(),'rows':rows},indent=2))
maps=json.loads((B/'records/audio-cut-map.json').read_text())
with wave.open(str(W.parent/'round1/audio/cut-raw.wav'),'rb') as f:
 params=f.getparams();chunks=[]
 for x in maps:
  lo,hi=round(x['oldStart']*f.getframerate()),round(x['oldEnd']*f.getframerate());f.setpos(lo);chunks.append(f.readframes(hi-lo))
with wave.open(str(Q/'untreated.wav'),'wb') as f:f.setparams(params);f.writeframes(b''.join(chunks))
sys.path.insert(0,str(R/'.claude/skills/_shared/audio'));import common as AC
ss,dd=AC.analysis_window(str(V));base=AC.stash_untreated(str(Q/'untreated.wav'),AC.pcm(str(Q/'untreated.wav'),ss=ss,dur=dd),note='Exact raw left lav selected ranges, same prior applied trims; full-film analysis window')
rp=Path(str(Q/'untreated.wav')+'.audio_untreated.json');d=json.loads(rp.read_text());d.update(source=str(Q/'untreated.wav'),source_sha256=hashlib.sha256((Q/'untreated.wav').read_bytes()).hexdigest(),window=[ss,dd]);rp.write_text(json.dumps(d,indent=2))
print('PREPARED_QC',H,flush=True)

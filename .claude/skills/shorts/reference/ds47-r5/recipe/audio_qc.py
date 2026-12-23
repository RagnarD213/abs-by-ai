from pathlib import Path
import os,sys,subprocess,json,hashlib
R=Path('/Users/danielrose/Projects/Claude/Projects/Abs By AI');W=Path(__file__).resolve().parents[1];V=W/'review/media/V-Taper Exercises SFC R5 - full film.mp4';os.environ['PATH']=str(R/'Media/video_edit/bin')+':'+os.environ['PATH'];os.environ['GATE_GROUP']='DS-47'
for args,name in [([str(R/'.claude/skills/_shared/audio/audio_gate.py'),str(V),'--untreated',str(W/'cache/untreated.wav.audio_untreated.json'),'--ab',str(W/'review/media/Voice comparison.mp4')],'audio-gate.log'),([str(R/'.claude/skills/_shared/audio/seamscan.py'),str(W/'cache/delivered-mono.wav'),'--joins',str(W/'records/audio-joins.json'),'--out',str(W/'evidence/audio-seams.json')],'audio-seams.log')]:
 p=subprocess.run([sys.executable]+args,capture_output=True,text=True);(W/'evidence'/name).write_text(p.stdout+p.stderr);print(name,'exit',p.returncode,p.stdout[-3000:],flush=True)
sys.path.insert(0,str(R/'.claude/skills/_shared/cut'));import speech
words,source=speech.transcribe(str(V),model='small');(W/'evidence/delivered-asr.json').write_text(json.dumps({'video_sha256':hashlib.sha256(V.read_bytes()).hexdigest(),'source':source,'words':words},indent=2))
p=json.loads((W/'qc-plan.json').read_text());p['transcript_words']=words;(W/'qc-plan.json').write_text(json.dumps(p,indent=2));print('ASR',' '.join(x['w'] for x in words),flush=True)

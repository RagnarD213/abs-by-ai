from pathlib import Path
import os,sys,subprocess,json,hashlib
R=Path('/Users/danielrose/Projects/Claude/Projects/Abs By AI');W=Path(__file__).resolve().parents[1];V=W/'review/media/V-Taper Exercises SFC R5 - full film v2.mp4';os.environ['PATH']=str(R/'Media/video_edit/bin')+':'+os.environ['PATH'];os.environ['GATE_GROUP']='DS-47'
for args,name in [([str(R/'.claude/skills/_shared/audio/audio_gate.py'),str(V),'--untreated',str(W/'cache/untreated.wav.audio_untreated.json'),'--ab',str(W/'review/media/Voice comparison.mp4')],'audio-gate.log'),([str(R/'.claude/skills/_shared/audio/seamscan.py'),str(W/'cache/delivered-mono.wav'),'--joins',str(W/'records/audio-joins.json'),'--out',str(W/'evidence/audio-seams.json')],'audio-seams.log')]:
 p=subprocess.run([sys.executable]+args,capture_output=True,text=True);(W/'evidence-v2'/name).write_text(p.stdout+p.stderr);print(name,'exit',p.returncode,p.stdout[-3000:],flush=True)
sys.path.insert(0,str(R/'.claude/skills/_shared/cut'));import speech
words,source=speech.transcribe(str(V),model='small');(W/'evidence/delivered-asr.json').write_text(json.dumps({'video_sha256':hashlib.sha256(V.read_bytes()).hexdigest(),'source':source,'words':words},indent=2))
p=json.loads((W/'qc-plan-v2.json').read_text());p['transcript_words']=words;(W/'qc-plan-v2.json').write_text(json.dumps(p,indent=2));print('ASR',' '.join(x['w'] for x in words),flush=True)
phone=W/'review/media/V-Taper Exercises SFC R5 - full film v2 - REVIEW 540p.mp4';F=R/'Media/video_edit/bin/ffmpeg'
subprocess.run([str(F),'-nostdin','-v','error','-i',str(phone),'-f','null','-'],check=True)
info=json.loads(subprocess.check_output([str(F.with_name('ffprobe')),'-v','error','-show_streams','-of','json',str(phone)]));v=next(x for x in info['streams'] if x['codec_type']=='video');assert(v['width'],v['height'],v['nb_frames'])==(540,960,'1769')
def payload(f):return subprocess.check_output([str(F),'-v','error','-i',str(f),'-vn','-c:a','copy','-f','adts','-'])
assert payload(phone)==payload(V)
(W/'evidence-v2/phone-check.json').write_text(json.dumps({'video_sha256':hashlib.sha256(V.read_bytes()).hexdigest(),'phone_sha256':hashlib.sha256(phone.read_bytes()).hexdigest(),'dimensions':[540,960],'native_frames':1769,'complete_decode':True,'AAC_payload_identical_to_master':True},indent=2));print('PHONE_CHECKED',flush=True)

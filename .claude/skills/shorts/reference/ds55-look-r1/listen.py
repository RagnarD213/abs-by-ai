from pathlib import Path
import subprocess,json,random,re,os,shutil
W=Path(__file__).resolve().parents[1];R=Path('/Users/danielrose/Projects/Claude/Projects/Abs By AI');F=R/'Media/video_edit/bin/ffmpeg';os.environ['PATH']=str(F.parent)+':'+os.environ['PATH']
ref=W/'audio/reference.mp3';subprocess.run([str(F),'-nostdin','-v','error','-y','-i',str(R/'.claude/skills/_shared/audio/reference/muhammad_16x9_voice.flac'),'-t','12','-c:a','libmp3lame','-b:a','160k',str(ref)],check=True)
results=[]
for i in range(5):
 d=W/f'evidence/listen-{i}';d.mkdir(exist_ok=True);keys=list('ABCD');random.Random(55+i).shuffle(keys);mapping=dict(zip('KLMN',keys));files=[]
 for blind,key in mapping.items():
  dst=d/f'clip-{blind}.mp3';shutil.copy(W/f'review/media/voice-{key}.mp3',dst);files.append(str(dst))
 q='You are a dialogue mixer. Listen to all four SAME 31.5-second speech-first outdoor lav recordings, level matched. Reference is the clients preferred voice from a different video. Judge naturalness and professional clarity, not the camera. Listen for harsh distortion on loud words, clipped tails, excess bass, hiss, speech swallowed into processing, audible plane or resets. Do not penalize a natural breath or intentional emphasis. Return JSON only: {"scores":{"clip-K":{"score":1,"fault":"..."}},"best":"clip-K","source_defects":[{"time":0,"words":"...","issue":"..."}]}. All four blind letters must be scored. A source issue common to all is not a processing difference.'
 (d/'prompt.txt').write_text(q);(d/'mapping.json').write_text(json.dumps(mapping));env=dict(os.environ,GM='gemini-3.1-pro-preview');run=subprocess.run(['python3',str(W/'recipe/gemini_listen.py'),str(d/'prompt.txt'),str(ref)]+files,capture_output=True,text=True,env=env);(d/'response.txt').write_text(run.stdout+run.stderr)
 try:
  raw=run.stdout.split('USAGE')[0];j=json.loads(re.search(r'\{.*\}',raw,re.S).group());scores={mapping[re.search(r'clip-([KLMN])',k).group(1)]:v for k,v in j['scores'].items()};results.append(dict(trial=i,scores=scores,best=mapping[re.search(r'clip-([KLMN])',j['best']).group(1)],source_defects=j.get('source_defects'),usage=run.stdout.split('USAGE')[-1].strip()));print(i,scores,flush=True)
 except Exception as e: results.append(dict(trial=i,error=str(e))); print('LISTEN FAILURE',i,str(e),flush=True)
 (W/'evidence/listen-results.json').write_text(json.dumps(results,indent=2))
print('LISTEN_DONE',flush=True)

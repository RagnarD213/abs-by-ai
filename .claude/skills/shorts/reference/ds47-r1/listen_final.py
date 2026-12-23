from pathlib import Path
import subprocess,json,random,re,os,shutil,concurrent.futures
W=Path(__file__).resolve().parents[1];R=Path('/Users/danielrose/Projects/Claude/Projects/Abs By AI');F=R/'Media/video_edit/bin/ffmpeg';os.environ['PATH']=str(F.parent)+':'+os.environ['PATH']
for k in 'ABCD':subprocess.run([str(F),'-nostdin','-v','error','-y','-i',str(W/f'audio/voice-{k}.wav'),'-t','31.75','-c:a','libmp3lame','-b:a','160k',str(W/f'review/media/voice-{k}.mp3')],check=True)
ref=W/'audio/reference.mp3';subprocess.run([str(F),'-nostdin','-v','error','-y','-i',str(R/'.claude/skills/_shared/audio/reference/muhammad_16x9_voice.flac'),'-t','12','-c:a','libmp3lame','-b:a','160k',str(ref)],check=True)
def trial(i):
 d=W/f'evidence/listen-{i}';d.mkdir(exist_ok=True);keys=list('ABCD');random.Random(47+i).shuffle(keys);mapping=dict(zip('KLMN',keys));files=[]
 for blind,key in mapping.items():
  dst=d/f'clip-{blind}.mp3';shutil.copy(W/f'review/media/voice-{key}.mp3',dst);files.append(str(dst))
 q='You are a dialogue mixer. Listen to four SAME 31.75-second speech-first outdoor lav cuts, level matched, followed by the preferred reference from a different set. Judge naturalness and clarity, harshness on loud words, processing damage, excess bass, hiss, word tails. Do not penalize breath or deliberate emphasis. Return JSON only: {"scores":{"clip-K":{"score":1,"fault":"..."}},"best":"clip-K","source_defects":[{"time":0,"words":"...","issue":"..."}]}. Score all four letters. A defect common to all is a source issue, not a processing difference. Source passage is about a V-taper: wide shoulders, small waist, an attraction study, then side laterals.'
 (d/'prompt.txt').write_text(q);(d/'mapping.json').write_text(json.dumps(mapping));env=dict(os.environ,GM='gemini-3.1-pro-preview');run=subprocess.run(['python3',str(W/'recipe/gemini_listen.py'),str(d/'prompt.txt')]+files+[str(ref)],capture_output=True,text=True,env=env);(d/'response.txt').write_text(run.stdout+run.stderr)
 try:
  raw=run.stdout.split('USAGE')[0];j=json.loads(re.search(r'\{.*\}',raw,re.S).group());scores={mapping[re.search(r'clip-([KLMN])',k).group(1)]:v for k,v in j['scores'].items()};return dict(trial=i,scores=scores,best=mapping[re.search(r'clip-([KLMN])',j['best']).group(1)],source_defects=j.get('source_defects'),usage=run.stdout.split('USAGE')[-1].strip())
 except Exception as e:return dict(trial=i,error=str(e))
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
 results=list(ex.map(trial,range(5)))
(W/'evidence/listen-results.json').write_text(json.dumps(results,indent=2))
for r in results:print(r,flush=True)
print('LISTEN_DONE',flush=True)

from pathlib import Path
import subprocess,json,os,sys,numpy as np
from scipy.io import wavfile
R=Path('/Users/danielrose/Projects/Claude/Projects/Abs By AI');W=Path(__file__).resolve().parents[1];F=R/'Media/video_edit/bin/ffmpeg';S=Path('/Volumes/Extreme/10:15 dan rose fitness shoot - green screen, outdoor shorts, outdoor b roll, studio backdrop');A=R/'.claude/skills/_shared/audio';os.environ['PATH']=str(F.parent)+':'+os.environ['PATH']
for d in ['audio','review/media','evidence','records']:(W/d).mkdir(exist_ok=True,parents=True)
def ff(a):subprocess.run([str(F),'-nostdin','-v','error','-y']+list(map(str,a)),check=True)
fps=30000/1001
# Ranges are selected from existing full-roll words. Spoken timing is verified separately before final assembly.
ranges=[(101.55,126.00,'Hook, squats and push-up instruction'),(130.92,133.17,'Knee modification'),(140.63,145.86,'Clean third exercise introduction'),(158.67,164.70,'Final instruction matching the filmed forearm-to-hands plank'),(164.91,176.56,'Work/rest and consistency'),(196.10,204.50,'Clean closing')]
o=0;pieces=[];words=json.loads((S/'C1765.roll/words.json').read_text())['words'];mapped=[]
for a,b,note in ranges:
 n=round((b-a)*fps);dur=n/fps;pw=[x for x in words if a<=x['start']<b];text=''.join(x['word'] for x in pw).strip();pieces.append(dict(source='C1765',start=a,end=a+dur,out=o,frames=n,text=text,why=note));
 for x in pw:mapped.append(dict(w=x['word'].strip(),t0=o+x['start']-a,t1=min(o+dur,o+x['end']-a)))
 o+=dur
(W/'edit-plan.json').write_text(json.dumps(dict(category='CONTENT',type='SFC',title="The 3 Exercises I'd Do If I Only Had 5 Minutes",round=1,status='look_approval_pending',duration=o,pieces=pieces,source=str(S/'C1765.MP4'),notes=['Not a finalized EDL: silence and action edges will be verified before complete assembly.','Final plank take describes forearms to hands and matches C1749; knee-to-elbow restart excluded.','Push-up handles aside removed to meet 45-66 second brief.','No new AI motion planned: real demonstrations show the exact exercises.']),indent=2));(W/'mapped-words-provisional.json').write_text(json.dumps(mapped,indent=2))
ff(['-ss',101.55,'-i',S/'C1765.MP4','-t',31.50,'-vn','-af','pan=mono|c0=c0','-ar',48000,'-c:a','pcm_s16le',W/'audio/audition-raw.wav'])
sr,x=wavfile.read(W/'audio/audition-raw.wav');x=x/32768.;levels=[round(float(20*np.log10(np.sqrt(np.mean(x[i*sr:(i+1)*sr]**2))+1e-12)),1) for i in range(31)];assert levels[0]>-35 and max(sum(1 for v in levels[i:i+2] if v<-45) for i in range(30))<2
(W/'evidence/audition-levels.json').write_text(json.dumps(dict(source_start=101.55,duration=31.5,rms_per_second=levels,speech_first_second=levels[0]>-35),indent=2))
opts={
 'A':dict(name='Warm and natural',eq='highpass=f=70,equalizer=f=140:t=q:w=1:g=1.5,equalizer=f=450:t=q:w=1.2:g=-1.5,equalizer=f=3200:t=q:w=1.5:g=-0.5,equalizer=f=120:t=q:w=0.8:g=1.5'),
 'B':dict(name='Fuller bass',eq='highpass=f=70,equalizer=f=140:t=q:w=1:g=1.5,equalizer=f=450:t=q:w=1.2:g=-1.5,equalizer=f=3200:t=q:w=1.5:g=-0.5,equalizer=f=120:t=q:w=0.8:g=3'),
 'C':dict(name='Original mic, matched volume',eq='anull'),
 'D':dict(name='Automatic reference match',eq=None)}
for k,v in opts.items():
 out=W/f'audio/voice-{k}.wav';cmd=[sys.executable,str(A/'voice_chain.py'),'--in',str(W/'audio/audition-raw.wav'),'--out',str(out),'--no-dereverb','--work',str(W/f'audio/work-{k}')]
 if v['eq']:cmd+=['--eq',v['eq'],'--no-expander-because','Outdoor comparison: preserve the dry lav and natural word tails, compare level-matched with the automatic candidate.']
 with (W/f'evidence/voice-{k}.log').open('w') as log:subprocess.run(cmd,stdout=log,stderr=subprocess.STDOUT,check=True)
 ff(['-i',out,'-c:a','libmp3lame','-b:a','160k',W/f'review/media/voice-{k}.mp3'])
 print('BUILT VOICE',k,flush=True)
(W/'audio/options.json').write_text(json.dumps(opts,indent=2))
ff(['-i',A/'reference/muhammad.flac','-t',12,'-c:a','libmp3lame','-b:a','160k',W/'audio/reference.mp3']) if (A/'reference/muhammad.flac').exists() else None
print('PREPARED',o,'seconds; look/audio pending',flush=True)

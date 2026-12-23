from pathlib import Path
import subprocess,json,os,sys
import numpy as np
from scipy.io import wavfile
R=Path('/Users/danielrose/Projects/Claude/Projects/Abs By AI');W=Path(__file__).resolve().parents[1];F=R/'Media/video_edit/bin/ffmpeg';S=Path('/Volumes/Extreme/10:15 dan rose fitness shoot - green screen, outdoor shorts, outdoor b roll, studio backdrop');A=R/'.claude/skills/_shared/audio';os.environ['PATH']=str(F.parent)+':'+os.environ['PATH']
for d in ['audio','review/media','evidence','records']:(W/d).mkdir(exist_ok=True,parents=True)
def ff(a):subprocess.run([str(F),'-nostdin','-v','error','-y']+list(map(str,a)),check=True)
fps=30000/1001
ranges=[(131.20,137.73,'Hook, cleanest third read'),(140.10,153.04,'Attraction study, clean full explanation'),(155.18,158.50,'Clean Not one of those retake; abandoned start excluded'),(158.65,167.60,'Side laterals and complete correct form'),(174.12,180.74,'Corrected warning and vacuum introduction'),(185.24,194.50,'Complete vacuum instruction, second read'),(200.62,213.40,'Clean complete closing, second read')]
o=0;pieces=[];words=json.loads((S/'C1756.roll/words.json').read_text())['words'];mapped=[];audio=[]
for i,(a,b,note) in enumerate(ranges):
 n=round((b-a)*fps);dur=n/fps;pw=[x for x in words if a<=x['start']<a+dur];text=''.join(x['word'] for x in pw).strip();pieces.append(dict(source='C1756',start=a,end=a+dur,out=o,frames=n,text=text,why=note))
 for x in pw:mapped.append(dict(w=x['word'].strip(),t0=o+x['start']-a,t1=min(o+dur,o+x['end']-a)))
 out=W/f'audio/piece{i}.wav';ff(['-ss',a,'-i',S/'C1756.MP4','-t',dur,'-vn','-af',f'pan=mono|c0=c0,afade=t=in:d=0.008,afade=t=out:st={dur-.008}:d=0.008','-ar',48000,'-c:a','pcm_s16le',out]);sr,x=wavfile.read(out);target=round(dur*48000);audio.append(np.pad(x[:target],(0,max(0,target-len(x)))));o+=dur
wavfile.write(W/'audio/cut-raw.wav',48000,np.concatenate(audio));ff(['-i',W/'audio/cut-raw.wav','-t',30,'-c:a','pcm_s16le',W/'audio/audition-raw.wav'])
(W/'edit-plan.json').write_text(json.dumps(dict(category='CONTENT',type='SFC',title='The Only 2 Exercises You Need For A V-Taper',round=1,status='round_one_approval_pending',duration=o,pieces=pieces,source=str(S/'C1756.MP4'),notes=['Not a finalized EDL: source hearing, silence and action edges verified separately.','Corrected shoulders ARENT line replaces erroneous ARE line; full second vacuum read.','No full video assembled before outdoor choices are approved.','Word map from sidecar corrupt in study sentence; correct using heard source before captions.']),indent=2));(W/'mapped-words-provisional.json').write_text(json.dumps(mapped,indent=2))
ff(['-ss',116,'-i',S/'C1756.MP4','-t',98,'-vn','-af','pan=mono|c0=c0','-c:a','libmp3lame','-b:a','128k',W/'audio/source-takes.mp3'])
sr,x=wavfile.read(W/'audio/audition-raw.wav');x=x/32768.;levels=[round(float(20*np.log10(np.sqrt(np.mean(x[i*sr:(i+1)*sr]**2))+1e-12)),1) for i in range(30)];assert levels[0]>-35
(W/'evidence/audition-levels.json').write_text(json.dumps(dict(cut_first_30_seconds=True,rms_per_second=levels,speech_first_second=True),indent=2))
opts={'A':dict(name='Natural Warmth',eq='highpass=f=70,equalizer=f=140:t=q:w=1:g=1.5,equalizer=f=450:t=q:w=1.2:g=-1.5,equalizer=f=3200:t=q:w=1.5:g=-0.5,equalizer=f=120:t=q:w=0.8:g=1.5'),'B':dict(name='Fuller Bass',eq='highpass=f=70,equalizer=f=140:t=q:w=1:g=1.5,equalizer=f=450:t=q:w=1.2:g=-1.5,equalizer=f=3200:t=q:w=1.5:g=-0.5,equalizer=f=120:t=q:w=0.8:g=3'),'C':dict(name='Original Mic, Matched Volume',eq='anull'),'D':dict(name='Automatic Reference Match',eq=None)}
for k,v in opts.items():
 out=W/f'audio/voice-{k}.wav';cmd=[sys.executable,str(A/'voice_chain.py'),'--in',str(W/'audio/cut-raw.wav'),'--out',str(out),'--no-dereverb','--work',str(W/f'audio/work-{k}')]
 if v['eq']:cmd+=['--eq',v['eq'],'--no-expander-because','Dry outdoor source; preserve natural word tails for level-matched comparison.']
 with (W/f'evidence/voice-{k}.log').open('w') as log:subprocess.run(cmd,stdout=log,stderr=subprocess.STDOUT,check=True)
 ff(['-i',out,'-t',30,'-c:a','libmp3lame','-b:a','160k',W/f'review/media/voice-{k}.mp3']);print('BUILT VOICE',k,flush=True)
(W/'audio/options.json').write_text(json.dumps(opts,indent=2));print('PREPARED',o,flush=True)

from pathlib import Path
import os,json,subprocess,re,wave,hashlib
import numpy as np
import torch,torchaudio
R=Path('/Users/danielrose/Projects/Claude/Projects/Abs By AI'); W=Path(__file__).resolve().parents[1]; P=W.parent/'round1'
os.environ['PATH']=str(R/'Media/video_edit/bin')+':'+os.environ['PATH'];torch.set_num_threads(int(os.environ.get('RENDERQ_CORES','4')))
f=R/'Media/video_edit/bin/ffmpeg'; src=P/'audio/cut-raw.wav'; wav=W/'cache/align16.wav'
subprocess.run([str(f),'-v','error','-y','-i',str(src),'-ac','1','-ar','16000',str(wav)],check=True)
with wave.open(str(wav)) as q:a=np.frombuffer(q.readframes(q.getnframes()),dtype='<i2').astype(np.float32)/32768
plan=json.loads((P/'edit-plan.json').read_text());texts=[
'A V-taper is just two things: wide shoulders and a small waist. You only need one exercise for each.',
"And a V-taper is the body that women want. In one study, 160 women rated photos of men's bodies. How strong a guy's upper body looks decided over 70% of how attractive they rated him.",
'Not one of those 160 women preferred the weaker guys.',
'Number one, side laterals to make your shoulders wider. Raise the dumbbells out to your sides up to shoulder height, then lower them slowly. Go lighter than you think.',
"If you swing the weight, your shoulders aren't doing the work. Number two, vacuums to pull your waist in.",
'Breathe all the way out, pull your belly button in towards your spine, and then hold it for 20 seconds. The vacuum is the only ab exercise that can actually shrink your waist.',
"Do side laterals on every upper body day. Do vacuums every morning. Your shoulders get wide while your waist gets smaller. That's what makes your upper body look like a V. Subscribe to the channel and go to sixpackabs.com for all the newest videos."]
bundle=torchaudio.pipelines.WAV2VEC2_ASR_BASE_960H; model=bundle.get_model().eval();labels=bundle.get_labels();L={c:i for i,c in enumerate(labels)};out=[]
nums={'160':'ONE HUNDRED SIXTY','70%':'SEVENTY PERCENT','20':'TWENTY'}
def norm(w):
 w=nums.get(w.strip('.,'),w).replace('sixpackabs.com','SIX PACK ABS DOT COM');return re.sub("[^A-Z' ]",'',w.upper().replace('-',' ')).strip()
for k,(p,text) in enumerate(zip(plan['pieces'],texts)):
 start=p['out'];stop=start+p['frames']/(30000/1001);x=torch.from_numpy(a[round(start*16000):round(stop*16000)].copy())
 with torch.inference_mode(): em,_=model(x.unsqueeze(0))
 em=torch.log_softmax(em[0],dim=-1);toks=[];spans=[];ws=text.split()
 for w in ws:
  t=[L[c] for c in norm(w).replace(' ','|') if c in L];toks+=[L['|']];lo=len(toks);toks+=t;spans.append((lo,len(toks)-1))
 toks+=[L['|']];ali,sc=torchaudio.functional.forced_align(em.unsqueeze(0),torch.tensor([toks]),blank=0);ali=ali[0].tolist();sc=sc[0].exp().tolist()
 first={};last={};ti=0;prev=None
 for i,t in enumerate(ali):
  if t==0:prev=t;continue
  if t==prev and ti>0 and toks[ti-1]==t and last.get(ti-1)==i-1:last[ti-1]=i;continue
  assert ti<len(toks) and toks[ti]==t,(k,ti,t)
  first[ti]=i;last[ti]=i;ti+=1;prev=t
 assert ti==len(toks),(ti,len(toks));dt=len(x)/16000/len(ali)
 for word,(l,h) in zip(ws,spans):
  s=start+first[l]*dt;e=start+(last[h]+1)*dt;score=float(np.mean(sc[first[l]:last[h]+1]));out.append(dict(w=word,t0=round(s,3),t1=round(e,3),score=round(score,3),piece=k,method='known-transcript CTC on raw kept lav'))
 print('ALIGNED',k,text,flush=True)
(W/'words-ctc.json').write_text(json.dumps(out,indent=2)+'\n');(W/'records/alignment.json').write_text(json.dumps(dict(source=str(src),sha256=hashlib.sha256(src.read_bytes()).hexdigest(),model='WAV2VEC2_ASR_BASE_960H',wordCount=len(out),lowConfidence=[x for x in out if x['score']<.45],notes=['Exact heard transcript aligned acoustically per selected piece. Not an independent transcription. Numbers expanded as spoken.']),indent=2)+'\n')

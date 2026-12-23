from pathlib import Path
import json,copy,subprocess,hashlib
W=Path(__file__).resolve().parents[1];R=Path('/Users/danielrose/Projects/Claude/Projects/Abs By AI');P=W.parent/'round1';fps=30000/1001
old=json.loads((P/'edit-plan.json').read_text());new=copy.deepcopy(old);new.update(round=2,status='look_locked_contextual_opening',notes=['Colour B, voice A, original portrait approved. Assets and completed film not yet approved.','Shortened measured non-speech leading gaps only: 24 frames before study, 18 frames before corrected warning. Complete words and natural spacing retained.','Approved processed audio is sample-cut, not processed again. No voice or grade alteration.']);cuts={1:24,4:18};o=0;audio=[]
for i,(a,b) in enumerate(zip(old['pieces'],new['pieces'])):
 n=cuts.get(i,0);b['start']+=n/fps;b['frames']-=n;b['out']=o;b['end']=b['start']+b['frames']/fps;o+=b['frames']/fps;audio.append(dict(oldStart=a['out']+n/fps,oldEnd=a['out']+a['frames']/fps,newStart=b['out'],frames=b['frames'],piece=i))
new['duration']=o;(W/'edit-plan.json').write_text(json.dumps(new,indent=2)+'\n');(W/'records/audio-cut-map.json').write_text(json.dumps(audio,indent=2)+'\n')
words=json.loads((W/'words-ctc.json').read_text());out=[]
for w in words:
 m=audio[w['piece']];assert w['t0']>=m['oldStart']-.01,(w,m);d=m['newStart']-m['oldStart'];q=dict(w);q['t0']+=d;q['t1']+=d;out.append(q)
(W/'words-final.json').write_text(json.dumps(out,indent=2)+'\n')
print('TIMING',o,'opening',sum(p['frames'] for p in new['pieces'][:4])/fps)

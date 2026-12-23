from pathlib import Path
import json,re
W=Path(__file__).resolve().parents[1];words=json.loads((W.parent/'round2/words-final.json').read_text());end=1769*1001/30000;joins=[6.5398666667,18.6853333333,22.022,30.9642666667,36.9702666667,46.2462];scenes=[14.014,22.022,30.03,36.9702666667,46.2462];cuts=sorted(set(joins+scenes));chunks=[];sent=[]
def chars(ws):return len(' '.join(w['w'].rstrip(',') for w in ws))
def split(sent):
 cs=[[]]
 for w in sent:
  if cs[-1] and (len(cs[-1])>=3 or chars(cs[-1]+[w])>19):cs.append([])
  cs[-1].append(w)
 if len(cs)>1 and len(cs[-1])==1 and len(cs[-2])>=2:cs[-1]=[cs[-2].pop()]+cs[-1]
 return cs
for i,w in enumerate(words):
 sent.append(w);n=words[i+1] if i+1<len(words) else None
 if w['w'][-1] in '.?!,' or n is None or n['t0']-w['t1']>.6 or (n and any(w['t0']<t<=n['t0'] for t in cuts)):chunks+=split(sent);sent=[]
def ts(t):c=round(t*100);return f'{c//360000}:{c//6000%60:02d}:{c//100%60:02d}.{c%100:02d}'
head='''[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes
YCbCr Matrix: TV.709
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,Arial,86,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,7,3,2,70,70,420,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''
lines=[];cues=[]
for i,c in enumerate(chunks):
 a=c[0]['t0'];b=min(end,max(c[-1]['t1']+.10,a+.30));n=chunks[i+1][0]['t0'] if i+1<len(chunks) else end;b=min(b,n)
 # Break holds at a boundary; captions are not allowed to reflow from overlaps.
 for t in cuts:
  if c[-1]['t1']<=t<b:b=t
 text=' '.join(w['w'].rstrip(',') for w in c)
 lines.append(f'Dialogue: 0,{ts(a)},{ts(b)},Default,,0,0,0,,{text}');cues.append(dict(start=a,end=b,text=text,words=c))
(W/'captions.ass').write_text(head+'\n'.join(lines)+'\n');(W/'captions.json').write_text(json.dumps(cues,indent=2)+'\n')
assert all(c['start']<c['end'] for c in cues);assert all(cues[i]['end']<=cues[i+1]['start']+.001 for i in range(len(cues)-1));print('CAPTIONS',len(cues))

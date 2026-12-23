"""SL-24 plan: every frame, crop, cue and copy line. Film frame i = raw frame N0+i (30000/1001)."""
import json,numpy as np
F=30000/1001; ROOT='/Users/danielrose/Documents/Claude/Projects/Abs By AI'; W='/Volumes/SSK SSD/_edit_work/SL-24'
TR=json.load(open(W+'/work/tracks.json'))
OFF=66.6003     # parent master time = raw time - OFF
SONG={'A':3.288,'B':55.001}   # where each film enters the song: on a beat, never inside a sung word
S={
 'A':dict(id='sl24-curls',eyebrow='DO THESE WITH ME',title=['9 Bicep Curls,','4 Form Fixes'],t0=73.62,t1=101.42,
   win=(590,18,670,1000),pan=568,scale=1080/670,
   up=[73.81,76.34,78.95,81.98,85.29,88.39,91.93,95.20,98.73],top=[74.47,77.11,79.81,83.32,86.39,89.89,93.09,96.53,99.83],
   dn=[75.78,78.45,81.25,84.35,87.69,90.89,94.43,97.76,101.13],arm='lrlrlrlrl',
   cues=[dict(k='elbow',reps=(1,2),eye='FIX 1 OF 4',head=['Keep Your','Elbow Still'],sub='Let Your Bicep Do The Work'),
         dict(k='squeeze',reps=(3,4),eye='FIX 2 OF 4',head=['Squeeze Hard','At The Top'],sub='Hold It, Then Lower'),
         dict(k='straight',reps=(5,6),eye='FIX 3 OF 4',head=['Straighten Your','Arm At The Bottom'],sub='All The Way Down, Every Rep'),
         dict(k='swing',reps=(7,8),eye='FIX 4 OF 4',head=["Don't Swing",'The Weight'],sub='Swinging Skips Your Biceps'),
         dict(k='recap',reps=(9,9),eye='LAST REP: PUT IT TOGETHER',ticks=['Elbow Still','Squeeze Hard','Arm Straight','No Swinging'],sub='Save This For Arm Day')],
   wrong=dict(src='C1584',a=85.95,b=88.6,crop=(790,-34,500,642),box=(28,590,318,408))),
 'B':dict(id='sl24-laterals',eyebrow='DO THESE WITH ME',title=['6 Side Laterals,','4 Form Fixes'],t0=105.42,t1=128.95,
   win=(530,18,860,1062),pan=None,scale=1080/860,
   up=[105.84,109.54,113.71,117.85,121.75,125.93],top=[106.51,110.54,114.75,118.79,122.66,126.83],dn=[107.77,111.91,115.95,119.85,123.89,127.99],arm='bbbbbb',
   cues=[dict(k='delts',reps=(1,1),eye='FIX 1 OF 4',head=['Go Light:','5 Or 10 Pounds'],sub='Start Lighter Than You Think'),
         dict(k='bend',reps=(2,2),eye='FIX 2 OF 4',head=['Slight Bend','In Your Elbows'],sub='Raise Out To Your Sides'),
         dict(k='slow',reps=(3,3),eye='FIX 3 OF 4',head=['Lower The','Weight Slowly'],sub="Don't Let It Drop"),
         dict(k='swing',reps=(4,5),eye='FIX 4 OF 4',head=["Don't Swing",'The Weight'],sub='That Works Your Back Instead'),
         dict(k='recap',reps=(6,6),eye='LAST REP: PUT IT TOGETHER',ticks=['Go Light','Slight Bend','Lower Slowly','No Swinging'],sub='Save This For Shoulder Day')],
   wrong=dict(src='C1584',a=197.5,b=199.7,lift=1,crop=(520,0,900,595),box=(28,986,372,246),plays=1,lab='l',again=(197.3,16.25,18.45),big=dict(a=198.2,t0=15.0,t1=16.0,crop=(470,-36,1000,872),box=(24,334,1032,900)))),
}
CARD=(48,1262,1032,1600)
def ease(x): x=min(1,max(0,x)); return x*x*(3-2*x)
for k,s in S.items():
    s['n0']=round(s['t0']*F); s['n']=round((s['t1']-s['t0'])*F); s['dur']=s['n']/F
    fr=lambda t:round((t-s['n0']/F),3)
    s['rs']=[max(0,round(fr(t)-.24,3)) for t in s['up']]; s['rt']=[fr(t) for t in s['top']]; s['re']=[fr(t) for t in s['dn']]
    for i,c in enumerate(s['cues']):
        c['a']=0 if i==0 else round(s['rs'][c['reps'][0]-1]-.16,3)
    for i,c in enumerate(s['cues']): c['b']=s['cues'][i+1]['a'] if i<4 else s['dur']
    w=s['wrong']; sw=s['cues'][3]; w['in']=round(sw['a']+.25,3); w['out']=round(w['in']+(w['b']-w['a'])*w.get('plays',1),3)
    w['segs']=[(w['in'],w['out'],w['a'])]+([(w['again'][1],w['again'][2],w['again'][0])] if w.get('again') else [])   # film in, film out, clip start
    assert w['segs'][-1][1]<sw['b'],(k,w['segs'],sw['b'])
    x0=[]
    for i in range(s['n']):
        t=i/F; x=s['win'][0]
        if s['pan'] is not None: x+=(s['pan']-s['win'][0])*(ease((t-(w['in']-.45))/.6)-ease((t-(w['out']-.05))/.6))
        x0.append(x)
    s['x0']=x0; tr=TR[k]; o=s['n0']-tr['n0']; s['pts']={}
    for j in ('ls','rs','le','re','lw','rw','lh','rh'):
        X=np.array(tr['tracks'][j+'x'][o:o+s['n']]); Y=np.array(tr['tracks'][j+'y'][o:o+s['n']]); assert len(X)==s['n']
        s['pts'][j]=[[round(float((x-x0[i])*s['scale']),1),round(float((y-s['win'][1])*s['scale']+310),1)] for i,(x,y) in enumerate(zip(X,Y))]
def hold():
    # when each curl is really held at the top: wrist within 10 percent of its highest point
    s=S['A'];out=[]
    for i,t in enumerate(s['rs']):
        y=np.array(s['pts'][s['arm'][i]+'w'])[:,1];a=round(t*F);e=round(s['re'][i]*F);g=y[a:e];b=g.max();k=[j for j in range(len(g)) if g[j]<b-.9*(b-g.min())]
        out.append([round((a+k[0])/F,3),round((a+k[-1])/F,3)])
    return out
def straight():
    # frame when each curling arm is really extended: shoulder-elbow-wrist length within 7 percent of its longest
    s=S['A'];out=[]
    for i,d in enumerate(s['re']):
        a=s['arm'][i];p=[np.array(s['pts'][a+j]) for j in 'sew'];L=np.hypot(*(p[0]-p[1]).T)+np.hypot(*(p[1]-p[2]).T);m=np.percentile(L,98);q=round(d*F)
        while q<s['n']-1 and L[q]<.93*m: q+=1
        out.append(round(q/F,3))
    return out
def cfg(k,mask=False):
    s=S[k]; return dict(id=s['id']+('-mask' if mask else ''),canvas=[1080,1920],dur=round(s['dur'],4),n=s['n'],mask=mask,kind=k,card=CARD,
      reps=len(s['up']),ex=straight() if k=='A' else [],hold=hold() if k=='A' else [],rs=s['rs'],rt=s['rt'],re=s['re'],arm=s['arm'],cues=s['cues'],pts=s['pts'],wrong=dict(big=s['wrong'].get('big'),lab=s['wrong'].get('lab','m'),box=s['wrong']['box'],a=s['wrong']['in'],b=s['wrong']['out'],segs=[q[:2] for q in s['wrong']['segs']]))
if __name__=='__main__':
    for k,s in S.items():
        print(k,s['n'],round(s['dur'],2),'parent',round(s['n0']/F-OFF,3)); [print('  ',c['k'],c['a'],c['b'],round(c['b']-c['a'],2)) for c in s['cues']]; print('  wrong',s['wrong']['in'],s['wrong']['out'])

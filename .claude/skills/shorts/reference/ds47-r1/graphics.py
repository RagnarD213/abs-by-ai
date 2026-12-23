from pathlib import Path
import sys,json,os
R=Path('/Users/danielrose/Projects/Claude/Projects/Abs By AI');W=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'.claude/skills/_shared/hyperframes'));import vertical as V
O=W/'hf';O.mkdir(exist_ok=True)
# All visuals are data using shared 0.8.97 templates, with ongoing field/accent motion.
scenes=[]
# Compact persistent title, own 1080x150 canvas above source crown. Field and type move throughout.
head=dict(id='T01',dur=60.427,canvas=[1080,150],drift=-3,line_px=56,accent=[50,24,68],eyebrow=dict(x=140,y=9,px=23,s='WIDE SHOULDERS · SMALL WAIST'),lines=[dict(x=48,y=53,s='2 Exercises For A V-Taper')])
scenes.append(('T01',[(V.HERE/'title-card/title-card.template.htm',head,())],dict(kind='header',box=[0,0,1080,150])))
study,meta=V.title_scenes('G01',0,8.008,'WHAT WOMEN RATED','Upper-Body Strength\nExplained 70%\nOf Attraction');scenes.append(('G01',study,meta))
# Final exercise card G02W is built in assets.py from the same shared media-card template.
for gid,ss,meta in scenes:
 V.build(ss,O,render=True,snap=2)
 print('GRAPHIC_READY',gid,flush=True)
(O/'graphics-meta.json').write_text(json.dumps([dict(id=i,**m) for i,s,m in scenes],indent=2))

from PIL import Image, ImageDraw, ImageFont, ImageOps
from pathlib import Path
import json,subprocess,shutil
root=Path('Short-form video content/covers/review/ds61-bodyweight-squats-20261104').resolve(); private=root/'private'; private.mkdir(parents=True,exist_ok=True)
w=Path('/Volumes/Expansion/_edit_work/DS-61/setup/generated')
ref=Path('Short-form video content/covers/review/ds01-top5-ab-exercises-20261027/sources/identity-reference.jpg').resolve()
sources=[(w/'1.png','codex'),(w/'2.png','codex'),(w/'3.png','codex'),(w/'4.png','codex'),(ref,'real'),(Path.home()/'Downloads/Man_performing_bodyweight_squat_8998f39f.jpg','google'),(Path.home()/'Downloads/Man_performing_bodyweight_squat_ac214a57.jpg','google'),(Path.home()/'Downloads/Man_performing_squat_exercise_5d403913.jpg','google')]
font='/System/Library/Fonts/Supplemental/Impact.ttf'
for n,(path,src) in enumerate(sources):
 for platform in ['instagram','youtube']:
  im=Image.open(path).convert('RGB'); canvas=Image.new('RGB',(1080,1920),(8,17,27))
  if src=='real':
   im=ImageOps.fit(im,(1080,1330),method=Image.Resampling.LANCZOS,centering=(.5,.3));canvas.paste(im,(0,590))
  else:
   im=ImageOps.fit(im,(1080,1920),method=Image.Resampling.LANCZOS);canvas.paste(im,(0,120 if n == 7 and platform == 'instagram' else 0))
  d=ImageDraw.Draw(canvas,'RGBA'); top=240 if platform=='instagram' else 96
  # A straight, high contrast header stays within Instagram's profile crop.
  bg=[(255,224,34,255),(9,24,38,245),(10,18,29,240),(8,32,43,240),(222,252,34,255),(255,224,34,255),(8,20,32,245),(12,35,48,245)][n]
  ink=(8,20,27,255) if n in [0,4,5] else (255,255,255,255)
  d.rectangle((0,top,1080,top+355),fill=bg)
  for j,line in enumerate(['How To Do','Bodyweight Squats']):
   size=150 if j==0 else 120
   f=ImageFont.truetype(font,size)
   while d.textbbox((0,0),line,font=f,stroke_width=0)[2]>990:
    size-=2;f=ImageFont.truetype(font,size)
   box=d.textbbox((0,0),line,font=f); x=(1080-(box[2]-box[0]))//2
   d.text((x,top+25+j*158),line,font=f,fill=ink,stroke_width=0)
  target=private/f'{n}-{platform}.jpg';canvas.save(target,quality=92,subsampling=0)
blind=Path('.claude/skills/_shared/blind-image/blind.py').resolve(); sd=private/'blind-set'
if sd.exists(): shutil.rmtree(sd)
for i,(_,src) in enumerate(sources):
 subprocess.run(['python3',str(blind),'add',str(sd),'--source',src if src!='real' else 'codex','--file',str(private/f'{i}-instagram.jpg'),'--note',str(i)],check=True,stdout=subprocess.DEVNULL)
reg=sd/'.blind-registry.json'; entries=json.loads(reg.read_text()); entries[4]['source']='real';reg.write_text(json.dumps(entries,indent=1))
subprocess.run(['python3',str(blind),'build',str(sd),'--kind','cover','--video','How To Do Bodyweight Squats (DS-61)','--shot','cover'],check=True)
key=json.loads((sd/'.blind-key.json').read_text());out=root/'options';out.mkdir(exist_ok=True)
for label,v in key['labels'].items():
 i=int(v['note']);shutil.copy2(private/f'{i}-instagram.jpg',out/f'{label}-instagram.jpg');shutil.copy2(private/f'{i}-youtube.jpg',out/f'{label}-youtube.jpg')
html=['<!doctype html><meta charset="utf-8"><title>Bodyweight Squats Cover Choices</title><style>body{font-family:system-ui;background:#111b28;color:white;max-width:1280px;margin:auto;padding:24px}h1{font-size:30px}section{border-top:1px solid #687586;padding:20px 0}section div{display:flex;gap:20px}figure{margin:0;width: min(43%,360px)}img{width:100%;border-radius:8px}figcaption{padding:8px 0}p{font-size:18px}</style><h1>How To Do Bodyweight Squats</h1><p>Choose one option in the chat. Each option shows the Instagram and YouTube layouts.</p>']
for label in sorted(key['labels'],key=lambda x:int(x[1:])):
 html.append(f'<section><h2>{label}</h2><div><figure><a href="options/{label}-instagram.jpg"><img src="options/{label}-instagram.jpg"></a><figcaption>Instagram</figcaption></figure><figure><a href="options/{label}-youtube.jpg"><img src="options/{label}-youtube.jpg"></a><figcaption>YouTube</figcaption></figure></div></section>')
(root/'review.html').write_text(''.join(html))
print(root/'review.html')

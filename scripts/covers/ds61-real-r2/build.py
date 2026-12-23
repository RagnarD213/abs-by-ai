from PIL import Image, ImageOps, ImageEnhance, ImageFilter, ImageDraw, ImageFont
from pathlib import Path
import json,hashlib
root=Path('Short-form video content/covers/review/ds61-bodyweight-squats-real-r2').resolve();root.mkdir(parents=True,exist_ok=True)
src=Path('/Volumes/Expansion/_edit_work/DS-61/setup/real-cover-r2'); font='/System/Library/Fonts/Supplemental/Impact.ttf'
frames={}
for t in ['2.5','6.5','15.5']:
 im=Image.open(src/f'frame-{t}.png').convert('RGB')
 # Original camera picture only; photographic color, contrast and clarity adjustments.
 im=ImageEnhance.Brightness(im).enhance(1.10);im=ImageEnhance.Contrast(im).enhance(1.08);im=ImageEnhance.Color(im).enhance(1.20);im=im.filter(ImageFilter.UnsharpMask(radius=1.4,percent=90,threshold=4));frames[t]=im

def fit_photo(t,size,box=(1140,650,2320,2110)):
 return ImageOps.fit(frames[t].crop(box),size,method=Image.Resampling.LANCZOS,centering=(.5,.55))
def textfit(draw,text,y,width,color,maxsize=160):
 sz=maxsize;f=ImageFont.truetype(font,sz)
 while draw.textbbox((0,0),text,font=f)[2]>width:sz-=2;f=ImageFont.truetype(font,sz)
 b=draw.textbbox((0,0),text,font=f);draw.text(((1080-(b[2]-b[0]))/2,y),text,font=f,fill=color)
def build(n,plat):
 im=Image.new('RGB',(1080,1920),'#101b24');d=ImageDraw.Draw(im);y=240 if plat=='instagram' else 96
 if n==1:
  # Yellow-band layout with the full real demonstration as the hero.
  im.paste(fit_photo('6.5',(1080,1325)),(0,595 if plat=='instagram' else 455));d=ImageDraw.Draw(im)
  d.rectangle((0,y,1080,y+355),fill='#ffdc24');textfit(d,'How To Do',y+22,940,'#10202a',155);textfit(d,'Bodyweight Squats',y+170,1000,'#10202a',112)
 elif n==2:
  # Dark editorial header and a high-contrast cyan exercise name.
  im.paste(fit_photo('2.5',(1080,1325)),(0,595 if plat=='instagram' else 455));d=ImageDraw.Draw(im)
  d.rectangle((0,y,1080,y+355),fill='#0a1828');textfit(d,'How To Do',y+22,940,'white',155);textfit(d,'Bodyweight Squats',y+170,1000,'#45dbe7',112)
 elif n==3:
  # Two actual stages of the same real squat in a framed sequence.
  d.rectangle((0,y,1080,y+330),fill='#dcf72d');textfit(d,'How To Do',y+15,940,'#111d20',150);textfit(d,'Bodyweight Squats',y+155,1000,'#111d20',110)
  top=y+362
  for i,t in enumerate(['15.5','6.5']):
   tile=fit_photo(t,(504,960),box=(1130,670,2310,2070));x=28+i*520;im.paste(tile,(x,top));d=ImageDraw.Draw(im);d.rectangle((x-3,top-3,x+506,top+962),outline='#ddf72e',width=6)
 elif n==4:
  # Full-bleed action crop with a darker green translucent title treatment.
  photo=fit_photo('6.5',(1080,1320),box=(1010,420,2420,2160));im.paste(photo,(0,y+355));d=ImageDraw.Draw(im);d.rounded_rectangle((28,y,1052,y+335),radius=20,fill='#103d34',outline='#a9ef9b',width=5);textfit(d,'How To Do',y+20,940,'white',150);textfit(d,'Bodyweight Squats',y+165,1000,'#a9ef9b',110)
 out=root/f'{n}-{plat}.jpg';im.save(out,quality=94,subsampling=0);return {'name':out.name,'sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'size':out.stat().st_size}
manifest=[build(n,p) for n in range(1,5) for p in ['instagram','youtube']]
(root/'manifest.json').write_text(json.dumps({'master_sha256':'29db177a2a910dd324fe65f9d79d9ec2c1b7b772c52731bc9a071e58397a8250','source':'C1737.MP4; real camera frames at 2.5, 6.5, 15.5 seconds; photographic adjustments only','state':'awaiting Dan pick','files':manifest},indent=2))
html=['''<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Bodyweight Squats: Four New Covers</title><style>*{box-sizing:border-box}body{margin:0;background:#101a25;color:#f5f7fa;font:17px/1.5 -apple-system,BlinkMacSystemFont,Arial}main{max-width:1100px;margin:auto;padding:28px 20px}h1{font-size:32px}p{color:#d2dce7}section{background:#1c2937;padding:20px;border-radius:12px;margin:24px 0}section div{display:grid;grid-template-columns:1fr 1fr;gap:20px}figure{margin:0}img{width:100%;height:auto;border-radius:6px}figcaption{padding:8px 0;color:#d1dce6}@media(max-width:650px){main{padding:16px 10px}section{padding:12px}section div{gap:8px}h1{font-size:26px}}</style></head><body><main><h1>How To Do Bodyweight Squats</h1><p>Four new designs using real screenshots from your squat footage, with photographic touch-ups. Choose 1, 2, 3, or 4 in the chat. Tap an image to see it full size.</p>''']
for n in range(1,5):html.append(f'<section><h2>Design {n}</h2><div><figure><a href="{n}-instagram.jpg"><img src="{n}-instagram.jpg"></a><figcaption>Instagram</figcaption></figure><figure><a href="{n}-youtube.jpg"><img src="{n}-youtube.jpg"></a><figcaption>YouTube</figcaption></figure></div></section>')
html.append('</main></body></html>');(root/'index.html').write_text(''.join(html))
sheet=Image.new('RGB',(4*440,2*440+65),'#0f1925');d=ImageDraw.Draw(sheet)
for n in range(1,5):
 d.text(((n-1)*440+10,8),f'Design {n}   Instagram / YouTube',fill='white',font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',20))
 for j,p in enumerate(['instagram','youtube']):
  x=Image.open(root/f'{n}-{p}.jpg');x.thumbnail((210,400));sheet.paste(x,((n-1)*440+j*215+5,40))
sheet=sheet.crop((0,0,1760,450));sheet.save(root/'overview.jpg',quality=90)
print(root)

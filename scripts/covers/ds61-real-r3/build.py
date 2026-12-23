from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import hashlib,json
src=Path.home()/'Library/Application Support/AbsByAI Reviews/10231/page';out=Path('Short-form video content/covers/review/ds61-bodyweight-squats-real-r3');out.mkdir(parents=True,exist_ok=True)
rows=[]
for platform,y,photo_y in [('instagram',240,595),('youtube',96,455)]:
 canvas=Image.open(src/f'3-{platform}.jpg').convert('RGB')
 d=ImageDraw.Draw(canvas);top=y+362;d.rectangle((0,top-6,1079,1919),fill='#101b24')
 photo=Image.open(src/f'1-{platform}.jpg').convert('RGB').crop((0,photo_y,1080,photo_y+1325))
 photo=photo.resize((1024,1256),Image.Resampling.LANCZOS);canvas.paste(photo,(28,top));d=ImageDraw.Draw(canvas);d.rectangle((25,top-3,1054,top+1258),outline='#ddf72e',width=6)
 p=out/f'{platform}.jpg';canvas.save(p,quality=95,subsampling=0);rows.append({'platform':platform,'file':p.name,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size})
(out/'manifest.json').write_text(json.dumps({'status':'awaiting Dan review','request':'Design 1 photo inside Design 3, one green outline','files':rows},indent=2))
html='''<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Bodyweight Squats Cover Revision</title><style>*{box-sizing:border-box}body{margin:0;background:#101a25;color:#f5f7fa;font:17px/1.5 -apple-system,BlinkMacSystemFont,Arial}main{max-width:1000px;margin:auto;padding:26px 18px}h1{font-size:30px}p{color:#d2dce7}.pair{display:grid;grid-template-columns:1fr 1fr;gap:20px}figure{margin:0}img{width:100%;height:auto;border-radius:6px}figcaption{padding:8px 0}@media(max-width:650px){main{padding:16px 10px}.pair{gap:8px}h1{font-size:25px}}</style></head><body><main><h1>Bodyweight Squats: Revised Cover</h1><p>Design 1’s photo in Design 3’s layout, with one green outline. Please check both versions and tell me if you approve them.</p><div class="pair"><figure><a href="instagram.jpg"><img src="instagram.jpg" alt="Instagram cover"></a><figcaption>Instagram</figcaption></figure><figure><a href="youtube.jpg"><img src="youtube.jpg" alt="YouTube cover"></a><figcaption>YouTube</figcaption></figure></div></main></body></html>'''
(out/'index.html').write_text(html)
sheet=Image.new('RGB',(900,850),'#101a25');d=ImageDraw.Draw(sheet);font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',24)
for i,platform in enumerate(['instagram','youtube']):
 x=Image.open(out/f'{platform}.jpg');x.thumbnail((410,730));sheet.paste(x,(i*450+20,55));d.text((i*450+25,18),platform.title(),font=font,fill='white')
sheet.crop((0,0,900,800)).save(out/'overview.jpg',quality=92)
print(out.resolve())

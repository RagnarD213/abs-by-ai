from pathlib import Path
from PIL import Image,ImageOps,ImageDraw
import json,re
R=Path('/Users/danielrose/Projects/Claude/Projects/Abs By AI');W=Path(__file__).resolve().parents[1];O=W/'evidence';O.mkdir(exist_ok=True)
p=R/'photos/finalized social media photos';files=[x for x in p.glob('*_FINAL_PRIMARY.jpg') if not x.name.startswith('._')];files.sort(key=lambda x:x.name);(W/'records/photo-inventory.json').write_text(json.dumps(list(map(str,files)),indent=2))
for k in range(0,len(files),35):
 sheet=Image.new('RGB',(7*180,5*240),'#13283a')
 for j,f in enumerate(files[k:k+35]):
  im=ImageOps.exif_transpose(Image.open(f)).convert('RGB');im.thumbnail((176,210));x=j%7*180+(180-im.width)//2;y=j//7*240;sheet.paste(im,(x,y));ImageDraw.Draw(sheet).text((j%7*180+3,y+213),f.stem.replace('_FINAL_PRIMARY',''),fill='white')
 sheet.save(O/f'photos-{k//35+1}.jpg')
print('CONTACTS',len(files),(len(files)+34)//35)

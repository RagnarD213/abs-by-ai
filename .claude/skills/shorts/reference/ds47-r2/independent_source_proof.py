from pathlib import Path
import subprocess,os,hashlib,json
from PIL import Image,ImageDraw
R=Path('/Users/danielrose/Projects/Claude/Projects/Abs By AI');W=Path(__file__).resolve().parents[1];P=W.parent/'round1';F=R/'Media/video_edit/bin/ffmpeg';D=Path('/tmp/absbyai-scratch/DS-47/independent-source-proof');D.mkdir(parents=True,exist_ok=True);imgs=[];hashes={}
for name,p,ts in [('B0450',P/'review/media/B0450-graded.mp4',[0,1.6,5.4]),('G01',P/'hf/renders/G01.mov',[1,4,7]),('B0428',P/'review/media/B0428-graded.mp4',[0,4,8.5])]:
 hashes[str(p)]=hashlib.sha256(p.read_bytes()).hexdigest()
 for i,t in enumerate(ts):
  dst=D/f'{name}-{i}.jpg';vf='scale=640:360:in_color_matrix=bt709:in_range=tv' if name!='G01' else 'scale=360:640:in_color_matrix=bt601:in_range=tv';subprocess.run([str(F),'-v','error','-y','-i',str(p),'-ss',str(t),'-frames:v','1','-vf',vf,str(dst)],check=True);im=Image.open(dst).convert('RGB');box=Image.new('RGB',(640,690),'#111111');box.paste(im,((640-im.width)//2,30));ImageDraw.Draw(box).text((5,5),f'INDEPENDENT ORIGINAL {name} {t}s',fill='yellow');imgs.append(box)
sheet=Image.new('RGB',(640*3,690*3),'#111111')
for i,im in enumerate(imgs):sheet.paste(im,((i%3)*640,(i//3)*690))
sheet.save(W/'evidence/independent-original-source-proof.jpg');(W/'evidence/independent-source-hashes.json').write_text(json.dumps(hashes,indent=2)+'\n');print('Independent originals extracted:',list(hashes))

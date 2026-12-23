"""gym clip grades beside Dan's approved poolside grade: row 0 the parent's lift, rows 1-2 richer candidates. One bounded step."""
import subprocess, glob, numpy as np, io
from PIL import Image
W="/Volumes/SSK SSD/_edit_work/SL-32"; FF="/Users/danrrose/Projects/Claude/Projects/Abs By AI/Media/video_edit/bin/ffmpeg"; O="/private/tmp/claude-501/s/403375584676/scratchpad/ro37/"
K1="curves=all='0/0 0.12/0.175 0.35/0.395 0.7/0.718 1/1',eq=saturation=1.025"; K2="curves=all='0/0 0.12/0.230 0.35/0.440 0.7/0.736 1/1',eq=saturation=1.050"
V1="curves=all='0/0 0.06/0.045 0.2/0.235 0.4/0.475 0.7/0.79 1/1',eq=saturation=1.32,colorbalance=rm=0.03:bm=-0.03"
V2="curves=all='0/0 0.06/0.05 0.2/0.27 0.4/0.53 0.7/0.83 1/1',eq=saturation=1.45,colorbalance=rm=0.04:gm=0.005:bm=-0.04"
def grab(p,t,vf):
    b=subprocess.run([FF,"-nostdin","-v","error","-ss",str(t),"-i",p,"-frames:v","1","-vf","scale=in_color_matrix=bt709:in_range=tv,"+vf,"-f","image2pipe","-c:v","png","-"],capture_output=True); return Image.open(io.BytesIO(b.stdout)).convert("RGB").resize((300,447))
def st(im):
    a=np.asarray(im)/255.; l=a@[.2126,.7152,.0722]; return "luma %3.0f black %.2f sat %.2f"%(np.median(l)*255,(l<16/255).mean(),np.median((a.max(2)-a.min(2))/(a.max(2)+1e-6)))
C=[("B0566",9,.38,K2),("B0678",7,.45,K1),("B0688",2.4,.35,K2),("B0682",3.6,.29,K1),("B0673",17,.39,K2)]
s=Image.new("RGB",(1800,1341)); d=grab(f"{W}/round1/vbase/005192_005312.mp4",1,"crop=iw:iw*1.4907:0:60,scale=600:-2"); print("Dan",st(d))
for j in range(3):
    s.paste(d,(0,j*447))
    for i,(c,t,x,k) in enumerate(C):
        im=grab(glob.glob(f"{W}/src/{c}_*.mp4")[0],t,f"crop=iw*0.377:ih:iw*{x}:0,scale=600:-2,"+[k,V1,V2][j]); s.paste(im,((i+1)*300,j*447)); print(j,c,st(im))
s.save(O+"grades.jpg",quality=90)

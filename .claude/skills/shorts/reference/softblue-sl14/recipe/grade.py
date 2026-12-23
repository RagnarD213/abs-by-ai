"""colour numbers of every cover as cropped, beside Dan's own shots (canvas picture area). grade.py A"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import cv2, numpy as np, batch as Bt, plans as P
Bt.cv2=cv2
def st(f):
    f=f.astype(np.float32)/255; y=f@np.array([.2126,.7152,.0722],np.float32); hsv=cv2.cvtColor(f,cv2.COLOR_RGB2HSV)
    p=np.percentile(y,[2,50,98]); m=(y>.15)&(y<.85); c=f[m].mean(0) if m.sum()>500 else f.reshape(-1,3).mean(0)
    return "p2 %.2f p50 %.2f p98 %.2f mean %.2f sat %.2f R-B %+.2f"%(p[0],p[1],p[2],y.mean(),hsv[...,1].mean(),c[0]-c[2])
for S in sys.argv[1:]:
    s=Bt.Short(S)
    for sh in s.shots:
        i=(sh["f0"]+sh["f1"])//2; f,_=s.picture(i,graphics=False); c=sh.get("cover")
        if c: x,y,w,h=Bt.clip_box(c); f=f[y:y+h,x:x+w]
        else: f=f[310:]
        print(S,sh["idx"],(c or {}).get("id","DAN"),st(f),flush=True)
    s.close()

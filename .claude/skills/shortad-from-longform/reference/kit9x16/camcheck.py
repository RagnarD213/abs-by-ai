#!/usr/bin/env python3
"""Camera check on a delivered file: the sideways shift of the picture between consecutive frames inside every talking
shot (phase correlation on the upper half, where the background is). A shift over the bound on a frame that is NOT a
picture cut is a crop jump: the fault round 3's judges measured (a re-centre at a zoom boundary, a crop change a frame
before or after its cut). usage: camcheck.py VIDEO W H [bound_px]"""
import sys, json, subprocess, numpy as np, cv2
sys.path.insert(0, ".")
import beats
FF="/Users/danielrose/Documents/Claude/Projects/Abs By AI/Media/video_edit/bin/ffmpeg"
V, W, H = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); BOUND = float(sys.argv[4]) if len(sys.argv) > 4 else 10.0
FPS=30000/1001; sw=270; sh=round(sw*H/W); k=W/sw
tl,_=beats.timeline()
talk=[(round(b["t0"]*FPS),round(b["t1"]*FPS)) for b in tl if b["kind"]=="talk"]
E=json.load(open("edl_picture.json")); cuts={int(round(q["cut_in"]*FPS)) for q in E}|{q.get("n0",-1) for q in E}
fl=[(round(a*FPS),round(b*FPS)) for a,b in beats.FLASHES]
p=subprocess.Popen([FF,"-v","error","-i",V,"-vf",f"scale={sw}:{sh},format=gray","-f","rawvideo","-"],stdout=subprocess.PIPE)
prev=None; g=0; dxs={}; sx=sw//5; rows=slice(0,int(sh*0.6))
hl=cv2.createHanningWindow((sx,rows.stop),cv2.CV_32F)
while True:
    buf=p.stdout.read(sw*sh)
    if len(buf)<sw*sh: break
    f=np.frombuffer(buf,np.uint8).reshape(sh,sw).astype(np.float32)
    if prev is not None and any(a< g <b for a,b in talk) and not any(a-1<=g<=b+1 for a,b in fl):
        (dl,_),rl=cv2.phaseCorrelate(prev[rows,:sx],f[rows,:sx],hl); (dr,_),rr=cv2.phaseCorrelate(prev[rows,-sx:],f[rows,-sx:],hl)
        if min(rl,rr)>0.2 and abs(dl-dr)*k<4: dxs[g]=(dl+dr)/2*k          # both background strips agree: the CROP moved
    prev=f; g+=1
jumps=[]; pans=0
for g_,dx in dxs.items():
    if abs(dx)<BOUND: continue
    nb=[abs(dxs.get(g_+o,0.0)) for o in (-2,-1,1,2)]
    if max(nb)<max(3.0,abs(dx)/3):                              # an isolated one-frame step, not part of a pan
        near=min((abs(g_-c),c) for c in cuts)
        jumps.append((g_,round(g_/FPS,3),round(dx,1),"ON THE CUT" if near[0]==0 else f"cut {near[1]-g_:+d}f" if near[0]<=3 else "mid-shot"))
    else: pans+=1
on=[j for j in jumps if j[3]=="ON THE CUT"]; off=[j for j in jumps if j[3]!="ON THE CUT"]
print(f"{V[-44:]}: {g} frames, {len(dxs)} measured; isolated one-frame crop steps over {BOUND:.0f} px: {len(on)} on a cut frame (expected), {len(off)} elsewhere; {pans} frames inside smooth pans over the bound; max pan {max((abs(v) for v in dxs.values()),default=0):.0f} px/frame")
for j in off: print("  ",j)

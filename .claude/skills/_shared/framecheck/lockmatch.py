#!/usr/bin/env python3
"""lockmatch.py START END OUT [GROW=18]: lockstill for a person against a smooth sky, sea or wall.

lockstill.py keeps a band of END around the person. When END's sky is a few levels off START's, that band shows as a pale ring
(RA-57 R3, 2026-12-22: +4.5 blue in the ring, a blind reviewer failed the pair for it). This first shifts END's background to
START's colour, measured just outside the person and carried smoothly inward, then blends the same way. The person's own pixels
are not changed. Prints the ring's colour difference to START after and before. Run gate.py afterwards as usual."""
import sys,cv2,numpy as np
import mediapipe as mp
def person(img):
    with mp.solutions.pose.Pose(static_image_mode=True,model_complexity=2,enable_segmentation=True) as P:
        r=P.process(cv2.cvtColor(img,cv2.COLOR_BGR2RGB));return (r.segmentation_mask>.3).astype(np.uint8)
S=cv2.imread(sys.argv[1]);E=cv2.imread(sys.argv[2]);g=int(sys.argv[4]) if len(sys.argv)>4 else 18
if E.shape!=S.shape:
    H,W=S.shape[:2];h,w=E.shape[:2];k=max(W/w,H/h);E=cv2.resize(E,(round(w*k),round(h*k)),interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC);y=(E.shape[0]-H)//2;x=(E.shape[1]-W)//2;E=E[y:y+H,x:x+W]
el=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
ps,pe=person(S),person(E);u=np.maximum(ps,pe);m=cv2.dilate(u,el(g))
s,e=S.astype(np.float32),E.astype(np.float32);D=s-e
known=((cv2.dilate(u,el(8))==0)&(np.abs(D).max(2)<30)).astype(np.float32);n=np.zeros_like(D);W=np.zeros(known.shape,np.float32)
for sg,wt in((10,1.),(30,.05),(90,.002)):      # near colours first, far ones only where nothing near is known
    n+=wt*cv2.GaussianBlur(D*known[...,None],(0,0),sg);W+=wt*cv2.GaussianBlur(known,(0,0),sg)
field=n/np.maximum(W,1e-6)[...,None]
core=cv2.GaussianBlur(cv2.erode(pe,el(3)).astype(np.float32),(0,0),2)[...,None];e2=e+field*(1-core)
w=cv2.GaussianBlur(cv2.dilate(m,el(6)).astype(np.float32),(0,0),5)[...,None]
O=np.clip(e2*w+s*(1-w)+.5,0,255).astype(np.uint8);cv2.imwrite(sys.argv[3],O,[1,96])
ring=(cv2.dilate(pe,el(24))>0)&(cv2.dilate(u,el(8))==0)&(np.arange(S.shape[0])[:,None]<560)
print(sys.argv[3].split("/")[-1],"ring diff to START mean",np.round((O.astype(float)-S)[ring].mean(0),2),"was",np.round((e-s)[ring].mean(0),2))

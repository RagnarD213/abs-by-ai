"""runs of 3+ near-identical consecutive frames in the picture area. freeze.py S..."""
import sys,subprocess as sp,numpy as np,json; sys.path.insert(0,"recipe"); import deliver as D, plans as P
FF="/Users/danrrose/Projects/Claude/Projects/Abs By AI/Media/video_edit/bin/ffmpeg"
for S in sys.argv[1:]:
    r=sp.run([FF,"-nostdin","-v","error","-i",D.dname(S),"-vf","crop=1080:1050:0:330,scale=270:262,format=gray","-f","rawvideo","-"],stdout=sp.PIPE).stdout
    a=np.frombuffer(r,np.uint8).reshape(-1,262,270).astype(np.int16); d=np.abs(np.diff(a,axis=0)).mean((1,2)); st=d<.12; i=0; out=[]
    while i<len(st):
        if st[i]:
            j=i
            while j<len(st) and st[j]: j+=1
            if j-i>=2: out.append((round(i/29.97,2),j-i+1))
            i=j
        else: i+=1
    print(S,len(a),"freezes (t, frames):",out)

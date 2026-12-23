"""Remove per-frame invented detail ("glitter") from an AI clip: motion-compensated blend of each source frame with its neighbours
(dense flow, weights drop where the pictures disagree, so occlusions and real changes stay), then a light softening.
steady.py IN OUT T0 DUR [sigma] [radius]   keeps the source size and frame rate; silent, picture only."""
import sys,subprocess as sp,numpy as np,cv2,re
cv2.setNumThreads(3)
FF="/Users/danrrose/Projects/Claude/Projects/Abs By AI/Media/video_edit/bin/ffmpeg"
src,out,t0,dur=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]); sig=float(sys.argv[5]) if len(sys.argv)>5 else .6; R=int(sys.argv[6]) if len(sys.argv)>6 else 2
i=sp.run([FF,"-hide_banner","-nostdin","-i",src],capture_output=True,text=True).stderr; v=[l for l in i.splitlines() if "Video:" in l][0]; W,H=map(int,re.search(r" (\d{3,4})x(\d{3,4})",v).groups()); fps=re.search(r"([\d.]+) fps",v).group(1); fps={"23.98":"24000/1001","29.97":"30000/1001"}.get(fps,fps)
raw=sp.run([FF,"-nostdin","-v","error","-ss",str(t0),"-i",src,"-t",str(dur),"-vf","scale=in_color_matrix=bt709,format=bgr24","-f","rawvideo","-"],capture_output=True).stdout
fr=np.frombuffer(raw,np.uint8).reshape(-1,H,W,3); N=len(fr); g=[cv2.cvtColor(f,cv2.COLOR_BGR2GRAY) for f in fr]; s=.5; sm=[cv2.resize(x,None,fx=s,fy=s,interpolation=cv2.INTER_AREA) for x in g]
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); gx,gy=np.meshgrid(np.arange(W,dtype='f'),np.arange(H,dtype='f'))
p=sp.Popen([FF,"-nostdin","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",fps,"-i","-","-vf",(f"gblur=sigma={sig}," if sig else "")+"scale=out_color_matrix=bt709:out_range=tv,format=yuv420p","-c:v","libx264","-preset","fast","-crf","10","-threads","3","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709",out],stdin=sp.PIPE)
for t in range(N):
    acc=fr[t].astype('f'); w=np.ones((H,W),'f'); base=cv2.GaussianBlur(g[t].astype('f'),(0,0),2)
    for d in [x for k in range(1,R+1) for x in (-k,k)]:
        u=t+d
        if not 0<=u<N: continue
        f=dis.calc(sm[t],sm[u],None); f=cv2.resize(f,(W,H),interpolation=cv2.INTER_LINEAR)/s
        q=cv2.remap(fr[u],gx+f[...,0],gy+f[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype('f')
        e=np.abs(cv2.GaussianBlur(cv2.cvtColor(q.astype('u1'),cv2.COLOR_BGR2GRAY).astype('f'),(0,0),2)-base); k=np.exp(-(e/5.)**2)
        acc+=q*k[...,None]; w+=k
    p.stdin.write(np.clip(acc/w[...,None]+.5,0,255).astype('u1').tobytes())
p.stdin.close(); p.wait(); print(out.split("/")[-1],N,"frames",W,H,fps)

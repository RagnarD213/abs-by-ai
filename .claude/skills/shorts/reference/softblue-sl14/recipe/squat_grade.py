"""Grade for the rear-view squat (Pexels 4921644): neutral windows held below clipping, midtone contrast, warm skin. squat_grade.py IN OUT"""
import sys,subprocess as sp,numpy as np,cv2
FF="/Users/danrrose/Projects/Claude/Projects/Abs By AI/Media/video_edit/bin/ffmpeg"; i,o=sys.argv[1:3]
c=cv2.VideoCapture(i); w,h,f=int(c.get(3)),int(c.get(4)),c.get(5); c.release(); L=np.array([.2126,.7152,.0722],np.float32)
def g(im,hi=.93,warm=1.3,sat=1.5,gm=.92,con=1.12):
    x=np.clip(im*np.array([.985,1.01,.985],np.float32),0,1); m=np.exp(-((x@L-.45)/.20)**2)[...,None]
    x=np.clip((x**gm-.45)*con+.45,0,1.2); x=np.where(x>.7,.7+(x-.7)*(hi-.7)/.3,x); x=x*(1+m*np.array([.20,.02,-.22],np.float32)*warm); l=(x@L)[...,None]
    return np.clip(l+(x-l)*(1+(sat-1)*m),0,1)
a=sp.Popen([FF,"-nostdin","-v","error","-i",i,"-vf","scale=in_color_matrix=bt709,format=rgb24","-f","rawvideo","-"],stdout=sp.PIPE)
b=sp.Popen([FF,"-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{w}x{h}","-r",str(round(f,3)),"-i","-","-vf","scale=out_color_matrix=bt709:out_range=tv,format=yuv420p","-c:v","libx264","-crf","10","-preset","medium","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-color_range","tv",o],stdin=sp.PIPE); n=0
while True:
    d=a.stdout.read(w*h*3)
    if len(d)<w*h*3: break
    b.stdin.write((g(np.frombuffer(d,np.uint8).reshape(h,w,3).astype(np.float32)/255)*255+.5).astype(np.uint8).tobytes()); n+=1
b.stdin.close(); assert b.wait()==0; print(n,"frames")

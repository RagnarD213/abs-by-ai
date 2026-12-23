"""Soft darkening toward the bottom edge, so the gray AI line reads over a bright patterned floor. floor_shade.py IN OUT START FLOOR (START 0..1 of the height, FLOOR = gain at the bottom)"""
import sys,subprocess as sp,numpy as np
FF="/Users/danrrose/Projects/Claude/Projects/Abs By AI/Media/video_edit/bin/ffmpeg"
import cv2
i,o,s,g=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]); c=cv2.VideoCapture(i); w,h,f=int(c.get(3)),int(c.get(4)),c.get(5); r="30000/1001" if abs(f-29.97)<.01 else str(round(f,3))
y=np.clip((np.arange(h)/h-s)/(.93-s),0,1); k=(1-(1-g)*(y*y*(3-2*y)))[:,None,None].astype(np.float32); c.release()
a=sp.Popen([FF,"-nostdin","-v","error","-i",i,"-vf","scale=in_color_matrix=bt709,format=bgr24","-f","rawvideo","-"],stdout=sp.PIPE)
b=sp.Popen([FF,"-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{w}x{h}","-r",r,"-i","-","-vf","scale=out_color_matrix=bt709:out_range=tv,format=yuv420p","-c:v","libx264","-preset","medium","-crf","10","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-color_range","tv",o],stdin=sp.PIPE); n=0
while True:
    d=a.stdout.read(w*h*3)
    if len(d)<w*h*3: break
    b.stdin.write(np.clip(np.frombuffer(d,np.uint8).reshape(h,w,3)*k+.5,0,255).astype(np.uint8).tobytes()); n+=1
b.stdin.close(); assert b.wait()==0; print(n,"frames")

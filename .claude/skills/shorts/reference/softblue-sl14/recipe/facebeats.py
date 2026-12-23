"""Short stretches of an AI shot, each with a box on the man's own face, for a head that moves over a detailed background.
facebeats.split(film, a, b) -> [(a, b, [x, y, w, h])], contiguous, covering a..b."""
import sys; SH="/Users/danrrose/Projects/Claude/Projects/Abs By AI/.claude/skills/_shared"; sys.path.insert(0,SH)
from framecheck import texture as T
FF="/Users/danrrose/Projects/Claude/Projects/Abs By AI/Media/video_edit/bin/ffmpeg"; FPS=30000/1001
def split(path,a,b,minw=80,step=40,minlen=6):
    film=T.Film(FF,path); f0,n=film.span((a,b)); fr=list(film.read(f0,n)); box=[]
    for x in fr:
        c=[q for q in T.faces(x) if q[2]>=minw]; box.append(tuple(c[0][:4]) if c else None)
    known=[k for k,q in enumerate(box) if q]; assert known,"no face"
    for k in range(n):                                   # a frame where the finder misses takes the nearest found box
        if box[k] is None: box[k]=box[min(known,key=lambda j:abs(j-k))]
    runs=[]; i=0
    while i<n:
        j=i
        while j+1<n:
            q=box[i:j+2]
            if j+1-i>=minlen and (max(z[0] for z in q)-min(z[0] for z in q)>step or max(z[1] for z in q)-min(z[1] for z in q)>step): break
            j+=1
        runs.append([i,j]); i=j+1
    if len(runs)>1 and runs[-1][1]-runs[-1][0]+1<minlen: runs[-2][1]=runs[-1][1]; runs.pop()
    out=[]
    for i,j in runs:
        q=box[i:j+1]; cx=sorted(z[0]+z[2]/2 for z in q)[len(q)//2]; cy=sorted(z[1]+z[3]/2 for z in q)[len(q)//2]; w=max(40,min(z[2] for z in q)*.55); h=max(40,min(z[3] for z in q)*.7)
        out.append((a if i==0 else (f0+i)/FPS,b if j==n-1 else (f0+j+1)/FPS,[int(cx-w/2),int(cy-h/2),int(w),int(h)]))
    return out
if __name__=="__main__":
    p,a,b,cam=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4])
    for x,y,r in split(p,a,b):
        m=T.measure(T.Film(FF,p),(x,y),r,360); print(f"{x:.2f}-{y:.2f}",r,"ratio",m["median"] and round(m["median"]/cam,2),"pairs",m["pairs"])

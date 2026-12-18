"""Blind, native full-cadence details for a review packet. No external images, notes, labels or preferred results.
The caller specifies only a digest and numeric rectangles in a movie. Include full-length original and standard sheets as usual.
"""
import hashlib,json,subprocess as sp
from fractions import Fraction
from pathlib import Path

def sha(file):
    h=hashlib.sha256()
    with open(file,'rb') as stream:
        for block in iter(lambda:stream.read(1048576),b''):h.update(block)
    return h.hexdigest()

def validated(request,clip,fp):
    if type(request)!=dict or set(request)!={'sha256','regions'} or request['sha256']!=sha(clip):
        raise ValueError('Detail request must match the exact movie')
    s=json.loads(sp.check_output([str(fp),'-v','error','-select_streams','v:0','-show_entries',
        'stream=width,height,nb_frames,r_frame_rate,avg_frame_rate','-of','json',str(clip)]))['streams'][0]
    rate=Fraction(s['avg_frame_rate'])
    if not 1<=rate<=120 or rate!=Fraction(s['r_frame_rate']):raise ValueError('Constant frame rate required')
    n=int(s['nb_frames']);regions=request['regions']
    if type(regions)!=list or not 1<=len(regions)<=96:raise ValueError('Expected numeric regions')
    pixels=0;frames=0
    for q in regions:
        if type(q)!=list or len(q)!=6 or not all(type(x)==int for x in q):raise ValueError('Expected six integers per region')
        first,end,x,y,w,h=q
        if not(0<=first<end<=n and 0<=x<=s['width']-w and 0<=y<=s['height']-h and
               48<=w<=512 and 48<=h<=384 and x%2==y%2==w%2==h%2==0):
            raise ValueError('Rectangle or frames outside allowed region')
        pixels+=(end-first)*w*h;frames+=end-first
    if pixels>112000000 or frames>2500:raise ValueError('Details exceed the packet limit')
    return s,rate,regions

def emit(clip,ff,fp,request):
    from PIL import Image
    clip=Path(clip)
    stream,rate,regions=validated(request,clip,fp)
    if (clip.parent/'details.json').exists() or list(clip.parent.glob('native-*.png')):
        raise ValueError('Existing detail packet')
    pages=[];index={}
    for q,(first,end,x,y,w,h) in enumerate(regions):
        for n in range(first,end):index.setdefault(n,[]).append(q)
    # Sequential decode, no approximation by seconds or keyframe. Reject a short read or mismatched frame count.
    size=stream['width']*stream['height']*3
    cmd=[str(ff),'-nostdin','-v','error','-threads','1','-i',str(clip),'-map','0:v:0','-an','-threads','1',
         '-vf','trim=end_frame='+str(max(index)+1),'-fps_mode','passthrough','-pix_fmt','rgb24','-c:v','rawvideo','-f','rawvideo','pipe:1']
    live={};cell_counts=[0]*len(regions)
    with sp.Popen(cmd,stdout=sp.PIPE)as p:
        try:
            for n in range(max(index)+1):
                data=p.stdout.read(size)
                if len(data)!=size:raise ValueError('Incomplete source frame')
                if n not in index:continue
                im=Image.frombytes('RGB',(stream['width'],stream['height']),data)
                for q in index[n]:
                    first,end,x,y,w,h=regions[q]
                    cols,rows=3,4
                    pos=(n-first)%(cols*rows)
                    if pos==0:
                        live[q]=(Image.new('RGB',(w*cols,h*min(rows,(end-n+cols-1)//cols))),[])
                    tile,cells=live[q];crop=im.crop((x,y,x+w,y+h))
                    tile.paste(crop,((pos%cols)*w,(pos//cols)*h))
                    cells.append([n,round(float(n/rate),6),hashlib.sha256(crop.tobytes()).hexdigest()])
                    cell_counts[q]+=1
                    if pos+1==rows*cols or n+1==end:
                        path=clip.parent/f'native-{q+1:02d}-{cells[0][0]:07d}.png'
                        tile.save(path,compress_level=3)
                        with Image.open(path) as saved:
                            if saved.tobytes()!=tile.tobytes():raise ValueError('Inexact pixel sheet')
                        pages.append(dict(file=path.name,region=q+1,columns=cols,first=cells[0][0],
                            count=len(cells),cells=cells,sha256=sha(path)))
                        del live[q]
            if p.stdout.read(1) or p.wait():raise ValueError('Unexpected frames')
        finally:
            if p.poll() is None:p.kill()
    if live or cell_counts!=[r[1]-r[0]for r in regions] or request['sha256']!=sha(clip):
        raise ValueError('Full detail coverage required')
    report=dict(movie=request['sha256'],rate=str(rate),regions=regions,counts=cell_counts,pages=pages)
    (clip.parent/'details.json').write_text(json.dumps(report,separators=(',',':')))
    return report

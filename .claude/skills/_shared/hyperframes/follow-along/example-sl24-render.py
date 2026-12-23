"""SL-24 compositor. still K t... | film K OUT [--grade L1|L2|L3] [--from s --to s] [--clean]"""
import sys,json,subprocess,os,numpy as np
sys.path[:0]=['/Volumes/SSK SSD/_edit_work/SL-24/recipe']
import plan as P
sys.path[:0]=[P.ROOT+'/.claude/skills/_shared',P.ROOT+'/.claude/skills/_shared/hyperframes']
import softblue as B, cv2
from PIL import Image,ImageDraw,ImageFilter
W=P.W; F=P.F; FF=P.ROOT+'/Media/video_edit/bin/ffmpeg'
CAL=json.load(open(W+'/work/calibration.json'))['rgb_polynomial']
G={'L1':(1.48,1.075,0),'L2':(1.30,1.05,.012),'L3':(1.62,1.11,-.012)}
def vf(g='L1'):
    sat,con,br=G[g]; ex=[]
    for i,(a,b,d) in enumerate(CAL): ex.append('rgb'[i]+"='clip("+f'({a}*val+({b})*val*val/255+({d})*255)*{[1.012,1.,.99][i]}'+",0,255)'")
    return 'scale=in_color_matrix=bt709:in_range=tv,format=rgb24,lutrgb='+':'.join(ex)+f',format=yuv444p,eq=saturation={sat}:contrast={con}:brightness={(1-con)*0.04+br},format=rgb24'
# wrong-form roll (backlit, about two stops darker): lift, cool the orange, keep the blacks
WVF="scale=in_color_matrix=bt709:in_range=tv,format=rgb24,curves=all='0/0 0.06/0.09 0.15/0.30 0.27/0.50 0.45/0.70 0.70/0.85 1/0.97',colorbalance=rs=0.02:gs=-0.02:bs=0.00:rm=-0.02:gm=-0.035:bm=0.06:rh=-0.02:gh=-0.02:bh=0.05,eq=saturation=0.90"
WVF2=WVF.replace('0.15/0.30 0.27/0.50 0.45/0.70 0.70/0.85','0.15/0.38 0.27/0.61 0.45/0.80 0.70/0.91').replace('saturation=0.90','saturation=0.88')   # the laterals clip was filmed later and is darker
def wvf(s): return WVF2 if s['wrong'].get('lift') else WVF
def dec(roll,t,n,f):
    p=subprocess.Popen([FF,'-nostdin','-v','error','-ss',f'{t:.4f}','-i',f'{W}/src/{roll}.MP4','-frames:v',str(n),'-vf',f,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    for _ in range(n):
        b=p.stdout.read(1920*1080*3)
        if len(b)<1920*1080*3: raise RuntimeError('short decode')
        yield np.frombuffer(b,np.uint8).reshape(1080,1920,3)
    p.stdout.close(); p.wait()
def crop(a,x,y,w,h,ow,oh):
    sx,sy=ow/w,oh/h; M=np.float32([[sx,0,-x*sx+(sx-1)/2],[0,sy,-y*sy+(sy-1)/2]])
    return cv2.warpAffine(a,M,(ow,oh),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE)
def band(im,s):
    d=ImageDraw.Draw(im); fe=B.font(34); size=88
    while max(B.text_w(l,B.font(size)) for l in s['title'])>1080-128: size-=2
    d.rounded_rectangle((64,50,71,86),3,fill=B.CYAN); x=88
    for ch in s['eyebrow']: d.text((x,44),ch,font=fe,fill=B.CYAN); x+=B.text_w(ch,fe)+4
    y=86
    for l in s['title']: d.text((64,y),l,font=B.font(size),fill=B.WHITE); y+=96
    d.line((0,309,1080,309),fill=B.GLASS_LINE,width=2)
def mark(im):
    o=Image.new('RGBA',im.size); d=ImageDraw.Draw(o); f=B.font(30)
    d.text((66,1802),'AbsByAI.com',font=f,fill=(0,0,0,140)); d.text((64,1800),'AbsByAI.com',font=f,fill=(244,250,255,170))
    im.paste(Image.alpha_composite(im.convert('RGBA'),o).convert('RGB'))
_f={}
def field(t):
    i=int(t/.5); u=t/.5-i
    for j in (i,i+1):
        if j not in _f: _f[j]=np.asarray(B.field(j*.5,1080,1920).convert('RGB'),np.float32)
    for j in [j for j in _f if j<i]: del _f[j]
    return (_f[i]*(1-u)+_f[i+1]*u+.5).astype(np.uint8)
def rmask(w,h,r):
    m=Image.new('L',(w*4,h*4)); ImageDraw.Draw(m).rounded_rectangle((0,0,w*4-1,h*4-1),r*4,fill=255); return np.asarray(m.resize((w,h),Image.LANCZOS),np.float32)[...,None]/255
_roof=[]
def roofstep(p):
    # the shift at which the roof rows best repeat the top rows, so the added strip joins without a mirrored chevron
    q=p[:,600:1120].astype(np.float32).mean(2); c=[(np.abs(q[d:d+8]-q[:8]).mean(),d) for d in range(40,120)]; return min(c)[1]
def roof(a,y,g=WVF):
    # the wrong-way clips have about 6 px above his hair at the peak: continue the plain roof upward from a frame where his head is low
    if y>=0: return a,y
    if not _roof: _roof.append(next(dec('C1584',198.5,1,g))[:135].copy())
    n=-y; d=roofstep(_roof[0]); pl=_roof[0][d-n:d].astype(np.float32); pl*=np.median(a[:3,560:800].astype(np.float32),(0,1))/np.maximum(1,np.median(_roof[0][:3,560:800].astype(np.float32),(0,1)))   # light drifts a little over the roll
    out=np.vstack([pl,a.astype(np.float32)])
    st=cv2.resize(a[:48],(a.shape[1],48+n),interpolation=cv2.INTER_CUBIC).astype(np.float32)   # right of him: stretch the roof edge and trees, a mirror would show
    w=np.clip((np.arange(a.shape[1])-1130)/50.,0,1)[None,:,None]; out[:48+n]=out[:48+n]*(1-w)+st*w
    return out.clip(0,255).astype(np.uint8),0
def seg_at(s,i):
    for q in s['wrong']['segs']:
        if q[0]<=i/F<q[1]: return q
def wrong_index(s,i):
    """frame offset inside the wrong-way roll, counted from the earliest clip start"""
    q=seg_at(s,i); return None if q is None else int(round((q[2]-w0(s)+i/F-q[0])*F))
def w0(s): return min(q[2] for q in s['wrong']['segs'])
def wlen(s): return int(round((max(q[2]+q[1]-q[0] for q in s['wrong']['segs'])-w0(s))*F))+3
def big_index(s,i):
    b=s['wrong'].get('big'); t=i/F
    return None if not b or not(b['t0']<=t<b['t1']) else int(round((t-b['t0'])*F))
def compose(k,i,a,wf=None,ov=None,mk=None,clean=False,bf=None):
    s=P.S[k]; h=round(s['win'][3]*s['scale']); im=field(i/F).copy()
    im[310:310+h]=crop(a,s['x0'][i],s['win'][1],s['win'][2],s['win'][3],1080,h)[:1610]
    im=Image.fromarray(im); band(im,s); mark(im)
    if clean: return im
    A=np.asarray(im,np.float32)
    if wf is not None:
        x,y,w,hh=s['wrong']['box']; t=i/F; sg=seg_at(s,i); o=min(1,(t-sg[0])/.2,(sg[1]-t)/.2); o=max(0,o)
        m=rmask(w,hh,24)*o; c=s['wrong']['crop']; q,cy=roof(wf,c[1],wvf(s)); p=crop(q,c[0],cy,c[2],c[3],w,hh).astype(np.float32); A=A.copy(); A[y:y+hh,x:x+w]=A[y:y+hh,x:x+w]*(1-m)+p*m
    if bf is not None:
        g=s['wrong']['big']; x,y,w,hh=g['box']; t=i/F; o=max(0,min(1,(t-g['t0'])/.07,(g['t1']-t)/.07)); m=rmask(w,hh,28)*o; A=A.copy(); A[y:y+hh,x:x+w]=A[y:y+hh,x:x+w]*(1-m)+crop(roof(bf,g['crop'][1],wvf(s))[0],g['crop'][0],max(0,g['crop'][1]),*g['crop'][2:],w,hh).astype(np.float32)*m
    if mk is not None:
        m=mk[...,3:].astype(np.float32)/255; y0,y1=1225,1640; bl=cv2.GaussianBlur(A[y0-60:y1+60],(0,0),14)[60:60+y1-y0]; A=A.copy() if wf is None else A; A[y0:y1]=A[y0:y1]*(1-m[y0:y1])+bl*m[y0:y1]
    if ov is not None:
        al=ov[...,3:].astype(np.float32)/255; A=A*(1-al)+ov[...,:3].astype(np.float32)*al
    return Image.fromarray((A+.5).clip(0,255).astype(np.uint8))
def ovdec(path,t,n):
    p=subprocess.Popen([FF,'-nostdin','-v','error','-ss',f'{t:.4f}','-i',path,'-frames:v',str(n),'-vf','scale=in_color_matrix=bt601:in_range=tv,format=rgba','-f','rawvideo','-pix_fmt','rgba','-'],stdout=subprocess.PIPE); L=1080*1920*4
    for _ in range(n):
        b=p.stdout.read(L)
        if len(b)<L: raise RuntimeError('short overlay '+path)
        yield np.frombuffer(b,np.uint8).reshape(1920,1080,4)
    p.stdout.close(); p.wait()

def film(k,out,g='L1',a=0,b=None,clean=False,audio=None):
    s=P.S[k]; i0=round(a*F); n=(s['n'] if b is None else round(b*F))-i0; w=s['wrong']
    os.makedirs(os.path.dirname(out),exist_ok=True)
    main=dec('C1586',(s['n0']+i0)/F-.004,n,vf(g)); hid=P.cfg(k)['id']
    ov=mk=None
    if not clean: ov=ovdec(f'{W}/hf/renders/{hid}.mov',max(0,i0/F-.004),n); mk=ovdec(f'{W}/hf/renders/{hid}-mask.mov',max(0,i0/F-.004),n)
    wr=None if clean else list(dec('C1584',w0(s),wlen(s),wvf(s))); bg=w.get('big'); bw=list(dec('C1584',bg['a'],round((bg['t1']-bg['t0'])*F)+2,wvf(s))) if bg and not clean else None
    cmd=[FF,'-nostdin','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30000/1001','-i','-']
    if audio: cmd+=['-i',audio]
    cmd+=['-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','medium','-crf','15','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv']
    if audio: cmd+=['-map','0:v','-map','1:a','-c:a','aac','-b:a','320k','-ar','48000']
    cmd=[c if c!='-nostdin' else '-y' for c in cmd]+['-movflags','+faststart',out]
    e=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    for j in range(n):
        i=i0+j; wi=None if clean else wrong_index(s,i)
        im=compose(k,i,next(main),None if wi is None else wr[wi],next(ov) if ov else None,next(mk) if mk else None,clean,None if clean or big_index(s,i) is None else bw[big_index(s,i)]); e.stdin.write(im.tobytes())
    e.stdin.close(); assert e.wait()==0; print(out,n,flush=True)
if __name__=='__main__':
    import argparse; q=argparse.ArgumentParser(); q.add_argument('k');q.add_argument('out');q.add_argument('--grade',default='L1');q.add_argument('--a',type=float,default=0);q.add_argument('--b',type=float);q.add_argument('--clean',action='store_true');q.add_argument('--audio'); z=q.parse_args()
    film(z.k,z.out,z.grade,z.a,z.b,z.clean,z.audio)

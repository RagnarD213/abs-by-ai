"""S1 = the parent's song at the parent's own phase, -14 LUFS. S2 = S1 plus a soft tick on every rep. Level matched."""
import sys,subprocess,re;sys.path[:0]=['/Volumes/SSK SSD/_edit_work/SL-24/recipe'];import plan as P,numpy as np
from scipy.io import wavfile
FF=P.ROOT+'/Media/video_edit/bin/ffmpeg';sr,x=wavfile.read(P.W+'/work/song.wav');x=x.astype(np.float64)/32768
def lufs(f): 
    e=subprocess.run([FF,'-nostdin','-hide_banner','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('Summary')[1]
    return float(re.search(r'I:\s+(-?[\d.]+)',e)[1]),float(re.search(r'Peak:\s+(-?[\d.]+)',e)[1])
def lim(z,c=10**(-1.6/20)):
    from scipy.ndimage import minimum_filter1d,uniform_filter1d
    g=np.minimum(1,c/np.maximum(np.abs(z).max(1),1e-9));w=int(.006*sr)|1;g=uniform_filter1d(minimum_filter1d(g,w),w);return z*g[:,None]
def save(f,z,target=-14.0):
    final,f=f,f+'.part.wav'   # a run that is cut short must never leave an unlevelled mix behind
    for _ in range(4):
        wavfile.write(f,sr,(lim(z)*32767).round().astype(np.int16));i,p=lufs(f)
        if abs(i-target)<.08: break
        z=z*10**((target-i)/20)
    assert abs(i-target)<.15,(f,i)
    import os; os.replace(f,final)
    print(final.split('/')[-1],i,'LUFS peak',p)
for k,s in P.S.items():
    a=P.SONG[k];i=round(a*sr);n=round(s['dur']*sr);y=x[i:i+n].copy();f=int(.008*sr);y[:f]*=np.linspace(0,1,f)[:,None];g=int(.7*sr);y[-g:]*=(np.cos(np.linspace(0,np.pi,g))/2+.5)[:,None]
    save(f"{P.W}/work/{k}_S1.wav",y);r=np.sqrt((y**2).mean());z=y.copy()
    def tick(t,fq,q):
        m=int(.2*sr);u=np.arange(m)/sr;w=(np.sin(2*np.pi*fq*u)+.4*np.sin(4*np.pi*fq*u))*np.exp(-u*26)*np.minimum(1,u/.002);j=int(t*sr);e=min(len(z),j+m);z[j:e]+=(w[:e-j]*q)[:,None]
    for t in s['rs']: tick(t+.24,1046,r*2.2)
    tick(s['re'][-1],1568,r*2.2);save(f"{P.W}/work/{k}_S2.wav",z)

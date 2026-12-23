"""Smudge check on every layer the renderer lays over the picture. Clear areas come from the locked layout, not from the layers."""
import sys,os,glob,json,subprocess,numpy as np,cv2; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import lib,batch as Bt
T="/Users/danrrose/Projects/Claude/Projects/Abs By AI/.claude/skills/_shared/smudge/check.py"; W="/Volumes/SSK SSD/_edit_work/SL-32/round1"; O=W+"/smudge"; os.makedirs(O,exist_ok=True)
def chk(name,args,files):
    r=subprocess.run(["python3","-B",T,*args,*files],capture_output=True,text=True); open(f"{O}/{name}.jsonl","w").write(r.stdout+r.stderr); print(name,"exit",r.returncode,"layers",len(files)); return r.returncode
rc=0
for S in sys.argv[1:]:
    d=f"{W}/build/{S}"; s=Bt.Short(S)
    m=np.zeros((1920,1080),np.uint8); m[1395:1690,30:1050]=255; mp=f"{O}/cap_mask.png"; cv2.imwrite(mp,m)
    caps=sorted(x for x in glob.glob(d+"/cap/cue*.png") if "._" not in x)[:len(s.caps)]; rc|=chk(f"{S}_captions",["--allowed-mask",mp],caps)
    for g in s.man:
        fd=f"{O}/{S}_{g['id']}"; os.makedirs(fd,exist_ok=True); [os.remove(x) for x in glob.glob(fd+"/*.png")]
        subprocess.run([lib.FF,"-nostdin","-v","error","-i",g["mov"],"-pix_fmt","rgba",fd+"/f_%04d.png"],check=True)
        fs=sorted(x for x in glob.glob(fd+"/f_*.png") if "._" not in x); im=cv2.imread(fs[0],-1); print(S,g["id"],"frames",len(fs),"want",round((g["b"]-g["a"])*Bt.FPS),"size",im.shape)
        x0,y0,x1,y1=g["box"]; oy=0 if im.shape[0]==1920 else g["band"][0]
        m=np.zeros(im.shape[:2],np.uint8); m[g['band'][0]-oy:g['band'][1]-oy,x0:x1+1]=255      # the template's declared band (it rises in over 3 frames, then floats); sides exact
        mp=f"{O}/{S}_{g['id']}_mask.png"; cv2.imwrite(mp,m); rc|=chk(f"{S}_{g['id']}",["--allowed-mask",mp,"--allow-empty"],fs)
a,b=Bt.fine_print(); m=np.zeros((1920,1080),np.uint8); m[1840:1912,150:930]=255; cv2.imwrite(O+"/ai_mask.png",m); cv2.imwrite(O+"/ai.png",cv2.cvtColor(np.asarray(a).astype(np.uint8),cv2.COLOR_RGBA2BGRA)); print("ai box",b); rc|=chk("ai_line",["--allowed-mask",O+"/ai_mask.png"],[O+"/ai.png"])
sys.exit(rc)

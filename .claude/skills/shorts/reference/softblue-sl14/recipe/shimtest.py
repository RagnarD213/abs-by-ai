"""glitter of every AI cover, scaler and denoise variants, against each Short's own camera stretch. shimtest.py S variant..."""
import sys,os,json,subprocess as sp
sys.path.insert(0,"recipe"); SH="/Users/danrrose/Projects/Claude/Projects/Abs By AI/.claude/skills/_shared"; sys.path.insert(0,SH)
import plans as P; from framecheck import texture as T
FF="/Users/danrrose/Projects/Claude/Projects/Abs By AI/Media/video_edit/bin/ffmpeg"; W="/Volumes/SSK SSD/_edit_work/SL-14/round1/"
V={"g7":("bicubic","gblur=sigma=0.7,"),"g8":("bicubic","gblur=sigma=0.85,"),"d720":("bicubic","scale=-2:720:flags=area,"),"d600":("bicubic","scale=-2:600:flags=area,"),"d720t":("bicubic","scale=-2:720:flags=area,atadenoise=0a=0.05:0b=0.1:1a=0.05:1b=0.1:2a=0.05:2b=0.1:s=5,"),"now":("lanczos",""),"bic":("bicubic",""),"dn1":("bicubic","hqdn3d=1.5:1.5:6:6,"),"dn2":("bicubic","hqdn3d=3:3:10:10,"),"nlm":("bicubic","nlmeans=s=2.5:p=5:r=9,"),"g1":("bicubic","gblur=sigma=1.0,"),"td":("bicubic","atadenoise=0a=0.03:0b=0.06:1a=0.03:1b=0.06:2a=0.03:2b=0.06:s=5,")}
S=sys.argv[1]; vs=sys.argv[2:]; pj=json.load(open(W+f"build/{S}/gate/plan.json")); film=[x for x in os.listdir(W+"deliver") if f"short{P.ORDER[S]}_" in x and x.endswith(".mp4") and not x.startswith(".")][0]
cam=T.measure(T.Film(FF,W+"deliver/"+film),tuple(pj["camera_ref"]["beat"]),None,150)["median"]; print(S,"camera",round(cam,2),flush=True)
RECT={"stairs":[320,465,215,251],"floor":[301,830,349,405],"situp":[257,687,294,217],"sofa":[496,334,522,624]}
os.makedirs("build/shim",exist_ok=True)
for c in P.COVERS[S]:
    if not c.get("ai") or os.environ.get("ONLY",c["id"])!=c["id"]: continue
    src0=W+"clips/ai/"+os.path.basename(c["src"]); src=src0; d=min(float(c["b"][1:])-float(c["a"][1:]),3.2); out=[]
    i=[l.split("Video:")[1].split(",") for l in sp.run([FF,"-hide_banner","-nostdin","-i",src],capture_output=True,text=True).stderr.splitlines() if "Video:" in l][0]
    for v in vs:
        if v.startswith("st") and v!="st":
            sg,rr=v[2:].split("r"); src=W+f"build/shim/{S}_{c['id']}_{v}_src.mp4"; sp.run(["python3",W+"recipe/steady.py",src0,src,str(c["t"]),f"{d+.1:.2f}",str(int(sg)/10),rr],check=True,stdout=sp.DEVNULL); T0=0; V[v]=("bicubic","")
        elif v=="clean": src=src0.replace("clips/ai/","clips/ai_clean/"); T0=c["t"]; V[v]=("bicubic","")
        else: src=src0; T0=c["t"]
        fl,dn=V[v]; f=f"build/shim/{S}_{c['id']}_{v}.mp4"
        vf=f"{dn}fps=30000/1001,scale=1080:1610:force_original_aspect_ratio=increase:flags={fl}:in_color_matrix=bt709,crop=1080:1610:(iw-1080)*{c.get('fx',.5)}:(ih-1610)*{c.get('fy',.5)}"+(","+c["eq"] if c.get("eq") else "")+",pad=1080:1920:0:310:color=navy,format=yuv420p"
        sp.run([FF,"-nostdin","-v","error","-y","-ss",str(T0),"-t",f"{d:.3f}","-i",src,"-vf",vf,"-an","-c:v","libx264","-preset","veryfast","-crf","14","-threads",os.environ.get("RENDERQ_CORES","2"),f],check=True)
        m=T.measure(T.Film(FF,f),(0,d),RECT.get(c["id"]),75,everyone=True); out.append(f"{v} {m['median']/cam:.2f} (peak {(m['peak'] or 0)/cam:.2f})" if m["rect"] else f"{v} no face")
    print(S,c["id"],"".join(i[2:4]),[x for x in i if 'fps' in x],"rect",m["rect"],"|","  ".join(out),flush=True)

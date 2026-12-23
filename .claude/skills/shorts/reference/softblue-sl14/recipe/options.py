"""Round 1 options. options.py voice | colour : three level-matched voice takes of one passage, three looks on the same frames (Short B, o14.6 to o24.6)"""
import sys,os,subprocess,re,json; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import lib; FF=lib.FF; W="/Volumes/SSK SSD/_edit_work/SL-14/round1"; O=W+"/review/options"; os.makedirs(O,exist_ok=True)
A,D=579.74,12.0                      # master seconds: "In my experience, most guys I've worked with ..."
def lufs(p):
    r=subprocess.run([FF,"-nostdin","-i",p,"-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS",r)[-1]), float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS",r)[-1])
V=dict(V1="anull",V2="lowshelf=f=170:g=3.0:t=q:w=0.7,equalizer=f=320:t=q:w=1.0:g=-1",V3="equalizer=f=280:t=q:w=1.0:g=-2.0,equalizer=f=3200:t=q:w=0.9:g=2.5")
C=dict(C1="null",C2="eq=gamma=1.28:contrast=1.03:saturation=1.08",C3="colorbalance=rm=-0.05:bm=0.05:rh=-0.02:bh=0.02,eq=gamma=1.04:saturation=0.97")
if sys.argv[1]=="voice":
    ref=None; rep={}
    for k,f in V.items():
        t=f"{O}/{k}.wav"; subprocess.run([FF,"-nostdin","-v","error","-y","-ss",str(A),"-t",str(D),"-i",W+"/master_audio.wav","-af",f+f",aformat=sample_fmts=fltp",'-c:a','pcm_f32le',t],check=True)
        l,_=lufs(t); ref=ref if ref is not None else l
        out=f"{O}/{k}.m4a"; subprocess.run([FF,"-nostdin","-v","error","-y","-i",t,"-af",f"volume={ref-l:.2f}dB,alimiter=limit=0.89:level=0" if k!="V1" else "anull","-c:a","aac_at","-b:a","256k",out],check=True)
        rep[k]=lufs(out); os.remove(t)
    print(rep); json.dump(rep,open(O+"/voice.json","w"))
else:
    k=sys.argv[2]; f=C[k]
    vf=f"crop=724:1080:640:0,scale=in_color_matrix=bt709:in_range=tv,format=gbrp,{f},scale=720:1074:flags=lanczos:out_color_matrix=bt709:out_range=tv,format=yuv420p"
    subprocess.run([FF,"-nostdin","-v","error","-y","-ss",str(A),"-t",str(D),"-i",lib.MASTER,"-vf",vf,"-c:v","libx264","-crf","17","-preset","fast","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-c:a","aac_at","-b:a","192k","-movflags","+faststart",f"{O}/{k}.mp4"],check=True)
    for n,t in (("a",2.0),("b",9.0)):
        subprocess.run([FF,"-nostdin","-v","error","-y","-ss",str(t),"-i",f"{O}/{k}.mp4","-frames:v","1","-q:v","2",f"{O}/{k}_{n}.jpg"],check=True)
    print(k,"ok")

import sys,os,subprocess as sp; sys.path.insert(0,"recipe"); import plans as P
W="/Volumes/SSK SSD/_edit_work/SL-14/round1/"
for S in "ABC":
    for c in P.COVERS[S]:
        if not c.get("ai") or c["id"]=="sofa": continue
        n=os.path.basename(c.get("lib",c["src"])); o=W+"clips/ai_clean/"+n
        if os.path.exists(o) and os.path.getsize(o)>1e5: print("have",n); continue
        d=c["t"]+float(c["b"][1:])-float(c["a"][1:])+.4; t=W+"clips/ai_clean/tmp_"+n
        r=sp.run([W+"rq.sh","python3",W+"recipe/steady.py",W+"clips/ai/"+n,t,"0",f"{d:.2f}","0.5","2"],capture_output=True,text=True); 
        if r.returncode: print("FAILED",n,r.stderr[-300:]); continue
        os.rename(t,o); print(c["id"],r.stdout.strip().splitlines()[-1],flush=True)
print("CLEAN DONE")

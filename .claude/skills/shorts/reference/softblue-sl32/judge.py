"""Independent watch-pass judge: Gemini 4 Neon High through the official CLI, two fresh batches per Short, every image needs an entry. judge.py S"""
import json,os,sys,shutil,subprocess as sp,time; from pathlib import Path
SH=Path("/Users/danrrose/Projects/Claude/Projects/Abs By AI/.claude/skills/_shared"); sys.path.insert(0,str(SH/"xreview")); os.environ.setdefault("XREVIEW_WAIT_FOR_CLI","5000")
import xreview as X
S=sys.argv[1]; G=Path(f"/Volumes/SSK SSD/_edit_work/SL-32/round1/build/{S}/gate"); W=G/"watch"; J=G/"judge"; shutil.rmtree(J,ignore_errors=True); J.mkdir()
log=json.load(open(G/"logs/watch_pass.json")); P=json.load(open(G/"plan.json"))
slim={k:P[k] for k in ("target_seconds","joins","covered","punch","graphics","ai_inserts","graphic_regions") if k in P}
im=sorted(p for d in ("sheets","strips") for p in (W/d).glob("[!.]*.jpg")); st=[p for p in im if p.name.startswith("strip")]; half=len(st)//2
b={"a":[p for p in im if p.name.startswith("sheet")]+[p for p in im if not p.name.startswith("sheet") and int(p.name.split("_")[1])<half],"b":[p for p in im if not p.name.startswith("sheet") and int(p.name.split("_")[1])>=half]}
schema=dict(type="object",required=["entries","summary"],properties=dict(summary=dict(type="string"),entries=dict(type="array",items=dict(type="object",required=["image","verdict","item","t","note"],properties=dict(image=dict(type="string"),verdict=dict(type="string",enum=["clean","defect","expected"]),item=dict(type="string"),t=dict(type="number"),note=dict(type="string"))))))
schema["properties"]["entries"]["items"]["properties"]["verdict"]["enum"]=["clean","defect","expected"]
# full-size evidence beside the small sheets: every bar with the captions under it, and the head room of every shot (judge misread small tiles twice, 21:02 and 21:50)
sys.path.insert(0,"/Volumes/SSK SSD/_edit_work/SL-32/round1/recipe"); import deliver as Dv, batch as Bt
from PIL import Image, ImageDraw
def grab(t,box):
    r_=sp.run([Bt.lib.FF,"-nostdin","-v","error","-ss",f"{t:.3f}","-i",Dv.dname(S),"-frames:v","1","-vf",f"crop={box[2]}:{box[3]}:{box[0]}:{box[1]}","-f","image2pipe","-c:v","png","-"],capture_output=True); import io; im_=Image.open(io.BytesIO(r_.stdout)).convert("RGB"); ImageDraw.Draw(im_).text((8,8),f"{t:.2f} s",fill=(255,255,0),font=Bt.B.font(34)); return im_
sh_=json.load(open(G.parent/"shots.json")); man_=json.load(open(G.parent/"hf/manifest.json")); ev=[]
for m in man_:
    for q in (.35,.75): ev.append(("bar",grab(m["a"]+q*(m["b"]-m["a"]),(0,1000,1080,660))))
for h in sh_:
    for q in (.2,.8): ev.append(("head",grab((h["f0"]+q*(h["f1"]-h["f0"]))/Bt.FPS,(0,200,1080,660))))
DET=[]
for n in range(0,len(ev),4):
    sheet=Image.new("RGB",(2170,1330)); [sheet.paste(e[1],((i%2)*1090,(i//2)*670)) for i,e in enumerate(ev[n:n+4])]; q=J/f"detail_{n//4:02d}.jpg"; sheet.save(q,quality=90); DET.append(q)
ent=[]; summ=[]
for k,ims in b.items():
    f=J/k; f.mkdir(); [shutil.copyfile(p,f/p.name) for p in ims]; [shutil.copyfile(p,f/p.name) for p in DET]; shutil.copyfile(W/"CHECKLIST.md",f/"CHECKLIST.md"); json.dump(slim,open(f/"plan.json","w")); sc=J/f"{k}.schema.json"; sc.write_text(json.dumps(schema)); names=[p.name for p in ims]
    pr=f"""You are the independent frame judge for a finished {P['target_seconds']:.0f} second 9:16 organic Short cut from a longer finished film. You did not make it. Be skeptical and report only what you actually see. Read CHECKLIST.md in {f} and score against it. Open and look at EVERY image listed below, one at a time, at full size, and give each at least one entry, using its exact file name. An image you did not open cannot be clean. Ignore files starting with "._".
A strip shows five CONSECUTIVE frames at -2/-1/0/+1/+2 around a boundary; the pair image beside it shows frames -1 and 0 larger. A jump cut shows only there: same framing both sides while the subject jumps. Sheets are for framing, captions, cards, labels and junk. plan.json lists the declared cuts, graphics and full-screen covers; use verdict "expected" for a change it declares and say which. The presenter was filmed shirtless beside a real swimming pool; he alternates with real exercise clips of himself, stock clips and AI scenes. Full-screen AI scenes with people carry a small gray line at the bottom centre. Some exercise clips sit as a card over a blue field on purpose, so the whole movement stays visible. The approved layout puts each key-point bar over the lower chest or upper abs, directly above the captions; that position alone is not a defect, but a bar over his face, touching a caption, or cut off is.
Contact sheet tiles are small. The detail_*.jpg files are full-size crops, each stamped with its time: every key-point bar with the captions under it, and the top of every shot against the title band. Before calling an overlap or cut-off hair from a small tile, check the nearest detail crop, and report what the full-size picture shows. Detail files need no entry of their own; report a defect seen there on the sheet that covers its time.
For a defect, item is the checklist key, t is seconds in the film, and note says exactly what is wrong and where. For clean or expected, item is an empty string. Do not edit or create files, run commands, play sound or browse. Images: {json.dumps(names)}"""
    for att in range(2):
        with X.available_google_slot():
            r=sp.run(["agy","--model",X.MODELS["neon"],"--disable-slash-commands","--output-format","json","--json-schema",str(sc),"--print-timeout","15m","--add-dir",str(f),"-p",pr],cwd=f,capture_output=True,text=True,stdin=sp.DEVNULL)
        (J/f"{k}.raw.json").write_text(r.stdout+"\n"+r.stderr[-3000:])
        try:
            e=json.loads(r.stdout); t=e["response"]; import re; t=t if isinstance(t,dict) else json.loads(re.sub(r"^\s*```(?:json)?\s*|\s*```\s*$","",t)); miss=set(names)-{x["image"] for x in t["entries"]}; assert e.get("status")=="SUCCESS" and not miss,("missing",miss); break
        except Exception as x: print(S,k,"attempt",att,"failed",repr(x)[:300],r.stderr[-300:],flush=True); t=None
    if not t: sys.exit(f"{S} JUDGE INCOMPLETE")
    ent+=[x for x in t["entries"] if x["image"] in names]; summ.append(t["summary"])
json.dump(dict(entries=ent,summary=summ),open(G/"findings.json","w"),indent=1)
c={v:sum(x["verdict"]==v for x in ent) for v in ("clean","expected","defect")}; print(S,c); [print(S,"DEFECT",x["t"],x["item"],x["image"],x["note"]) for x in ent if x["verdict"]=="defect"]
r=sp.run(["python3",str(SH/"deliver/watch.py"),"--judge",str(G/"logs/watch_pass.json"),"--findings",str(G/"findings.json"),"--by","Gemini 4 Neon High, two fresh independent batches"],capture_output=True,text=True); print((r.stdout+r.stderr)[-500:]); print(S,"JUDGE DONE")

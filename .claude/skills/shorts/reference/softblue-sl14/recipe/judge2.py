"""Independent watch-pass judge: Gemini 4 Neon High through the official CLI, two fresh batches per Short, every image needs an entry. judge.py S"""
import json,os,sys,shutil,subprocess as sp,time; from pathlib import Path
SH=Path("/Users/danrrose/Projects/Claude/Projects/Abs By AI/.claude/skills/_shared"); sys.path.insert(0,str(SH/"xreview")); os.environ.setdefault("XREVIEW_WAIT_FOR_CLI","5000")
import xreview as X
S=sys.argv[1]; ONLY=sys.argv[2] if len(sys.argv)>2 else ""; FACTS=open(f"/Volumes/SSK SSD/_edit_work/SL-14/round1/build/{S}/gate/facts.txt").read() if ONLY else ""; G=Path(f"/Volumes/SSK SSD/_edit_work/SL-14/round1/build/{S}/gate"); W=G/"watch"; J=G/"judge"; shutil.rmtree(J,ignore_errors=True); J.mkdir()
log=json.load(open(G/"logs/watch_pass.json")); P=json.load(open(G/"plan.json"))
slim={k:P[k] for k in ("target_seconds","joins","covered","punch","graphics","ai_inserts","graphic_regions") if k in P}
im=sorted(p for d in ("sheets","strips") for p in (W/d).glob("[!.]*.jpg")); st=[p for p in im if p.name.startswith("strip")]; half=len(st)//2
b={"a":[p for p in im if p.name.startswith("sheet")]+[p for p in im if not p.name.startswith("sheet") and int(p.name.split("_")[1])<half],"b":[p for p in im if not p.name.startswith("sheet") and int(p.name.split("_")[1])>=half]}
schema=dict(type="object",required=["entries","summary"],properties=dict(summary=dict(type="string"),entries=dict(type="array",items=dict(type="object",required=["image","verdict","item","t","note"],properties=dict(image=dict(type="string"),verdict=dict(type="string",enum=["clean","defect","expected"]),item=dict(type="string"),t=dict(type="number"),note=dict(type="string"))))))
schema["properties"]["entries"]["items"]["properties"]["verdict"]["enum"]=["clean","defect","expected"]
ent=[]; summ=[]
if ONLY:
    old=json.load(open(G/"findings_first_judge.json")); keep={p.name for k in b if k!=ONLY for p in b[k]}; ent=[x for x in old["entries"] if x["image"] in keep]; b={ONLY:b[ONLY]}
for k,ims in b.items():
    f=J/k; f.mkdir(); [shutil.copyfile(p,f/p.name) for p in ims]; shutil.copyfile(W/"CHECKLIST.md",f/"CHECKLIST.md"); json.dump(slim,open(f/"plan.json","w")); sc=J/f"{k}.schema.json"; sc.write_text(json.dumps(schema)); names=[p.name for p in ims]
    pr=f"""You are the independent frame judge for a finished {P['target_seconds']:.0f} second 9:16 organic Short cut from a longer finished film. You did not make it. Be skeptical and report only what you actually see. Read CHECKLIST.md in {f} and score against it. Open and look at EVERY image listed below, one at a time, at full size, and give each at least one entry, using its exact file name. An image you did not open cannot be clean. Ignore files starting with "._".
A strip shows five CONSECUTIVE frames at -2/-1/0/+1/+2 around a boundary; the pair image beside it shows frames -1 and 0 larger. A jump cut shows only there: same framing both sides while the subject jumps. Sheets are for framing, captions, cards, labels and junk. plan.json lists the declared cuts, graphics and full-screen covers; use verdict "expected" for a change it declares and say which. The presenter was filmed in a real kitchen; he alternates with real exercise clips, stock clips and AI scenes. AI scenes with people carry a small gray line at the bottom centre. Two short clips sit as a card over a blue field on purpose.
For a defect, item is the checklist key, t is seconds in the film, and note says exactly what is wrong and where. For clean or expected, item is an empty string. Do not edit or create files, run commands, play sound or browse. {FACTS} Images: {json.dumps(names)}"""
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
r=sp.run(["python3",str(SH/"deliver/watch.py"),"--judge",str(G/"logs/watch_pass.json"),"--findings",str(G/"findings.json"),"--by","Gemini 4 Neon High, two fresh independent batches"+(f"; batch {ONLY} re-judged fresh after a finding was refuted by measurement, first report kept in findings_first_judge.json" if ONLY else "")],capture_output=True,text=True); print((r.stdout+r.stderr)[-500:]); print(S,"JUDGE DONE")

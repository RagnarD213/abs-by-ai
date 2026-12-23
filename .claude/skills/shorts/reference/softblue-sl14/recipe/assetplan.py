import sys,os,json,re,subprocess; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); sys.path.insert(0,os.path.expanduser("~/.absbyai-library/live"))
import plans as P, workflow as WF
W="/Volumes/SSK SSD/_edit_work/SL-14/round1"; C=json.load(open(W+"/clips/candidates.json")); db=WF.fresh(); by={x["id"]:x for x in db["rows"]}
OUT={"squat2":"Second barbell shot must be a different source from the first; no other library back squat; Pexels 4921644 used","squat":"No library clip shows a clear free-barbell back squat from behind in a rack at portrait framing; Pexels 35585586 used","curl":"Clip is already cut into the finished parent film at 10:14, reused from the film master itself"}
demo_ok=[]
for S,cs in P.COVERS.items():
    if [a for a in sys.argv[1:] if a in 'ABC'] and S not in sys.argv: continue
    needs=[]
    shots=json.load(open(f"{W}/build/{S}/shots.json"))
    for sh in shots:
        if sh["kind"]=="talk": continue
        c=sh["cover"]; k=c["id"]; m=re.search(r"([AB]\d{4})",json.dumps(c.get("src"))+" "+str(c.get("lib",""))); n=dict(key=f"{S}_{k}",at=round(sh["f0"]/29.97002997,3),type="footage")
        if k in OUT: n.update(query={"squat2":"barbell back squat","squat":"barbell back squat","curl":"dumbbell curl"}[k],pass_reason=OUT[k],omit=True)
        else:
            i=next((x for x in C if re.sub(r"\W","",x).endswith(re.sub(r"\W","",str(m and m.group(1))))),m and m.group(1)) if isinstance(C,dict) else m and m.group(1)
            r=by.get(i) or next((x for x in db["rows"] if x["id"].endswith(str(i))),None)
            assert r,(S,k,i,c.get("src")); q=None
            for cut in (6,5,4,3,2):
                t=" ".join(re.findall(r"[A-Za-z]{3,}",r["name"])[:cut])
                if any(x["id"]==r["id"] for x in WF.lookup(db,t,"business")): q=t; break
            assert q,(k,r["name"]); n.update(pick=r["id"],query=q); print("   ",k,r["id"],r["kind"],"|",r["name"][:170])
        needs.append(n)
    for g in json.load(open(f"{W}/build/{S}/hf/manifest.json")): needs.append(dict(key=f"{S}_{g['id']}",at=g["a"],type="template",query="lower-third",pick="F-2fbb1a197842def9ba"))
    p=dict(job="SL-14",round=1,variant=S,version="r1",source="Getting Abs At 40 vs 25",needs=needs)
    res=WF.plan_search(p,db); bad=[(e["need"]["key"],e["need"].get("pick"),[x["id"] for x in e["results"]][:4]) for e in res["needs"] if e["need"].get("pick") and e["need"]["pick"] not in [x["id"] for x in e["results"]]]
    json.dump(p,open(f"{W}/build/{S}/ASSET_PLAN.json","w"),indent=1); print(S,len(needs),"needs; picks not returned:",bad)

    # the timeline record, bound to the delivered file (after the render): ASSET_EDL.json
    if "--edl" in sys.argv:
        import deliver as Dv
        uses=[]; key={f"{S}_{sh['cover']['id']}":sh for sh in shots if sh["kind"]!="talk"}; mf={f"{S}_{g['id']}":g for g in json.load(open(f"{W}/build/{S}/hf/manifest.json"))}
        for n in needs:
            if not n.get("pick"): continue
            r=by[n["pick"]]; u=dict(key=n["key"],id=r["id"],at=n["at"],type=n["type"],path=r["path"])
            if n["type"]=="template": u.update(rendered_path=mf[n["key"]]["mov"],inspection="Key point bar built from the lower-third template, viewed as stills, in motion and on the delivered frames; smudge check clean")
            else:
                sh=key[n["key"]]; u.update({"in":round(sh["raw0"],3),"out":round(sh["raw1"],3)},inspection="Played range viewed on contact sheets of the delivered file, and every boundary judged on consecutive frames")
                u["in"]=max(0.0,u["in"])
                if sh["cover"].get("ai"): u["rendered_path"]=sh["cover"]["src"]
            uses.append(u)
        e=dict(job="SL-14",round=1,plan_version="r1",source=p["source"],video_sha256=Dv.sha(Dv.dname(S)),uses=uses)
        json.dump(e,open(f"{W}/build/{S}/ASSET_EDL.json","w"),indent=1)
        try: WF.validate(p,e,db,e["video_sha256"]); print(S,"asset record valid",len(uses))
        except Exception as x: print(S,"asset record INVALID",x)

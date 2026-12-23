"""no caption runs across a sentence end, no bar starts or ends on the wrong side of a picture cut. exit 1 on any."""
import json,re,sys
bad=0
for S in sys.argv[1:] or "ABC":
    d=f"/Volumes/SSK SSD/_edit_work/SL-32/round1/build/{S}/"; cu=json.load(open(d+"cues.json")); sh=json.load(open(d+"shots.json")); F=30000/1001
    x=[(round(c["a"],2),c["text"]) for c in cu if re.search(r"[.!?] +\S",c["text"])]
    y=[(m["id"],m["a"],round(s["f0"]/F,3)) for m in json.load(open(d+"hf/manifest.json")) for s in sh if m["a"]-0.001<s["f0"]/F<m["a"]+0.35 or m["b"]-0.35<s["f0"]/F<m["b"]-0.001]
    short=[(round(c["a"],2),c["text"],round(c["b"]-c["a"],2)) for c in cu if c["b"]-c["a"]<0.33]
    print(S,len(cu),"cues; across a sentence:",x,"; bars over a cut:",y,"; under 0.35 s:",short); bad|=bool(x or y or short)
sys.exit(bad)

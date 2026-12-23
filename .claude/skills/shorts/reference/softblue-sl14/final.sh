#!/bin/zsh
# after a clean judge: rebind the plan, then the full delivery gate with its stamp. final.sh S
cd "/Volumes/SSK SSD/_edit_work/SL-14/round1"; S=$1; export GATE_GROUP=SL-14; SH="/Users/danrrose/Projects/Claude/Projects/Abs By AI/.claude/skills/_shared"
python3 - $S <<'P' || exit 1
import json,sys
S=sys.argv[1]; d=json.load(open(f"build/{S}/gate/logs/watch_pass.json")); print(S,d.get("judged_by"),"open",d.get("open_defects")); sys.exit(0 if d.get("judged_by") and d.get("open_defects")==0 else 1)
P
V=$(python3 -c "import sys;sys.path.insert(0,'recipe');import deliver as D;print(D.dname('$S'))")
U=70 ./rq.sh python3 recipe/deliver.py plan $S || exit 1
python3 recipe/assetplan.py $S --edl | grep "asset record\|rror" ; python3 "$SH/deliver/gate.py" "$V" --format short --plan build/$S/gate/plan.json > build/final$S.log 2>&1; grep "FAIL\|PASS  *(\|GATE\|passed" build/final$S.log | cut -c1-400

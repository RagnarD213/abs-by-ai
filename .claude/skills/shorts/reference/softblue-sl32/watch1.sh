#!/bin/zsh
# watch.py on the exact delivered file, then the independent frame judge. watch1.sh S. Queues itself (no bounded wrapper: it cannot be split).
cd "/Volumes/SSK SSD/_edit_work/SL-32/round1"; S=$1; SH="/Users/danrrose/Projects/Claude/Projects/Abs By AI/.claude/skills/_shared"; G="build/$S/gate"; mkdir -p $G/logs $G/watch
export GATE_GROUP=SL-32; V=$(python3 -c "import sys;sys.path.insert(0,'recipe');import deliver as D;print(D.dname('$S'))")
python3 "$SH/deliver/watch.py" "$V" --plan $G/plan.json --out $G/watch --log $G/logs/watch_pass.json 2>&1 | grep -v "waiting for\|slot granted" | tail -25; echo "$S WATCH DONE"

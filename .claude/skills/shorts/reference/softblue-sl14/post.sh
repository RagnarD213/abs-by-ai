#!/bin/zsh
# after a render: deliver copy + audio gate + transcript + plan, then the watch pass on the exact file
cd "/Volumes/SSK SSD/_edit_work/SL-14/round1"; S=$1; LOG=$2
until grep -q "$S RENDERED\|FAILED" "$LOG"; do sleep 3; done
grep -q FAILED "$LOG" && { echo "$S render failed"; exit 1; }
U=70 ./rq.sh python3 recipe/deliver.py copy $S || { echo "$S COPY FAILED"; exit 1; }
V=$(python3 -c "import sys;sys.path.insert(0,'recipe');import deliver as D;print(D.dname('$S'))")
SH="/Users/danrrose/Projects/Claude/Projects/Abs By AI/.claude/skills/_shared"; G="build/$S/gate"; mkdir -p $G/logs $G/watch
export GATE_GROUP=SL-14
python3 "$SH/deliver/watch.py" "$V" --plan $G/plan.json --out $G/watch --log $G/logs/watch_pass.json || echo "$S watch exit $?"
echo "$S POST DONE"

#!/bin/zsh
# all.sh S N: rebuild one Short, scan it, early gate and judge side by side, then the stamped gate
cd "/Volumes/SSK SSD/_edit_work/SL-14/round1"; S=$1; N=$2; k=$(date +%H%M)
mkdir -p build/old_watch; mv build/$S/gate/watch build/old_watch/${S}${k}_watch; rm -rf build/$S/gate/judge; mv build/$S/gate/logs/watch_pass.json build/old_watch/${S}${k}_wp.json; rm -f build/post$S.log build/judge$S.log
./fix_AC.sh $S $N > build/fix$S.log 2>&1; ./post.sh $S build/fix$S.log > build/post$S.log 2>&1
[ -f build/$S/gate/logs/watch_pass.json ] || { tail -3 build/fix$S.log build/post$S.log; exit 1; }
python3 recipe/assetplan.py --edl $S 2>&1 | tail -1
V=$(python3 -c "import sys;sys.path.insert(0,'recipe');import deliver as D;print(D.dname('$S'))")
( GATE_GROUP=SL-14 python3 "/Users/danrrose/Projects/Claude/Projects/Abs By AI/.claude/skills/_shared/deliver/gate.py" "$V" --format short --plan build/$S/gate/plan.json --no-stamp --json build/$S/gate/early.json > build/early$S.log 2>&1; grep "FAIL\|passed" build/early$S.log | cut -c1-300 ) &
python3 recipe/judge.py $S > build/judge$S.log 2>&1; grep "judged by\|DEFECT" build/judge$S.log | cut -c1-500; wait; ./final.sh $S

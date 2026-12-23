#!/bin/zsh
# independent review of one exact file. xr.sh S
cd "/Users/danrrose/Projects/Claude/Projects/Abs By AI"; S=$1; W="/Volumes/SSK SSD/_edit_work/SL-14/round1"; export EDIT_REVIEW_JOB=SL-14 XREVIEW_WAIT_FOR_CLI=5000 XREVIEW_TMP=$HOME/.cache/absbyai/xreview-tmp
V="$W/$(cd $W; python3 -c "import sys,os;sys.path.insert(0,'recipe');import deliver as D,plans as P;print(os.path.relpath(D.dname('$S'),'$W'))")"; H=$(shasum -a 256 "$V" | cut -c1-64)
T=$(cd $W; python3 -c "import sys;sys.path.insert(0,'recipe');import plans as P;print(' '.join(P.TITLE['$S'][1]))")
python3 .claude/skills/_shared/xreview/xreview.py run "$W/build/$S" --round 1 --video "$V" --editor opus --brief "$W/ROUND-1-PLAN.md" --sha256 $H --title "$T"; echo "XREVIEW $S exit $?"

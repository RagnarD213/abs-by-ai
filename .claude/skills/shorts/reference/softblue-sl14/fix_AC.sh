#!/bin/zsh
# end of A moved to the last word, C caption "at least do": rebuild, smudge, render, post
cd "/Volumes/SSK SSD/_edit_work/SL-14/round1"; S=$1; N=$2
[ $S = A ] && { ./rq.sh python3 recipe/batch.py audio A || { echo "A audio FAILED"; exit 1; }; }
for st in words plan track cues gfx; do ./rq.sh python3 recipe/batch.py $st $S || { echo "$S $st FAILED"; exit 1; }; done
./rq.sh python3 recipe/smudge_run.py $S; ./render.sh $S $N

#!/bin/zsh
# SL-32 driver. Every step is bounded and resumable, and runs ONLY while this job holds an edit slot:
# slot() is checked before each step. Exit 3 from acquire (slot gone, or its owner wants it back) = stop producing and wait in line.
ROOT="/Users/danrrose/Projects/Claude/Projects/Abs By AI"; EC="$ROOT/.claude/skills/_shared/editcap/editcap.py"; RQ="$ROOT/.claude/skills/_shared/renderq/renderq.py"
R="/Volumes/SSK SSD/_edit_work/SL-32/round1/recipe"; export PATH="$HOME/.local/node/bin:$HOME/.npm-global/bin:$PATH"
say(){ echo "$(date '+%H:%M:%S') $*"; }
slot(){ local out rc
  while true; do
    cd "$ROOT"; out=$(python3 "$EC" acquire SL-32 --title "First Time At The Gym Shorts" --type SFL 2>&1); rc=$?
    [ $rc -eq 0 ] && { cd "$R"; return 0; }
    if echo "$out" | grep -q "Resource temporarily unavailable"; then sleep 5; continue; fi
    [ $rc -ne 3 ] && { say "slot check exit $rc: $(echo $out | tail -1)"; exit $rc; }
    say "no slot: $(echo "$out" | tail -1 | cut -c1-160)"
    while true; do out=$(python3 "$EC" wait SL-32 --max-hours 24 2>&1); rc=$?
      [ $rc -eq 3 ] && echo "$out" | grep -q "Resource temporarily unavailable" && { sleep 15; continue; }; break; done
    [ $rc -ne 0 ] && { say "wait exit $rc: $(echo "$out" | tail -1)"; exit $rc; }
    say "slot granted"
  done; }
step(){ slot; say "step: $*"; python3 "$RQ" run --group SL-32 --unit-seconds 70 -- "$@" 2>&1 | grep -v "waiting for a\|slot granted\|deprecated\|forced_align"; return ${pipestatus[1]}; }
must(){ step "$@" || { say "FAILED: $*"; exit 1; }; }
source "$1"
say "DRIVE_DONE $1"

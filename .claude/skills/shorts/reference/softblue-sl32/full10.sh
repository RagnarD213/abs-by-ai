#!/bin/zsh
# A only (B a341b674 and C b9686f87 are final)
R1="/Volumes/SSK SSD/_edit_work/SL-32/round1"; cd "$R1"
zsh "$R1/drive.sh" "$R1/steps_rA.sh" || exit 1
[ -n "$(find build/A -maxdepth 1 -name 'firsttimegym*.mp4' ! -name '._*' -newer "$R1/full10.sh")" ] || { echo "NOT RENDERED"; exit 1; }
rm -rf build/A/gate/watch/strips build/A/gate/watch/sheets; zsh "$R1/watch1.sh" A
zsh "$R1/earlyA.sh" 2>&1 | grep -v "protobuf\|warnings.warn" & e=$!
zsh "$R1/judgeA.sh" 2>&1 | grep -v "protobuf\|warnings.warn"; wait $e
rm -f build/finalA.log; zsh final.sh A; shasum -a 256 deliver/*.mp4
grep -q "DELIVERY GATE PASS" build/finalA.log || { echo FULL10_GATE_NOT_CLEAN; exit 0; }
for S in A; do zsh xr.sh $S > build/xr$S.log 2>&1; tail -4 build/xr$S.log; done; echo FULL10_DONE

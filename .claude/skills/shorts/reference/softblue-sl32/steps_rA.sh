lane(){ local S=$1 n k; n=$(cd "$R"; python3 -c "import batch;print(batch.nparts('$S'))"); for k in $(seq 0 $((n-1))); do step python3 batch.py part $S $k || { say "FAILED part $S $k"; return 1; }; done; step python3 batch.py join $S || return 1; say "RENDERED $S"; }
lane A & pb=$!; 
f=0; wait $pb || f=1;  [ $f -eq 0 ] || exit 1
chk(){ local S=$1; step python3 smudge_run.py $S || say "SMUDGE exit nonzero $S"; step python3 haircheck_v.py $S | tail -14; step python3 deliver.py copy $S || { say "COPY FAILED $S"; return 1; }; say "CHECKED $S"; }
chk A & b=$!; wait $b;

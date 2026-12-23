#!/bin/zsh
set -e
cd '/Users/danielrose/Projects/Claude/Projects/Abs By AI'
W=/Volumes/Extreme/_edit_work/DS-47/round2
python3 "$W/recipe/check_opening.py"
python3 .claude/skills/_shared/deliver/watch.py "$W/review/media/DS-47 R2 - opening checked.mp4" --plan "$W/opening-qc-plan.json" --out "$W/evidence/watch" --log "$W/evidence/watch_pass.json" --clips
python3 - "$W" <<'PY'
from pathlib import Path
import wave,json,sys
w=Path(sys.argv[1]);p=w.parent/'round1';maps=json.loads((w/'records/audio-cut-map.json').read_text())
with wave.open(str(p/'audio/cut-raw.wav'),'rb') as a:
 params=a.getparams();sr=a.getframerate();chunks=[]
 for m in maps:
  lo,hi=round(m['oldStart']*sr),round(m['oldEnd']*sr);a.setpos(lo);chunks.append(a.readframes(hi-lo))
 width=params.sampwidth*params.nchannels;raw=b''.join(chunks)[:round(928*1001/30000*sr)*width]
with wave.open(str(w/'cache/raw-opening.wav'),'wb') as b:b.setparams(params);b.writeframes(raw)
PY
python3 "$W/recipe/audio-check.py"

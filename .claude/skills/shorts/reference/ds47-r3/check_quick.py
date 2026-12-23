from pathlib import Path
import os,sys,subprocess
R=Path('/Users/danielrose/Projects/Claude/Projects/Abs By AI');W=Path(__file__).resolve().parents[1];os.environ['GATE_GROUP']='DS-47';sys.path.insert(0,str(R/'.claude/skills/_shared/renderq'));import renderq
# Each exact file is10.01s; per-frame decode/framing checks on <=20s inputs use shared quick lane.
with renderq.slot('DS47 five ten-second candidate checks',pool='quick',drives=[str(W)]):
 subprocess.run([sys.executable,str(W/'recipe/check_options.py')],check=True)

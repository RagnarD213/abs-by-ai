from pathlib import Path
import sys,subprocess,os
R=Path('/Users/danielrose/Projects/Claude/Projects/Abs By AI');W=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'.claude/skills/_shared/renderq'));import renderq
os.environ['RENDERQ_GROUP']='DS-47'
# These are6.54-second HyperFrames graphics, which the shared HF runbook assigns to the quick lane.
with renderq.slot('DS47 six-second photo-graphic preflight',pool='quick'):
 subprocess.run([sys.executable,str(W/'recipe/photo_options.py'),'--prepare'],check=True)

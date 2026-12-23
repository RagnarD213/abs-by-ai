from pathlib import Path
import os,sys,subprocess
R=Path('/Users/danielrose/Projects/Claude/Projects/Abs By AI');W=Path(__file__).resolve().parents[1];os.environ['GATE_GROUP']='DS-47';sys.path.insert(0,str(R/'.claude/skills/_shared/renderq'));import renderq
# Each exact-media check operates on a10-second input. Whole script has one allowance.
with renderq.slot('DS47 R4 ten-second preview exact checks',pool='quick',drives=[str(W)]):
 subprocess.run([sys.executable,str(W/'recipe/check_intro.py')],check=True)
 subprocess.run([sys.executable,str(R/'.claude/skills/_shared/deliver/watch.py'),str(W/'review/media/V-Taper Exercises SFC R4 - revised intro.mp4'),'--plan',str(W/'intro-qc-plan.json'),'--out',str(W/'evidence/watch'),'--log',str(W/'evidence/watch.json'),'--clips'],check=True)
print('PREVIEW_QA_READY',flush=True)

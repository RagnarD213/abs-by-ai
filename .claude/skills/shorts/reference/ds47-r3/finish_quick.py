from pathlib import Path
import os,sys,subprocess
R=Path('/Users/danielrose/Projects/Claude/Projects/Abs By AI');W=Path(__file__).resolve().parents[1];os.environ['RENDERQ_GROUP']='DS-47';sys.path.insert(0,str(R/'.claude/skills/_shared/renderq'));import renderq
# All inputs used are <=10.01s. Follow-through decodes only104frames from base.
with renderq.slot('DS47 ten-second narrated photo comparisons',pool='quick',drives=[str(W)]):
 subprocess.run([sys.executable,str(W/'recipe/finish_options.py')],check=True)

from pathlib import Path
import json,sys,os,tempfile
R=Path('/Users/danielrose/Projects/Claude/Projects/Abs By AI');W=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'.claude/skills'))
from _shared.deliver.checks import captions as C
E=W/'evidence-v2';words=json.loads((W.parent/'round2/words-final.json').read_text());ass=W/'captions.ass';q=json.loads((W/'qc-plan-v2.json').read_text());rows=[];timing=[]
with tempfile.TemporaryDirectory(prefix='ds47-caption-proof-') as tmp:
 for line in ass.read_text().splitlines():
  if not line.startswith('Dialogue:'):continue
  p=line.split(',',9);a,b=C._secs(p[1]),C._secs(p[2]);ws=[w for w in words if abs(w['t0']-a)<.015]
  timing.append({'start':a,'end':b,'text':p[9],'source_first_word':ws[0]['w'] if ws else None,'start_delta_ms':None if not ws else round((a-ws[0]['t0'])*1000,3)})
  obstacle=None
  if a<196*1001/30000:obstacle=(1722,'Approved Photo D disclosure lower edge')
  elif 420*1001/30000<=a<660*1001/30000:obstacle=(1110,'Study fact text conservative lower edge from original config')
  elif 660*1001/30000<=a<900*1001/30000:obstacle=(1338,'Lateral demonstration plate lower edge from original metadata')
  if obstacle:
   box=C._ass_ink_bbox(str(ass),line,1080,1920,tmp);assert box is not None;gap=box[1]-obstacle[0]-1;assert gap>0,(a,box,obstacle)
   rows.append({'start':a,'text':p[9],'caption_ink_bbox':box,'obstacle_bottom':obstacle[0],'obstacle':obstacle[1],'visible_vertical_gap_px':gap})
assert all(x['start_delta_ms'] is not None and abs(x['start_delta_ms'])<=5.1 for x in timing),[x for x in timing if x['start_delta_ms'] is None]
data={'video_sha256':q['evidence_contract']['video_sha256'],'all_74_cue_starts_checked':len(timing),'maximum_ASS_quantization_error_ms':max(abs(x['start_delta_ms']) for x in timing),'timing_method':'Actual ASS events match the accurate R2 known-transcript source CTC; delivered AAC preservation and zero delay are proved separately. This does not replace or pass the legacy silence-based gate.','actual_graphic_clearance_checks':rows,'minimum_visible_gap_px':min(x['visible_vertical_gap_px'] for x in rows),'timing':timing,'disposition':'No actual graphic text/photo/disclosure overlaps in26 cue checks. The legacy alpha gate counts entire opaque blue fields as obstacles. Its reported clearance FAIL remains unchanged. Its6 silence-onset samples search backward into prior words, while actual cue starts match accurate speech map; no caption timing edit made.'}
(E/'caption-flag-disposition.json').write_text(json.dumps(data,indent=2));print('CAPTION_PROOF',len(rows),'graphicpairs','minimumgap',data['minimum_visible_gap_px'],'maxeventdelta',data['maximum_ASS_quantization_error_ms'])


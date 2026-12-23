from pathlib import Path
import subprocess,json,hashlib,os
R=Path('/Users/danielrose/Projects/Claude/Projects/Abs By AI');W=Path(__file__).resolve().parents[1];V=W/'review/media/V-Taper Exercises SFC R5 - full film v2.mp4'
os.environ['GATE_GROUP']='DS-47'
phone=W/'review/media/V-Taper Exercises SFC R5 - full film v2 - REVIEW 540p.mp4';F=R/'Media/video_edit/bin/ffmpeg'
subprocess.run([str(F),'-nostdin','-v','error','-i',str(phone),'-f','null','-'],check=True)
info=json.loads(subprocess.check_output([str(F.with_name('ffprobe')),'-v','error','-show_streams','-of','json',str(phone)]));v=next(x for x in info['streams'] if x['codec_type']=='video');assert(v['width'],v['height'],v['nb_frames'])==(540,960,'1769')
def payload(f):return subprocess.check_output([str(F),'-v','error','-i',str(f),'-vn','-c:a','copy','-f','adts','-'])
assert payload(phone)==payload(V)
(W/'evidence-v2/phone-check.json').write_text(json.dumps({'video_sha256':hashlib.sha256(V.read_bytes()).hexdigest(),'phone_sha256':hashlib.sha256(phone.read_bytes()).hexdigest(),'dimensions':[540,960],'native_frames':1769,'complete_decode':True,'AAC_payload_identical_to_master':True},indent=2));print('PHONE_CHECKED',flush=True)

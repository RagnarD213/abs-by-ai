from pathlib import Path
import os,json,subprocess,sys,hashlib,numpy as np
R=Path('/Users/danielrose/Projects/Claude/Projects/Abs By AI');W=Path(__file__).resolve().parents[1];F=R/'Media/video_edit/bin/ffmpeg';os.environ['PATH']=str(F.parent)+':'+os.environ['PATH'];sys.path.insert(0,str(R/'.claude/skills/_shared/hyperframes'));import composite as C
fps=30000/1001;D=196/fps;N=300;CD=N/fps;Q=W/'cache';Q.mkdir(exist_ok=True)
def ff(a):subprocess.run([str(F),'-nostdin','-v','error','-y']+list(map(str,a)),check=True)
# Approved caption wording/timing; the diagram's captions sit below the photo/disclosure.
s=(W.parent/'round2/captions.ass').read_text();head,events=s.split('[Events]');introstyle=next(x for x in head.splitlines() if x.startswith('Style: Default')).replace('Style: Default','Style: Intro').replace(',70,70,420,1',',70,70,120,1');head+=introstyle+'\n';keep=[]
for line in events.splitlines():
 if not line.startswith('Dialogue:'):continue
 p=line.split(',',9);h,m,sec=p[1].split(':');a=int(h)*3600+int(m)*60+float(sec)
 if a<CD:
  if a<D:p[3]='Intro'
  keep.append(','.join(p))
ass=W/'intro-captions.ass';ass.write_text(head+'[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n'+'\n'.join(keep)+'\n')
# One verified presenter follow-through, independently prepared from the graded source base, not a flattened prior composite.
follow=Q/'follow-picture-v2.mp4'
if not follow.exists():
 enc=subprocess.Popen([str(F),'-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-framerate','30000/1001','-i','-','-frames:v','104','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','17','-preset','fast','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',str(follow)],stdin=subprocess.PIPE)
 title=C._Track(str(W.parent/'round1/hf/renders/T01.mov'),0,N,False,(1080,150))
 for j,im in enumerate(C.reader(str(W.parent/'round2/cache/base.mp4'),start=220,n=104,wh=(1080,1920))):
  im=im.copy();im[:130]=title.frame(196+j)[:130];enc.stdin.write(np.ascontiguousarray(im).tobytes())
 enc.stdin.close();assert enc.wait()==0
M=W/'review/media-v2';M.mkdir(exist_ok=True);records=[]
for p in json.loads((W/'records/photo-options.json').read_text()):
 k=p['id'];mov=W/'hf/renders'/('V03'+k+'.mov');part=Q/f'intro-{k}-picture.mp4';out=M/f'Intro-{k}.mp4'
 if not part.exists():ff(['-i',mov,'-an','-frames:v','196','-r','30000/1001','-vf','scale=in_color_matrix=bt601:in_range=tv:out_color_matrix=bt709:out_range=tv,format=yuv420p,setsar=1','-c:v','libx264','-crf','17','-preset','fast','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',part])
 for f in [part,follow]:
  d=json.loads(subprocess.check_output([str(F).replace('ffmpeg','ffprobe'),'-v','error','-select_streams','v:0','-show_entries','stream=width,height,pix_fmt,r_frame_rate','-of','json',str(f)]))['streams'][0];assert(d['width'],d['height'],d['pix_fmt'],d['r_frame_rate'])==(1080,1920,'yuv420p','30000/1001'),d
 con=Q/f'concat-{k}.txt';con.write_text(''.join("file '"+str(f)+"'\n" for f in [part,follow]));joined=Q/f'context-{k}-picture.mp4';ff(['-f','concat','-safe','0','-i',con,'-c','copy',joined])
 ff(['-i',joined,'-i',W.parent/'round2/cache/voice-A-cut.wav','-map','0:v:0','-map','1:a:0','-frames:v',N,'-t',CD,'-vf',f'ass={ass}','-c:v','libx264','-crf','17','-preset','fast','-c:a','aac','-b:a','256k','-ar','48000','-ac','2','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-movflags','+faststart',out])
 ff(['-i',out,'-vf','scale=540:960:in_color_matrix=bt709:out_color_matrix=bt709:in_range=tv:out_range=tv','-c:v','libx264','-crf','19','-preset','fast','-c:a','copy','-movflags','+faststart',M/f'Intro-{k} - REVIEW 540p.mp4'])
 ff(['-ss','4.9','-i',out,'-frames:v','1',M/f'Photo-{k}.jpg'])
 records.append(dict(id=k,video=str(out),sha256=hashlib.sha256(out.read_bytes()).hexdigest(),frames=N,duration=CD,introFrames=196,followingPresenterFrames=104,selected=False));print('INTRO_READY',k,flush=True)
(W/'records/intro-renders-v2.json').write_text(json.dumps(records,indent=2)+'\n')

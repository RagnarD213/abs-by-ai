from pathlib import Path
import os,json,subprocess
R=Path('/Users/danielrose/Projects/Claude/Projects/Abs By AI');W=Path(__file__).resolve().parents[1];P=W.parent/'round1';F=R/'Media/video_edit/bin/ffmpeg';V=W/'review/media';out=W/'cache/opening-picture-timed.mp4';dur=928*1001/30000
def ff(a):subprocess.run([str(F),'-nostdin','-v','error','-y']+list(map(str,a)),check=True)
import wave
with wave.open(str(P/'audio/voice-A.wav'),'rb') as a:
 params=a.getparams();sr=a.getframerate();maps=json.loads((W/'records/audio-cut-map.json').read_text());chunks=[]
 for m in maps:
  lo,hi=round(m['oldStart']*sr),round(m['oldEnd']*sr);a.setpos(lo);chunks.append(a.readframes(hi-lo))
with wave.open(str(W/'cache/voice-A-cut.wav'),'wb') as b:b.setparams(params);b.writeframes(b''.join(chunks))

# Only mux/encode approved audio. Do not apply another voice chain or loudness adjustment.
ff(['-i',out,'-i',W/'cache/voice-A-cut.wav','-map','0:v:0','-map','1:a:0','-t',dur,'-vf',f"ass={W/'captions.ass'}",'-c:v','libx264','-crf',17,'-preset','fast','-c:a','aac','-b:a','256k','-ar','48000','-ac','2','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-movflags','+faststart',V/'DS-47 R2 - opening checked.mp4'])
ff(['-i',V/'DS-47 R2 - opening checked.mp4','-vf','scale=540:960:in_color_matrix=bt709:out_color_matrix=bt709:in_range=tv:out_range=tv','-c:v','libx264','-crf',19,'-preset','fast','-c:a','copy','-movflags','+faststart',V/'DS-47 R2 - opening checked - REVIEW 540p.mp4'])
print('OPENING_READY',dur,flush=True)

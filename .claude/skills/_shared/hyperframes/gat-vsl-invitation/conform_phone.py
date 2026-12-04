"""Insert the original Rec.709 video into the phone aperture after HTML capture."""
import argparse
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw

def conform(ffmpeg, plate, vsl, first, count, output):
    # Device stays locked. The right/bottom subpixel fringe retains the original rounded browser edge.
    width, height = 438, 778
    with tempfile.TemporaryDirectory() as tmp:
        mask = Image.new("L", (width, height))
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, width-1, height-1), radius=12, fill=255)
        mask_path = Path(tmp) / "aperture.png"
        mask.save(mask_path)
        vf = (f"[1:v]trim=start_frame={first}:end_frame={first+count},setpts=PTS-STARTPTS,"
              f"scale={width}:{height}:flags=lanczos,setsar=1,format=yuv420p[picture];"
              "[2:v]format=gray[mask];[picture][mask]alphamerge[screen];"
              "[0:v][screen]overlay=x=1224:y=82:format=yuv420:shortest=1[out]")
        subprocess.run([str(x) for x in [ffmpeg,"-v","error","-y","-i",plate,"-threads","2","-i",vsl,
            "-framerate","30000/1001","-loop","1","-i",mask_path,"-filter_complex_threads","1","-filter_complex",vf,
            "-map","[out]","-an","-frames:v",count,"-r","30000/1001","-video_track_timescale","30000",
            "-c:v","libx264","-threads","2","-preset","fast","-crf","13","-pix_fmt","yuv420p",
            "-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709",output]], check=True)

if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("plate"); p.add_argument("vsl"); p.add_argument("output")
    p.add_argument("--ffmpeg",default="ffmpeg");p.add_argument("--first-frame",type=int,required=True)
    p.add_argument("--frames",type=int,required=True)
    a=p.parse_args()
    conform(a.ffmpeg,a.plate,a.vsl,a.first_frame,a.frames,a.output)

"""Build an offline landscape invitation from a section of the approved portrait VSL."""
import argparse
import json
import shutil
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parents[4]
FONTS = PROJECT / "Contest/claude/website-round1/assets/fonts"
FFMPEG = PROJECT / "Media/video_edit/bin/ffmpeg"
FPS = 30000 / 1001


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scene", type=Path)
    parser.add_argument("--vsl", type=Path, required=True)
    parser.add_argument("--first-frame", type=int, required=True)
    parser.add_argument("--frames", type=int, required=True)
    parser.add_argument("--gsap", type=Path, required=True, help="Local gsap.min.js from the house HyperFrames assets")
    parser.add_argument("--fonts", type=Path, default=FONTS, help="Folder containing the three template fonts")
    args = parser.parse_args()
    if args.first_frame < 0 or args.frames < 1:
        parser.error("Choose a nonnegative starting frame and a positive frame count.")
    out = args.scene.resolve()
    assets = out / "assets"
    assets.mkdir(parents=True, exist_ok=True)
    for name in ("InstrumentSerif.ttf", "InstrumentSerif-Italic.ttf", "Manrope.ttf"):
        shutil.copyfile(args.fonts / name, assets / name)
    shutil.copyfile(args.gsap, assets / "gsap.min.js")
    probe = FFMPEG.with_name("ffprobe")
    def stream(path):
        return json.loads(subprocess.check_output([probe, "-v", "error", "-select_streams", "v:0",
            "-show_entries", "stream=width,height,r_frame_rate,nb_frames", "-of", "json", path]))["streams"][0]
    source = stream(args.vsl)
    if source["width"] * 16 != source["height"] * 9 or source["r_frame_rate"] != "30000/1001":
        parser.error("Use the approved 9:16, 30000/1001 VSL master.")
    if args.first_frame + args.frames > int(source["nb_frames"]):
        parser.error("The selected VSL passage runs past the end of the master.")
    target = assets / "vsl.mp4"
    filt = f"trim=start_frame={args.first_frame}:end_frame={args.first_frame+args.frames},setpts=PTS-STARTPTS,scale=540:960"
    subprocess.run([FFMPEG, "-v", "error", "-y", "-i", args.vsl, "-an", "-vf", filt,
        "-frames:v", str(args.frames), "-c:v", "libx264", "-threads", "2", "-crf", "12", "-g", "1",
        "-movflags", "+faststart", target], check=True)
    if int(stream(target)["nb_frames"]) != args.frames:
        raise RuntimeError("The extracted VSL clip has the wrong frame count.")
    duration = args.frames / FPS
    page = (HERE / "invitation.html").read_text().replace('data-duration="9"', f'data-duration="{duration}"')
    page = page.replace("t:9,duration:9", f"t:{duration},duration:{duration}").replace("x:13,duration:9", f"x:13,duration:{duration}")
    (out / "index.html").write_text(page)
    (out / "source.json").write_text(json.dumps({"vsl": str(args.vsl.resolve()), "first_frame": args.first_frame,
        "frames": args.frames, "fps": "30000/1001"}, indent=2))


if __name__ == "__main__":
    main()

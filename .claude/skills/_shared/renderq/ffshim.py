"""Run ffmpeg through the same queue as the parent, including nested processes."""
import sys
import renderq

real, args = sys.argv[1], sys.argv[2:]
renderq.ffmpeg_main(real, args)

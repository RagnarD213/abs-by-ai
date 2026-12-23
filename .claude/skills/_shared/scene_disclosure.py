"""Joint Vigor fine print for qualifying realistic portrayals. See Docs/rules/video-editing.md."""
from pathlib import Path

TEXT = "Dramatization - AI-generated animation"
COLOR = "0xC8CDD1"
HEIGHT_FRACTION = 21 / 1080
WIDTH_FRACTION = 32 / 1080
BOTTOM_MARGIN = 14 / 1080
FONT = Path(__file__).resolve().parents[3] / "Media/video_edit/fonts/Montserrat-SemiBold.ttf"


def scene_text(*, motion=False, live_presenter=False, image_count=1):
    """Choose words only after evaluating the finished shot with for_scene."""
    if live_presenter or image_count != 1:
        return None
    return TEXT if motion else "Dramatization - AI-generated image"


def for_scene(*, generated_person, could_be_mistaken_for_real, motion=False,
              full_screen=False, entirely_ai_generated=False,
              live_presenter=False, image_count=1):
    """Only a fully generated full-frame portrayal can qualify. Inset assets,
    TV graphics, split screens and comparisons are never full_screen.
    """
    if not (full_screen and entirely_ai_generated and generated_person
            and could_be_mistaken_for_real):
        return None
    return scene_text(motion=motion, live_presenter=live_presenter, image_count=image_count)


def font_size(width, height):
    return max(1, round(min(height * HEIGHT_FRACTION, width * WIDTH_FRACTION)))


def ffmpeg_filter(text=TEXT, *, fontfile=None):
    """One centered line of gray fine print. None gives an identity filter."""
    if not text:
        return "null"
    font = str(fontfile or FONT)
    # Leave at least 5% clear on either side for longer mixed-presenter wording.
    return (
        f"drawtext=fontfile='{font}':text='{text}':fontcolor={COLOR}:"
        f"fontsize='max(1,round(min({HEIGHT_FRACTION}*h,{WIDTH_FRACTION}*w)))':"
        f"fix_bounds=1:x=(w-text_w)/2:y=h-round(h*{BOTTOM_MARGIN})-text_h:"
        "borderw=1:bordercolor=black@0.78:shadowcolor=black@0.48:shadowx=0:shadowy=1"
    )


def filter_for_scene(**assessment):
    return ffmpeg_filter(for_scene(**assessment))

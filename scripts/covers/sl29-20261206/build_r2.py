#!/usr/bin/env python3
"""SL-29 Celebrity Ozempic Shorts — Round 2: Real Video-Screenshot Reaction Covers (5 per Short).

Per Dan's December 6, 2026 direction & standing rule:
- Every cover looks like an authentic paused screenshot straight from the Short:
  1. Full-screen vertical clip of the celebrity being reacted to (Amy Schumer / Sharon Osbourne / Oprah Winfrey)
     filling the background behind Dan — zero boxes, zero graphic cards, zero split-screen collages.
  2. Dan in the foreground wearing his real video outfit & dark rectangular glasses with natural
     video-camera lighting, anchored FLUSH to the bottom edge (y=1920) with a soft natural chroma-keyed
     edge and ZERO white sticker outline.
  3. Exact Soft Blue Light video title bar (Poppins-Bold) matching the actual Short's header.
  4. Five distinctly different foreground reactions per Short (3 Codex + 2 native Antigravity,
     shuffled blind as X1..X5 via blind.py).
  5. Paired Instagram (header safe inside y=240..1680 3:4 grid crop) and YouTube Shorts (full 9:16).
"""
from pathlib import Path
import hashlib
import json
import subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter

ROOT = Path(__file__).resolve().parents[3]
W1 = Path("/Volumes/SSK SSD/_edit_work/SL-29-setup")
W = W1 / "r2"
S = W / "sources"
REFS = W1 / "refs"
CUTS = W / "cutouts"
O = W / "review-pack"
OUT = O / "designs"
CUTOUT_BIN = W1 / "cutout"

for d in (CUTS, O, OUT):
    d.mkdir(parents=True, exist_ok=True)

FONTS_DIR = ROOT / "Media/codex-video-trial/assets/fonts"
POPPINS_BOLD = str(FONTS_DIR / "Poppins-Bold.ttf")
POPPINS_MED = str(FONTS_DIR / "Poppins-Medium.ttf")
SIZE = (1080, 1920)


def sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def fit_poppins(s: str, cap: int, max_width: int, bold: bool = True) -> ImageFont.FreeTypeFont:
    fp = POPPINS_BOLD if bold else POPPINS_MED
    for n in range(cap, 24, -1):
        f = ImageFont.truetype(fp, n)
        bb = f.getbbox(s)
        if (bb[2] - bb[0]) <= max_width:
            return f
    raise ValueError(f"Could not fit {s!r} into {max_width}px")


def draw_softblue_header(im: Image.Image, eyebrow: str, line1: str, line2: str, header_top: int, header_h: int = 310):
    """Exact Soft Blue Light video title bar matching s1_02s.jpg / s2_01s.jpg / s3_09s.jpg."""
    header_bot = header_top + header_h
    # Vertical navy gradient across 0..header_bot (deep navy above header_top for IG 9:16)
    arr = np.zeros((header_bot, 1080, 4), dtype=np.uint8)
    top_col = np.array([5, 19, 38], dtype=np.float32)
    bot_col = np.array([13, 44, 78], dtype=np.float32)
    ys = np.arange(header_bot, dtype=np.float32)
    t = np.clip((ys - header_top) / max(1.0, float(header_h)), 0.0, 1.0)
    rgb = top_col[None, :] * (1.0 - t[:, None]) + bot_col[None, :] * t[:, None]
    arr[:, :, :3] = rgb[:, None, :].astype(np.uint8)
    arr[:, :, 3] = 255
    im.alpha_composite(Image.fromarray(arr), (0, 0))

    d = ImageDraw.Draw(im)
    # Subtle separator line at bottom of title bar
    d.line([(0, header_bot - 1), (1080, header_bot - 1)], fill=(36, 86, 130, 255), width=2)

    # Eyebrow row: cyan vertical accent bar + bold cyan uppercase eyebrow
    ey_y = header_top + 42
    d.rectangle((64, ey_y + 2, 71, ey_y + 40), fill=(104, 197, 255, 255))
    f_ey = ImageFont.truetype(POPPINS_BOLD, 34)
    d.text((88, ey_y + 1), eyebrow.upper(), font=f_ey, fill=(104, 197, 255, 255))

    # Two-line bold white title (matching video header, left-aligned at x=64, max width 952)
    f1 = fit_poppins(line1, 74, 952, bold=True)
    f2 = fit_poppins(line2, 74, 952, bold=True)
    sz = min(f1.size, f2.size)
    ft = ImageFont.truetype(POPPINS_BOLD, sz)

    y1 = header_top + 96
    y2 = y1 + int(sz * 1.24)
    d.text((64, y1), line1, font=ft, fill=(244, 250, 255, 255))
    d.text((64, y2), line2, font=ft, fill=(244, 250, 255, 255))

    b1 = d.textbbox((64, y1), line1, font=ft)
    b2 = d.textbbox((64, y2), line2, font=ft)
    return [
        {"text": eyebrow.upper(), "box": [64, ey_y, 600, ey_y + 42]},
        {"text": line1, "box": [int(v) for v in b1], "size": sz},
        {"text": line2, "box": [int(v) for v in b2], "size": sz},
    ]


def draw_source_pill(im: Image.Image, label: str, x: int, y: int):
    """Subtle dark translucent video source credit pill (matching actual Short)."""
    f = ImageFont.truetype(POPPINS_MED, 31)
    d = ImageDraw.Draw(im)
    tb = d.textbbox((0, 0), label, font=f)
    tw, th = tb[2] - tb[0], tb[3] - tb[1]
    pad_x, pad_y = 20, 10
    box = (x, y, x + tw + 2 * pad_x, y + th + 2 * pad_y + 4)
    overlay = Image.new("RGBA", SIZE, (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    od.rounded_rectangle(box, radius=14, fill=(8, 16, 26, 178), outline=(180, 210, 235, 110), width=2)
    od.text((x + pad_x, y + pad_y - 2), label, font=f, fill=(242, 248, 255, 240))
    im.alpha_composite(overlay)


def extract_video_dan(src_key: str) -> Image.Image:
    """Natural chroma-key-style Vision foreground extraction with ZERO white outline."""
    out_cut = CUTS / f"{src_key}_cut.png"
    src_path = None
    for ext in (".png", ".jpg", ".jpeg"):
        p = S / f"{src_key}{ext}"
        if p.exists():
            src_path = p
            break
    if not src_path:
        raise FileNotFoundError(f"Missing R2 Dan reaction source {src_key} in {S}")
    if not out_cut.exists() or out_cut.stat().st_mtime < src_path.stat().st_mtime:
        subprocess.run([str(CUTOUT_BIN), str(src_path), str(out_cut)], check=True, capture_output=True)
    im = Image.open(out_cut).convert("RGBA")
    # Cleanly strip gray studio edge wrap and add a tiny 1.1px natural video camera edge feather (NO outline!)
    a = im.getchannel("A")
    a = a.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.1))
    im.putalpha(a)
    bbox = a.point(lambda v: 255 if v > 18 else 0).getbbox()
    if bbox:
        im = im.crop(bbox)
    # Match slight natural video color softness of RO-24 / SL-29 (subtle natural integration)
    arr = np.array(im, dtype=np.float32)
    arr[:, :, 0] = np.clip(arr[:, :, 0] * 0.975, 0, 255)
    arr[:, :, 1] = np.clip(arr[:, :, 1] * 0.965, 0, 255)
    arr[:, :, 2] = np.clip(arr[:, :, 2] * 0.955, 0, 255)
    return Image.fromarray(arr.astype(np.uint8), mode="RGBA")


def make_celeb_fullscreen(ref_name: str, box_h: int, centering=(0.40, 0.16), crop_frac=None) -> Image.Image:
    im = Image.open(REFS / ref_name).convert("RGB")
    if crop_frac:
        w, h = im.size
        x0, y0, x1, y1 = crop_frac
        im = im.crop((int(w * x0), int(h * y0), int(w * x1), int(h * y1)))
    return ImageOps.fit(im, (1080, box_h), method=Image.Resampling.LANCZOS, centering=centering).convert("RGBA")


def build_short(short_key: str, cfg: dict):
    records = []
    designs = ["R1", "R2", "R3", "R4", "R5"]

    for idx, k in enumerate(designs):
        dan_cut = extract_video_dan(f"{short_key}_{k}")
        clip_ref, clip_center, clip_crop = cfg["clips"][idx]

        for platform in ("instagram", "youtube"):
            ig = platform == "instagram"
            header_top = 240 if ig else 0
            header_h = 310
            pic_y = header_top + header_h
            pic_h = 1920 - pic_y

            im = Image.new("RGBA", SIZE, (5, 19, 38, 255))
            # 1. Full-screen authentic video clip filling entire frame below title bar
            bg = make_celeb_fullscreen(clip_ref, pic_h, centering=clip_center, crop_frac=clip_crop)
            im.alpha_composite(bg, (0, pic_y))

            # 2. Clean Soft Blue video title header (exact match to Short)
            boxes = draw_softblue_header(im, cfg["eyebrow"], cfg["line1"], cfg["line2"], header_top, header_h)

            # 3. Clean top-left source credit pill matching actual Short
            draw_source_pill(im, cfg["credit"], 28, pic_y + 22)

            # 4. Natural video-keyed Dan foreground reaction — ZERO white outline, FLUSH to bottom y=1920
            # Size so Dan's head, glasses, expression, and hands sit cleanly in y=1140..1670 (fully visible in IG 3:4!)
            # while his torso extends naturally all the way to y=1920 (no floating edge!)
            if ig:
                # Target head top around y=1145..1185 -> height ~745..775 flush to y=1920
                target_h = 765
            else:
                # Match actual Short 1 WATCH_HAIR_Y ~1140..1180 -> height ~770..800 flush to y=1920
                target_h = 795
            target_w = int(dan_cut.width * target_h / max(1, dan_cut.height))
            if target_w > 670:
                target_w = 670
                target_h = int(dan_cut.height * target_w / max(1, dan_cut.width))
            dan_resized = dan_cut.resize((target_w, target_h), Image.Resampling.LANCZOS)
            dan_x = -8
            dan_y = 1920 - target_h
            im.alpha_composite(dan_resized, (dan_x, dan_y))

            # Geometry assertions
            min_y = min(b["box"][1] for b in boxes)
            max_y = max(b["box"][3] for b in boxes)
            min_x = min(b["box"][0] for b in boxes)
            max_x = max(b["box"][2] for b in boxes)
            assert min_x >= 35 and max_x <= 1045, f"{short_key}-{k} {platform} horizontal overflow: {min_x}..{max_x}"
            if ig:
                assert min_y >= 240 and max_y <= 560, f"{short_key}-{k} IG header out of bounds: {min_y}..{max_y}"
            else:
                assert min_y >= 20 and max_y <= 320, f"{short_key}-{k} YT header out of bounds: {min_y}..{max_y}"

            out_png = OUT / f"{short_key}-{k}-{platform}.png"
            rgb = im.convert("RGB")
            rgb.save(out_png)
            out_jpg = out_png.with_suffix(".jpg")
            rgb.save(out_jpg, quality=93, subsampling=0)
            assert out_jpg.stat().st_size < 2_000_000, f"{out_jpg} exceeds 2MB"

            records.append(
                {
                    "short": short_key,
                    "design": k,
                    "platform": platform,
                    "path": str(out_png),
                    "jpg_path": str(out_jpg),
                    "sha256": sha256_file(out_png),
                    "jpg_sha256": sha256_file(out_jpg),
                    "bytes": out_png.stat().st_size,
                    "jpg_bytes": out_jpg.stat().st_size,
                    "text_boxes": boxes,
                    "source": "codex" if k in ("R1", "R2", "R3") else "google",
                    "comparison_eligible": True,
                    "is_video_screenshot_reaction": True,
                }
            )

    # Editor-only QC sheets (internal only)
    for platform in ("instagram", "youtube"):
        sheet = Image.new("RGB", (2700, 560), "#0e1622")
        d = ImageDraw.Draw(sheet)
        for i, k in enumerate(designs):
            im = Image.open(OUT / f"{short_key}-{k}-{platform}.png")
            im.thumbnail((270, 480), Image.Resampling.LANCZOS)
            x = i * 540 + 10
            y = 44
            sheet.paste(im, (x, y))
            d.text((x + 4, 16), f"{short_key}-{k} ({platform})", fill="white")
            if platform == "instagram":
                grid = Image.open(OUT / f"{short_key}-{k}-{platform}.png").crop((0, 240, 1080, 1680))
                grid.thumbnail((240, 320), Image.Resampling.LANCZOS)
                sheet.paste(grid, (x + 280, y + 60))
                d.text((x + 284, y + 36), "IG 3:4 grid", fill="#9ad8ff")
        sheet.save(W / f"qc-r2-{short_key}-{platform}.jpg", quality=94)

    return records


def build_all():
    shorts_cfg = {
        "S1": {
            "eyebrow": "OZEMPIC VS ZEPBOUND",
            "line1": "Why Amy Schumer Quit",
            "line2": "Ozempic For Zepbound",
            "credit": "The Howard Stern Show",
            # Full-screen authentic Howard Stern clip frames (zero clipped source pills!)
            "clips": [
                ("amy_stern_1.png", (0.38, 0.14), (0.14, 0.115, 0.88, 0.96)),
                ("amy_stern_2.png", (0.36, 0.14), (0.16, 0.115, 0.88, 0.96)),
                ("amy_stern_1.png", (0.42, 0.14), (0.16, 0.115, 0.90, 0.96)),
                ("amy_stern_2.png", (0.40, 0.14), (0.16, 0.115, 0.90, 0.96)),
                ("amy_stern_3.png", (0.48, 0.12), (0.24, 0.115, 0.96, 0.96)),
            ],
        },
        "S2": {
            "eyebrow": "OZEMPIC FACE",
            "line1": "How To Avoid Ozempic Face",
            "line2": "On Weight-Loss Meds",
            "credit": "E! News",
            # Full-screen authentic E! News close-ups (zero text bars, zero corner logo!)
            "clips": [
                ("sharon_enews_1.png", (0.36, 0.16), (0.12, 0.08, 0.88, 0.92)),
                ("sharon_enews_2.png", (0.36, 0.16), (0.12, 0.08, 0.88, 0.92)),
                ("sharon_enews_1.png", (0.40, 0.15), (0.10, 0.08, 0.88, 0.90)),
                ("sharon_enews_2.png", (0.40, 0.15), (0.10, 0.08, 0.88, 0.90)),
                ("sharon_enews_1.png", (0.34, 0.18), (0.12, 0.08, 0.88, 0.92)),
            ],
        },
        "S3": {
            "eyebrow": "WEIGHT REGAIN",
            "line1": "Why Stopping Ozempic",
            "line2": "Brings The Weight Back",
            "credit": "Oprah",
            # Full-screen authentic Oprah interview close-ups (zero clipped pill!)
            "clips": [
                ("oprah_close_1.png", (0.36, 0.14), (0.14, 0.08, 0.88, 0.96)),
                ("oprah_close_2.png", (0.36, 0.14), (0.14, 0.08, 0.88, 0.96)),
                ("oprah_close_1.png", (0.40, 0.14), (0.12, 0.08, 0.86, 0.96)),
                ("oprah_close_2.png", (0.40, 0.14), (0.12, 0.08, 0.86, 0.96)),
                ("oprah_close_1.png", (0.34, 0.16), (0.14, 0.08, 0.88, 0.96)),
            ],
        },
    }
    all_records = {}
    for sk, cfg in shorts_cfg.items():
        all_records[sk] = build_short(sk, cfg)
    (O / "manifest-private.json").write_text(json.dumps(all_records, indent=2) + "\n")
    print("Built 30 paired Round 2 video-screenshot covers + 6 QC sheets in:", O)


if __name__ == "__main__":
    build_all()

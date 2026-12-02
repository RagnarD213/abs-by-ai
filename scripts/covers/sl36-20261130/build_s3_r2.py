#!/usr/bin/env python3
"""SL-36 Short 3 Round 2 (Why Diet Won't Fix True Gynecomastia) - 6-option blind cover builder.

All 6 options pursue Dan's Round 2 direction: shirtless sunny resort pool shots
with pronounced, rounded, feminine-looking gynecomastia completely uncovered on both sides.
3 Codex subscription plates (A, B, C) + 3 native Antigravity plates (G1, G2, G3).
"""
from __future__ import annotations
from pathlib import Path
import json
import sys
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build as B  # noqa: E402


def build_s3_r2(crops: dict | None = None):
    crops = crops or {
        "A": (0.25, 0.22),
        "B": (0.34, 0.28),
        "C": (0.25, 0.22),
        "G1": (0.25, 0.22),
        "G2": (0.22, 0.20),
    }
    L1, L2 = ("Why Diet Won't Fix", "True Gynecomastia")
    B1, B2, B3 = ("Why Diet Won't", "Fix True", "Gynecomastia")
    designs = ["A", "B", "C", "G1", "G2", "G3"]
    records = []

    for k in designs:
        src_key = f"S3R2_{k}"
        raw = B.load_raw(src_key)
        for platform in ("instagram", "youtube"):
            ig = platform == "instagram"
            t = 258 if ig else 96
            mask = Image.new("L", B.SIZE, 0)
            boxes = []

            if k in ("A", "B", "G1", "G2"):
                # Iconic yellow top headline banner (exact match to Dan's approved Short 1 X7 header)
                y0_ig, y0_yt = crops.get(k, (0.24, 0.20))
                if ig:
                    band_top, band_bottom = 242, 574
                    im = B.place_below_band(raw, band_bottom, y0_ig, 1.0, cy=0.25)
                    ImageDraw.Draw(im).rectangle((0, band_top, 1080, band_bottom), fill="#ffdc00")
                    boxes.append(B.draw_text(im, mask, L1, "din", 162, 540, band_top + 26, width=990, color="#111418"))
                    boxes.append(B.draw_text(im, mask, L2, "din", 162, 540, band_top + 174, width=990, color="#b91f26"))
                else:
                    band_bottom = 428
                    im = B.place_below_band(raw, band_bottom, y0_yt, 1.0, cy=0.25)
                    ImageDraw.Draw(im).rectangle((0, 0, 1080, band_bottom), fill="#ffdc00")
                    boxes.append(B.draw_text(im, mask, L1, "din", 166, 540, 74, width=990, color="#111418"))
                    boxes.append(B.draw_text(im, mask, L2, "din", 166, 540, 228, width=990, color="#b91f26"))

            elif k == "C":
                # High-contrast royal cobalt top banner (white + bright yellow Impact)
                y0_ig, y0_yt = crops.get(k, (0.24, 0.20))
                if ig:
                    band_top, band_bottom = 242, 572
                    im = B.place_below_band(raw, band_bottom, y0_ig, 1.0, cy=0.25)
                    ImageDraw.Draw(im).rectangle((0, band_top, 1080, band_bottom), fill="#133ea8")
                    boxes.append(B.draw_text(im, mask, L1, "impact", 118, 540, band_top + 28, width=980, color="#ffffff"))
                    boxes.append(B.draw_text(im, mask, L2, "impact", 120, 540, band_top + 168, width=980, color="#ffe047"))
                else:
                    band_bottom = 424
                    im = B.place_below_band(raw, band_bottom, y0_yt, 1.0, cy=0.25)
                    ImageDraw.Draw(im).rectangle((0, 0, 1080, band_bottom), fill="#133ea8")
                    boxes.append(B.draw_text(im, mask, L1, "impact", 120, 540, 74, width=980, color="#ffffff"))
                    boxes.append(B.draw_text(im, mask, L2, "impact", 122, 540, 218, width=980, color="#ffe047"))

            elif k == "G3":
                # Closer poolside medium shot + clean dark bottom gradient + 3-line white/gold Impact
                if ig:
                    # Keep full hair inside IG 3:4 grid (y>=240) while placing entire chest cleanly above bottom headline
                    im = B.crop_frac_and_fit(raw, 0.0, 1.0, B.SIZE, cy=0.0)
                else:
                    im = B.crop_frac_and_fit(raw, 0.0, 0.94, B.SIZE, cy=0.18)
                y = 1238 if ig else 1375
                B.ramp(im, y - 140, y + 35, alpha=248, bottom=True, col=(6, 9, 14))
                s_scale = 0.86 if ig else 1.0
                boxes.append(B.draw_text(im, mask, B1, "impact", int(134 * s_scale), 540, y, width=970, color="#ffffff", stroke=4))
                boxes.append(B.draw_text(im, mask, B2, "impact", int(138 * s_scale), 540, y + int(130 * s_scale), width=970, color="#ffd836", stroke=4))
                boxes.append(B.draw_text(im, mask, B3, "impact", int(134 * s_scale), 540, y + int(264 * s_scale), width=970, color="#ffffff", stroke=4))

            # Geometry assertions
            min_y = min(b["box"][1] for b in boxes)
            max_y = max(b["box"][3] for b in boxes)
            min_x = min(b["box"][0] for b in boxes)
            max_x = max(b["box"][2] for b in boxes)
            assert min_x >= 35 and max_x <= 1045, f"S3R2-{k} {platform} horizontal overflow: {min_x}..{max_x}"
            if ig:
                assert min_y >= 240 and max_y <= 1620, f"S3R2-{k} IG vertical out of 240..1620: {min_y}..{max_y}"
            else:
                assert min_y >= 70 and max_y <= 1850, f"S3R2-{k} YT vertical out of 70..1850: {min_y}..{max_y}"

            out_png = B.OUT / f"S3R2-{k}-{platform}.png"
            rgb = im.convert("RGB")
            rgb.save(out_png)
            mask.save(B.OUT / f"S3R2-{k}-{platform}.mask.png")
            out_jpg = out_png.with_suffix(".jpg")
            rgb.save(out_jpg, quality=93, subsampling=0)
            assert out_jpg.stat().st_size < 2_000_000, f"{out_jpg} exceeds 2MB"

            records.append(
                {
                    "short": "S3R2",
                    "design": k,
                    "platform": platform,
                    "path": str(out_png),
                    "jpg_path": str(out_jpg),
                    "sha256": B.sha256_file(out_png),
                    "jpg_sha256": B.sha256_file(out_jpg),
                    "bytes": out_png.stat().st_size,
                    "jpg_bytes": out_jpg.stat().st_size,
                    "text_boxes": boxes,
                    "source": "google" if k.startswith("G") else "codex",
                    "comparison_eligible": True,
                    "real_person_pixels_preserved": False,
                }
            )

    # Editor-only visual QC sheets (3x2 grid)
    for platform in ("instagram", "youtube"):
        sheet = Image.new("RGB", (1620, 1040), "#101824")
        d = ImageDraw.Draw(sheet)
        for i, k in enumerate(designs):
            im = Image.open(B.OUT / f"S3R2-{k}-{platform}.png")
            im.thumbnail((270, 480), Image.Resampling.LANCZOS)
            x = (i % 3) * 540 + 10
            y = (i // 3) * 515 + 28
            sheet.paste(im, (x, y))
            d.text((x + 4, y - 20), f"S3R2-{k} ({platform})", fill="white")
            if platform == "instagram":
                grid = Image.open(B.OUT / f"S3R2-{k}-{platform}.png").crop((0, 240, 1080, 1680))
                grid.thumbnail((240, 320), Image.Resampling.LANCZOS)
                sheet.paste(grid, (x + 280, y + 60))
                d.text((x + 284, y + 40), "IG 3:4 grid", fill="#9ad8ff")
        sheet.save(B.W / f"qc-sheet-S3R2-{platform}.jpg", quality=94)

    (B.O / "manifest-s3-r2-private.json").write_text(json.dumps(records, indent=2) + "\n")
    print("Built 12 paired SL-36 Short 3 Round 2 covers + 2 QC sheets in:", B.O)


if __name__ == "__main__":
    build_s3_r2()

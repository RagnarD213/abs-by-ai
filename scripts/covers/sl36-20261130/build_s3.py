#!/usr/bin/env python3
"""SL-36 Short 3 (Why Diet Won't Fix True Gynecomastia) — 8-option blind cover builder."""
from pathlib import Path
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build as B  # noqa: E402


def main():
    cfg = {
        "top2": ("Why Diet Won't Fix", "True Gynecomastia"),
        "bot3": ("Why Diet Won't", "Fix True", "Gynecomastia"),
        "cutout": "photos/finalized social media photos/_cutouts/studio-blue-247_CUTOUT.png",
        "E_style": "stacked_boxes",
        "G2_style": "cobalt_bar",
        "crop_A": (0.28, 0.24),
        "crop_B": (0.0, 0.08),
        "crop_G1": (0.28, 0.24),
        "crop_G2": (0.14, 0.14),
    }
    records = B.build_short("S3", cfg)
    manifest_p = B.O / "manifest-s3-private.json"
    manifest_p.write_text(json.dumps(records, indent=2) + "\n")
    print("Built 16 paired SL-36 Short 3 covers + 2 QC sheets in:", B.O)


if __name__ == "__main__":
    main()

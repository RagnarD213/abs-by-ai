"""Find residual opacity in intended clear areas before compositing. Never modifies media."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

import cv2
import numpy as np


def audit(image, *, first_allowed_row=None, allowed=None, allow_empty=False):
    """Inspect original alpha at source precision. White in an independent mask permits foreground."""
    if (image is None or image.ndim != 3 or image.shape[2] != 4
            or image.dtype not in (np.uint8, np.uint16)):
        raise ValueError("Expected a native 8- or 16-bit image with four channels including alpha")
    if (first_allowed_row is None) == (allowed is None):
        raise ValueError("Specify one independently defined foreground area")
    alpha = image[..., 3]
    if first_allowed_row is not None:
        if not 0 < first_allowed_row < alpha.shape[0]:
            raise ValueError("Row must leave both a clear band and a foreground area")
        outside = alpha[:first_allowed_row]
        visible = np.any(alpha[first_allowed_row:])
    else:
        if allowed.shape != alpha.shape or allowed.dtype not in (np.uint8, np.uint16):
            raise ValueError("The mask must be grayscale at exactly the layer dimensions")
        maximum = np.iinfo(allowed.dtype).max
        if (not np.any(allowed == 0) or not np.any(allowed == maximum)
                or np.any((allowed != 0) & (allowed != maximum))):
            raise ValueError("Mask must contain both black and white and no intermediate values")
        outside = np.where(allowed == 0, alpha, 0)
        visible = np.any(alpha[allowed != 0])
    hit = (outside != 0).astype(np.uint8)
    pixels = int(np.count_nonzero(hit))
    count = 0
    examples = []
    if pixels:
        groups, _, stats, _ = cv2.connectedComponentsWithStats(hit, connectivity=8)
        count = groups - 1
        examples = stats[1:21].tolist()  # x, y, width, height, number of offending pixels
    return dict(passed=pixels == 0 and (allow_empty or bool(visible)),
                pixels=pixels, islands=count, first_boxes=examples,
                max_alpha=int(outside.max()), foreground_present=bool(visible),
                depth=image.itemsize * 8, width=image.shape[1], height=image.shape[0])


def load(path):
    data = path.read_bytes()
    if not data:
        raise ValueError(f"Empty input {path}")
    image = cv2.imdecode(np.frombuffer(data, np.uint8), cv2.IMREAD_UNCHANGED)
    if image is None:
        raise ValueError(f"Undecodable image {path}")
    return image, hashlib.sha256(data).hexdigest()


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    area = parser.add_mutually_exclusive_group(required=True)
    area.add_argument('--first-allowed-row', type=int, help='zero-based first possible foreground row')
    area.add_argument('--allowed-mask', type=Path, help='black must be clear, white permits foreground')
    parser.add_argument('--allow-empty', action='store_true', help='only for intentionally empty animation frames')
    parser.add_argument('layers', nargs='+', type=Path, help='original RGBA stills or lossless RGBA sequence')
    args = parser.parse_args(argv)
    try:
        allowed, mask_hash = load(args.allowed_mask) if args.allowed_mask else (None, None)
        failed = 0
        for path in args.layers:
            image, digest = load(path)
            result = audit(image, first_allowed_row=args.first_allowed_row,
                           allowed=allowed, allow_empty=args.allow_empty)
            failed += int(not result['passed'])
            print(json.dumps(dict(file=str(path), sha256=digest, mask_sha256=mask_hash,
                                  first_allowed_row=args.first_allowed_row,
                                  allow_empty=args.allow_empty, **result)))
        return int(failed > 0)
    except (OSError, ValueError, cv2.error) as exc:
        print(f"Check incomplete. {exc}", file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())

#!/usr/bin/env python3
"""Draw a profile's art safe area on an exported graphic, for review only.

Apple's product page header, search results and universal creative assets are
cropped differently on each device and orientation. Only the art safe area is
always visible. This script writes a review copy with everything outside the
safe area dimmed and the boundary outlined, so you can see whether the key
artwork fits. Never upload the review copy.

Requires Pillow: python -m pip install Pillow

Example:
  python scripts/draw_safe_area.py storify/app-store/header/en/header.png \
      --profile apple-product-page-header -o storify/preview/header-safe-area.jpg
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

try:
    from PIL import Image, ImageDraw
except ImportError:
    print("ERROR: Pillow is required. Install it with: python -m pip install Pillow", file=sys.stderr)
    sys.exit(2)

PROFILE_FILE = Path(__file__).resolve().parents[1] / "references" / "store-dimension-profiles.json"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("image", type=Path, help="Exported graphic")
    parser.add_argument("--profile", required=True, help="Profile with an art_safe_area")
    parser.add_argument("-o", "--output", type=Path, required=True, help="Review image to write (.jpg or .png)")
    parser.add_argument("--max-width", type=int, default=1920, help="Downscale the review copy to this width (default 1920)")
    args = parser.parse_args()

    profiles = json.loads(PROFILE_FILE.read_text(encoding="utf-8"))["profiles"]
    profile = profiles.get(args.profile)
    if profile is None:
        print(f"ERROR: Unknown profile '{args.profile}'.")
        return 2
    safe = profile.get("art_safe_area")
    if not safe:
        with_area = ", ".join(key for key, item in profiles.items() if item.get("art_safe_area"))
        print(f"ERROR: Profile '{args.profile}' has no art safe area. Profiles that do: {with_area}")
        return 2
    if not args.image.is_file():
        print(f"ERROR: Not a file: {args.image}")
        return 2

    image = Image.open(args.image).convert("RGB")
    base_width, base_height = profile["dimensions"][0]
    if abs(image.width / image.height - base_width / base_height) > 0.001:
        print(f"ERROR: {args.image.name} is {image.width}x{image.height}; the profile's aspect ratio is {base_width}:{base_height}.")
        return 1

    # The safe area is recorded for the first listed size; scale it to this image.
    factor = image.width / base_width
    left, top = round(safe["x"] * factor), round(safe["y"] * factor)
    right, bottom = left + round(safe["width"] * factor), top + round(safe["height"] * factor)

    dimmed = Image.blend(image, Image.new("RGB", image.size, (0, 0, 0)), 0.55)
    dimmed.paste(image.crop((left, top, right, bottom)), (left, top))
    line = max(2, image.width // 480)
    ImageDraw.Draw(dimmed).rectangle((left, top, right - 1, bottom - 1), outline=(255, 59, 48), width=line)

    if dimmed.width > args.max_width:
        dimmed = dimmed.resize((args.max_width, round(dimmed.height * args.max_width / dimmed.width)), Image.LANCZOS)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    dimmed.save(args.output, quality=90)
    print(f"Wrote {args.output}: safe area {right - left}x{bottom - top} at (x: {left}, y: {top}) of {image.width}x{image.height}.")
    print("Review copy only. Do not upload it.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Create a labeled contact sheet from a folder of screenshot exports.

Requires Pillow: python -m pip install Pillow

Example:
  python scripts/make_contact_sheet.py output/google-play/phone/en --output output/store-screenshots/preview/contact-sheet.jpg
"""

from __future__ import annotations

import argparse
import math
import re
import sys
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageFont, ImageOps
except ImportError:
    print("ERROR: Pillow is required. Install it with: python -m pip install Pillow", file=sys.stderr)
    sys.exit(2)


def natural_key(path: Path):
    return [int(part) if part.isdigit() else part.lower() for part in re.split(r"(\d+)", path.name)]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--output", type=Path, default=Path("contact-sheet.jpg"))
    parser.add_argument("--columns", type=int, default=3)
    parser.add_argument("--thumb-width", type=int, default=360)
    args = parser.parse_args()

    if args.columns < 1 or args.thumb_width < 100:
        parser.error("--columns must be >= 1 and --thumb-width must be >= 100")
    if not args.directory.is_dir():
        parser.error(f"Not a directory: {args.directory}")

    paths = sorted((p for p in args.directory.iterdir() if p.suffix.lower() in {".png", ".jpg", ".jpeg"}), key=natural_key)
    if not paths:
        print("No PNG/JPEG files found.")
        return 1

    font = ImageFont.load_default()
    cards = []
    label_height = 34
    card_padding = 18
    for path in paths:
        with Image.open(path) as source:
            image = ImageOps.exif_transpose(source).convert("RGB")
            thumb_height = round(image.height * args.thumb_width / image.width)
            image = image.resize((args.thumb_width, thumb_height), Image.Resampling.LANCZOS)
            card = Image.new("RGB", (args.thumb_width + card_padding * 2, thumb_height + label_height + card_padding * 2), "white")
            card.paste(image, (card_padding, card_padding))
            draw = ImageDraw.Draw(card)
            label = path.name
            if len(label) > 52:
                label = label[:49] + "..."
            draw.text((card_padding, thumb_height + card_padding + 8), label, fill="#222222", font=font)
            cards.append(card)

    cols = min(args.columns, len(cards))
    rows = math.ceil(len(cards) / cols)
    cell_w = max(card.width for card in cards)
    cell_h = max(card.height for card in cards)
    margin = 24
    sheet = Image.new("RGB", (margin * 2 + cols * cell_w, margin * 2 + rows * cell_h), "#e9e9e9")
    for index, card in enumerate(cards):
        x = margin + (index % cols) * cell_w
        y = margin + (index // cols) * cell_h
        sheet.paste(card, (x, y))

    args.output.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(args.output, "JPEG", quality=92, optimize=True)
    print(f"Created {args.output} ({sheet.width}x{sheet.height}) from {len(cards)} image(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

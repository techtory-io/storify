#!/usr/bin/env python3
"""Basic technical validation for app store screenshot exports.

Requires Pillow: python -m pip install Pillow

Examples:
  python scripts/validate_store_screenshots.py --list-profiles
  python scripts/validate_store_screenshots.py storify/app-store/iphone/en --profile apple-iphone-required-portrait
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    print("ERROR: Pillow is required. Install it with: python -m pip install Pillow", file=sys.stderr)
    sys.exit(2)

SUPPORTED_EXTENSIONS = {".png", ".jpg", ".jpeg"}
PROFILE_FILE = Path(__file__).resolve().parents[1] / "references" / "store-dimension-profiles.json"


def load_profiles() -> dict:
    import json
    with PROFILE_FILE.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def parse_size(value: str) -> tuple[int, int]:
    try:
        width_text, height_text = value.lower().replace("×", "x").split("x", 1)
        width, height = int(width_text), int(height_text)
        if width <= 0 or height <= 0:
            raise ValueError
        return width, height
    except ValueError as exc:
        raise argparse.ArgumentTypeError("Size must be WIDTHxHEIGHT, for example 1290x2796") from exc


def main() -> int:
    import json

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", nargs="?", type=Path, help="Directory containing one platform/device/locale set")
    parser.add_argument("--profile", help="Exact target profile. Use --list-profiles to see available profiles.")
    parser.add_argument("--list-profiles", action="store_true", help="List configured profiles and exact export dimensions.")
    parser.add_argument("--platform", choices=("apple", "google-play"), help="Required only for legacy mode without --profile")
    parser.add_argument("--expected-size", type=parse_size, help="Legacy mode: require an exact WIDTHxHEIGHT for every image")
    parser.add_argument("--max-file-mb", type=float, help="Override the per-file size limit in MiB")
    parser.add_argument("--max-count", type=int, help="Override maximum number of images")
    parser.add_argument("--min-count", type=int, help="Override minimum number of images")
    args = parser.parse_args()

    data = load_profiles()
    profiles = data["profiles"]
    if args.list_profiles:
        print(f"Configured export profiles (baseline checked {data['baseline_checked']}):")
        for key, item in profiles.items():
            dims = ", ".join(f"{w}x{h}" for w, h in item["dimensions"])
            print(f"- {key}: {dims} | {item['target']}")
        return 0

    if args.directory is None:
        parser.error("directory is required unless --list-profiles is used")
    if not args.directory.exists() or not args.directory.is_dir():
        print(f"ERROR: Not a directory: {args.directory}")
        return 2

    profile = None
    if args.profile:
        if args.profile not in profiles:
            print(f"ERROR: Unknown profile '{args.profile}'. Run with --list-profiles.")
            return 2
        profile = profiles[args.profile]
        if profile.get("kind") == "video":
            print(f"ERROR: '{args.profile}' is a video profile. Use scripts/validate_store_video.py.")
            return 2
        platform = profile["platform"]
        accepted_sizes = {tuple(size) for size in profile["dimensions"]}
        min_count = profile.get("min_count", 1)
        max_count = profile.get("max_count", 10)
        max_mb = profile.get("max_file_mb")
        must_be_opaque = profile.get("must_be_opaque", True)
        min_side = profile.get("min_side")
        max_side = profile.get("max_side")
        max_ratio = profile.get("max_side_to_short_side")
        allowed_ratios = profile.get("allowed_aspect_ratios")
        exact_dimensions = profile.get("resolution_type") == "official_accepted_exact_sizes"
        allowed_extensions = {ext.lower() for ext in profile.get("allowed_extensions", SUPPORTED_EXTENSIONS)}
    else:
        if not args.platform:
            parser.error("--platform is required when --profile is not used")
        platform = args.platform
        accepted_sizes = {args.expected_size} if args.expected_size else None
        min_count, max_count = (1, 10) if platform == "apple" else (2, 8)
        max_mb = None if platform == "apple" else 8.0
        must_be_opaque = True
        min_side = 320 if platform == "google-play" else None
        max_side = 3840 if platform == "google-play" else None
        max_ratio = 2.3 if platform == "google-play" else None
        allowed_ratios = None
        exact_dimensions = bool(args.expected_size)
        allowed_extensions = set(SUPPORTED_EXTENSIONS)

    if args.max_count is not None:
        max_count = args.max_count
    if args.min_count is not None:
        min_count = args.min_count
    if args.max_file_mb is not None:
        max_mb = args.max_file_mb

    files = sorted(p for p in args.directory.iterdir() if p.is_file() and p.suffix.lower() in SUPPORTED_EXTENSIONS)
    errors: list[str] = []
    warnings: list[str] = []
    if not files:
        print("ERROR: No PNG/JPEG images found.")
        return 1
    if len(files) < min_count:
        errors.append(f"Found {len(files)} images; minimum for this target is {min_count}.")
    if len(files) > max_count:
        errors.append(f"Found {len(files)} images; maximum for this target is {max_count}.")

    print(f"Checking {len(files)} image(s) in {args.directory} for {profile.get('target') if profile else platform}...")
    if profile:
        print(f"Profile: {args.profile} | Allowed export dimensions: {sorted(accepted_sizes)}")
        if not exact_dimensions:
            print("NOTE: This profile's exact canvas is a chosen export target inside official platform limits, not a per-device mandated pixel resolution.")
        safe = profile.get("art_safe_area")
        if safe:
            print(
                f"NOTE: Key artwork must sit inside the art safe area {safe['width']}x{safe['height']} at "
                f"(x: {safe['x']}, y: {safe['y']}). This script cannot judge content; "
                "check it with scripts/draw_safe_area.py."
            )
    print()

    for path in files:
        try:
            with Image.open(path) as image:
                image.load()
                width, height = image.size
                mode = image.mode
                has_alpha = ("A" in mode) or ("transparency" in image.info)
                size_mb = path.stat().st_size / (1024 * 1024)
                problems = []

                if path.suffix.lower() not in allowed_extensions:
                    problems.append(f"file type {path.suffix} is not accepted; use one of: {', '.join(sorted(allowed_extensions))}")
                if accepted_sizes is not None and image.size not in accepted_sizes:
                    expected = ", ".join(f"{w}x{h}" for w, h in sorted(accepted_sizes))
                    problems.append(f"dimensions are {width}x{height}; profile requires one of: {expected}")
                if must_be_opaque and has_alpha:
                    problems.append("contains alpha/transparency; flatten to an opaque background")
                if min_side is not None and min(width, height) < min_side:
                    problems.append(f"shortest side is below the {min_side}px minimum")
                if max_side is not None and max(width, height) > max_side:
                    problems.append(f"longest side exceeds the {max_side}px maximum")
                if max_ratio is not None and max(width, height) / min(width, height) > max_ratio:
                    problems.append(f"longest side exceeds {max_ratio:g} times the shortest side")
                if allowed_ratios:
                    actual = width / height
                    valid = [w / h for w, h in allowed_ratios]
                    if not any(abs(actual - ratio) < 0.0005 for ratio in valid):
                        ratio_text = ", ".join(f"{w}:{h}" for w, h in allowed_ratios)
                        problems.append(f"aspect ratio {width}:{height} is not one of the required profile ratios ({ratio_text})")
                if max_mb is not None and size_mb > max_mb:
                    problems.append(f"file is {size_mb:.2f} MiB; limit is {max_mb:.2f} MiB")

                status = "FAIL" if problems else "PASS"
                print(f"[{status}] {path.name}: {width}x{height}, {size_mb:.2f} MiB, mode={mode}")
                for problem in problems:
                    errors.append(f"{path.name}: {problem}")
                    print(f"       - {problem}")
        except Exception as exc:
            errors.append(f"{path.name}: could not read image ({exc})")
            print(f"[FAIL] {path.name}: could not read image ({exc})")

    print("\nSUMMARY")
    print(f"Images: {len(files)} | Errors: {len(errors)} | Warnings: {len(warnings)}")
    if errors:
        print("RESULT: FAIL")
        return 1
    print("RESULT: PASS (technical profile checks passed; complete the live policy/content review)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

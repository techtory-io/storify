#!/usr/bin/env python3
"""Technical validation for video exports: App Store header and search results
videos, the Google Play intro video, and YouTube, TikTok, Instagram and
LinkedIn videos.

Requires ffprobe (part of FFmpeg) on PATH. No Python packages are needed.

Examples:
  python scripts/validate_store_video.py --list-profiles
  python scripts/validate_store_video.py storify/app-store/header-video/en \
      --profile apple-product-page-header-video --expect-duration 15
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

VIDEO_EXTENSIONS = {".mp4", ".mov", ".m4v", ".webm", ".mkv"}
PROFILE_FILE = Path(__file__).resolve().parents[1] / "references" / "store-dimension-profiles.json"


def load_video_profiles() -> tuple[dict, str]:
    with PROFILE_FILE.open("r", encoding="utf-8") as handle:
        data = json.load(handle)
    profiles = {key: item for key, item in data["profiles"].items() if item.get("kind") == "video"}
    return profiles, data.get("baseline_checked", "unknown")


def probe(path: Path) -> dict:
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(path)],
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or "ffprobe could not read the file")
    return json.loads(result.stdout)


def frame_rate(stream: dict) -> float | None:
    for key in ("avg_frame_rate", "r_frame_rate"):
        value = stream.get(key)
        if value and value not in ("0/0", "0"):
            try:
                return float(Fraction(value))
            except (ValueError, ZeroDivisionError):
                continue
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("directory", nargs="?", type=Path, help="Directory containing the video(s) for one store/placement/locale")
    parser.add_argument("--profile", help="Video profile. Use --list-profiles to see them.")
    parser.add_argument("--list-profiles", action="store_true", help="List the configured video profiles.")
    parser.add_argument("--expect-duration", type=float, help="The length in seconds the user chose; the file must match within --tolerance.")
    parser.add_argument("--tolerance", type=float, default=0.5, help="Allowed difference from --expect-duration in seconds (default 0.5).")
    args = parser.parse_args()

    profiles, checked = load_video_profiles()
    if args.list_profiles:
        print(f"Configured video profiles (baseline checked {checked}):")
        for key, item in profiles.items():
            dims = ", ".join(f"{w}x{h}" for w, h in item["dimensions"])
            low, high = item.get("min_duration_s"), item.get("max_duration_s")
            length = f"{low:g}-{high:g} s" if low is not None and high is not None else "length chosen by the user"
            print(f"- {key}: {dims} | {length} | {item['target']}")
        return 0

    if args.directory is None or not args.profile:
        parser.error("directory and --profile are required unless --list-profiles is used")
    if args.profile not in profiles:
        print(f"ERROR: Unknown video profile '{args.profile}'. Run with --list-profiles.")
        return 2
    if not args.directory.is_dir():
        print(f"ERROR: Not a directory: {args.directory}")
        return 2
    if shutil.which("ffprobe") is None:
        print("ERROR: ffprobe was not found. Install FFmpeg (for example: brew install ffmpeg) and re-run.", file=sys.stderr)
        return 2

    profile = profiles[args.profile]
    accepted_sizes = {tuple(size) for size in profile["dimensions"]}
    allowed_extensions = {ext.lower() for ext in profile.get("allowed_extensions", [".mp4"])}
    allowed_fps = profile.get("allowed_fps", [30])
    allowed_codecs = set(profile.get("video_codecs", ["h264"]))
    min_duration = profile.get("min_duration_s")
    max_duration = profile.get("max_duration_s")
    autoplay = profile.get("autoplay_seconds")
    max_mb = profile.get("max_file_mb")
    min_count = profile.get("min_count", 1)
    max_count = profile.get("max_count", 1)

    files = sorted(p for p in args.directory.iterdir() if p.is_file() and p.suffix.lower() in VIDEO_EXTENSIONS)
    errors: list[str] = []
    warnings: list[str] = []
    if not files:
        print("ERROR: No video files found.")
        return 1
    if len(files) < min_count:
        errors.append(f"Found {len(files)} video(s); minimum for this target is {min_count}.")
    if len(files) > max_count:
        errors.append(f"Found {len(files)} video(s); maximum for this target is {max_count}.")

    print(f"Checking {len(files)} video(s) in {args.directory} for {profile['target']}...")
    print(f"Profile: {args.profile} | Dimensions: {sorted(accepted_sizes)} | fps: {allowed_fps}")
    safe = profile.get("art_safe_area")
    if safe:
        print(
            f"NOTE: Subject and text must stay inside the art safe area {safe['width']}x{safe['height']} at "
            f"(x: {safe['x']}, y: {safe['y']}) for the whole timeline. This script cannot judge content; "
            "extract frames and check them with scripts/draw_safe_area.py."
        )
    if profile.get("safe_zone"):
        print(f"NOTE: {profile['safe_zone']} This script cannot judge content; look at frames from every scene.")
    if profile.get("loops"):
        print("NOTE: This placement loops the video. Compare the first and last frames by eye.")
    print()

    for path in files:
        problems: list[str] = []
        notes: list[str] = []
        try:
            info = probe(path)
        except Exception as exc:  # noqa: BLE001
            errors.append(f"{path.name}: {exc}")
            print(f"[FAIL] {path.name}: {exc}")
            continue

        video = next((s for s in info.get("streams", []) if s.get("codec_type") == "video"), None)
        audio = next((s for s in info.get("streams", []) if s.get("codec_type") == "audio"), None)
        if video is None:
            errors.append(f"{path.name}: no video stream")
            print(f"[FAIL] {path.name}: no video stream")
            continue

        width, height = int(video.get("width", 0)), int(video.get("height", 0))
        fps = frame_rate(video)
        duration = float(info.get("format", {}).get("duration") or video.get("duration") or 0)
        codec = video.get("codec_name", "unknown")
        pix_fmt = video.get("pix_fmt", "unknown")
        size_mb = path.stat().st_size / (1024 * 1024)

        if path.suffix.lower() not in allowed_extensions:
            problems.append(f"file type {path.suffix} is not accepted; use one of: {', '.join(sorted(allowed_extensions))}")
        if (width, height) not in accepted_sizes:
            expected = ", ".join(f"{w}x{h}" for w, h in sorted(accepted_sizes))
            problems.append(f"dimensions are {width}x{height}; profile requires one of: {expected}")
        if fps is None or not any(abs(fps - allowed) < 0.01 for allowed in allowed_fps):
            shown = "unknown" if fps is None else f"{fps:.3f}"
            problems.append(f"frame rate is {shown} fps; profile requires one of: {', '.join(str(f) for f in allowed_fps)}")
        if min_duration is not None and duration < min_duration - 0.05:
            problems.append(f"duration is {duration:.2f} s; minimum is {min_duration:g} s")
        if max_duration is not None and duration > max_duration + 0.05:
            problems.append(f"duration is {duration:.2f} s; maximum is {max_duration:g} s")
        if args.expect_duration is not None and abs(duration - args.expect_duration) > args.tolerance:
            problems.append(f"duration is {duration:.2f} s; the chosen length is {args.expect_duration:g} s")
        if codec not in allowed_codecs:
            problems.append(f"video codec is {codec}; Storify delivers one of: {', '.join(sorted(allowed_codecs))}")
        if pix_fmt != "yuv420p":
            notes.append(f"pixel format is {pix_fmt}; yuv420p plays everywhere")
        if max_mb is not None and size_mb > max_mb:
            problems.append(f"file is {size_mb:.1f} MiB; limit is {max_mb:g} MiB")
        if autoplay is not None and duration > autoplay + 0.05:
            notes.append(f"only the first {autoplay:g} s autoplay; confirm nothing essential comes later")
        if audio is None and profile.get("platform") != "apple":
            notes.append("no audio track; fine where playback starts muted, silent everywhere else")

        status = "FAIL" if problems else "PASS"
        sound = audio.get("codec_name") if audio else "none"
        fps_text = "?" if fps is None else f"{fps:g}"
        print(f"[{status}] {path.name}: {width}x{height}, {fps_text} fps, {duration:.2f} s, {codec}/{pix_fmt}, audio={sound}, {size_mb:.1f} MiB")
        for problem in problems:
            errors.append(f"{path.name}: {problem}")
            print(f"       - {problem}")
        for note in notes:
            warnings.append(f"{path.name}: {note}")
            print(f"       ! {note}")

    print("\nSUMMARY")
    print(f"Videos: {len(files)} | Errors: {len(errors)} | Warnings: {len(warnings)}")
    if errors:
        print("RESULT: FAIL")
        return 1
    print("RESULT: PASS (technical profile checks passed; complete the content and policy review)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Turn recorded voice-over lines into a scene timeline, so the video is cut to
the voice instead of the voice being squeezed into the video.

One audio clip per narrated scene is measured with ffprobe. Each scene lasts as
long as its line needs (lead-in + clip + gap), the spare time up to the chosen
length is shared between the scenes, and the result is written as
narration.json: the start and duration of every scene and of every voice clip.

Requires ffprobe (part of FFmpeg) on PATH. No Python packages are needed.

Script file (narration-script.json):
  {
    "locale": "en",
    "voice": "name of the voice used",
    "lines": [
      {"scene": "s1", "text": "", "hold": 2.0},
      {"scene": "s2", "text": "Plan the week in one view.", "file": "02.mp3"}
    ]
  }

A line with empty text is a silent scene that lasts "hold" seconds (default 2).
"file" is relative to the script file; when omitted it is <nn>.mp3, <nn>.wav or
<nn>.m4a, where nn is the line's position (01, 02, ...).

Examples:
  python scripts/build_narration_timing.py storify/video/voice/play-en/narration-script.json --length 30
  python scripts/build_narration_timing.py narration-script.json --length 15 -o narration.json

Exit codes: 0 the timeline fits; 1 the voice does not fit the length;
2 a clip is missing or unreadable (make the video without voice-over).
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

AUDIO_EXTENSIONS = (".mp3", ".wav", ".m4a", ".aac", ".ogg", ".flac")
MAX_VIDEO_SECONDS = 60.0


def clip_duration(path: Path) -> float:
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", str(path)],
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or "ffprobe could not read the file")
    try:
        duration = float(result.stdout.strip())
    except ValueError as exc:
        raise RuntimeError("ffprobe reported no duration") from exc
    if duration <= 0:
        raise RuntimeError("the clip is empty")
    return duration


def find_clip(base: Path, line: dict, position: int) -> Path | None:
    if line.get("file"):
        path = (base / line["file"]).resolve()
        return path if path.is_file() else None
    for ext in AUDIO_EXTENSIONS:
        path = base / f"{position:02d}{ext}"
        if path.is_file():
            return path
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("script", type=Path, help="narration-script.json")
    parser.add_argument("--length", type=float, required=True, help="The video length the user chose, in seconds.")
    parser.add_argument("--lead-in", type=float, default=0.4, help="Seconds a scene is on screen before its line starts (default 0.4).")
    parser.add_argument("--gap", type=float, default=0.3, help="Minimum seconds of quiet after a line before the scene ends (default 0.3).")
    parser.add_argument("--tail", type=float, default=1.0, help="Extra seconds the last scene holds after its line (default 1.0).")
    parser.add_argument("-o", "--output", type=Path, help="Where to write narration.json (default: beside the script).")
    args = parser.parse_args()

    if args.length <= 0 or args.length > MAX_VIDEO_SECONDS:
        print(f"ERROR: --length must be more than 0 and at most {MAX_VIDEO_SECONDS:g} seconds.")
        return 2
    if not args.script.is_file():
        print(f"ERROR: Not a file: {args.script}")
        return 2
    if shutil.which("ffprobe") is None:
        print("ERROR: ffprobe was not found. Install FFmpeg (for example: brew install ffmpeg) and re-run.", file=sys.stderr)
        return 2

    try:
        script = json.loads(args.script.read_text(encoding="utf-8"))
        lines = script["lines"]
        if not isinstance(lines, list) or not lines:
            raise ValueError("no lines")
    except (ValueError, KeyError, TypeError) as exc:
        print(f"ERROR: {args.script.name} is not a narration script with a non-empty \"lines\" list ({exc}).")
        return 2

    base = args.script.resolve().parent
    output = args.output or base / "narration.json"
    scenes: list[dict] = []
    missing: list[str] = []

    for position, line in enumerate(lines, start=1):
        scene_id = str(line.get("scene") or f"s{position}")
        text = str(line.get("text") or "").strip()
        if not text:
            hold = float(line.get("hold", 2.0))
            scenes.append({"scene": scene_id, "text": "", "needed": hold, "clip": None})
            continue
        clip = find_clip(base, line, position)
        if clip is None:
            missing.append(f"line {position} ({scene_id}): no audio clip found")
            continue
        try:
            duration = clip_duration(clip)
        except RuntimeError as exc:
            missing.append(f"line {position} ({scene_id}): {clip.name}: {exc}")
            continue
        words = len(text.split())
        scenes.append(
            {
                "scene": scene_id,
                "text": text,
                "needed": args.lead_in + duration + args.gap,
                "clip": {"path": clip, "duration": duration, "words": words},
            }
        )

    if missing:
        print("VOICE-OVER INCOMPLETE")
        for item in missing:
            print(f"  - {item}")
        print("RESULT: FAIL (make the video without voice-over, or generate the missing lines and re-run)")
        return 2

    spoken = [s for s in scenes if s["clip"]]
    if spoken:
        last_spoken = max(i for i, s in enumerate(scenes) if s["clip"])
        if last_spoken == len(scenes) - 1:
            scenes[-1]["needed"] += args.tail

    needed = sum(s["needed"] for s in scenes)
    slack = args.length - needed
    speech = sum(s["clip"]["duration"] for s in spoken)
    words = sum(s["clip"]["words"] for s in spoken)
    rate = words / speech if speech else 0.0

    print(f"Chosen length: {args.length:g} s | Scenes: {len(scenes)} | Narrated: {len(spoken)}")
    print(f"Speech: {speech:.2f} s, {words} words, {rate:.2f} words/s | Minimum timeline: {needed:.2f} s")

    if slack < -0.01:
        over = -slack
        cut = max(1, round(over * (rate or 2.4)))
        print(f"RESULT: FAIL (the voice-over is {over:.2f} s too long for {args.length:g} s)")
        print(f"  Cut about {cut} word(s) from the script and generate the changed line(s) again,")
        print("  or ask the user whether the video may be longer (60 s at most).")
        return 1

    # Share the spare time between the scenes, so the picture breathes evenly.
    share = slack / len(scenes)
    cursor = 0.0
    out_scenes: list[dict] = []
    for index, scene in enumerate(scenes):
        duration = scene["needed"] + share
        if index == len(scenes) - 1:
            duration = args.length - cursor  # absorb rounding so the sum is exact
        entry: dict = {
            "scene": scene["scene"],
            "start": round(cursor, 3),
            "duration": round(duration, 3),
            "text": scene["text"],
            "voice": None,
        }
        if scene["clip"]:
            clip = scene["clip"]
            voice_start = cursor + args.lead_in
            try:
                relative = clip["path"].relative_to(output.resolve().parent)
            except ValueError:
                relative = clip["path"]
            entry["voice"] = {
                "file": str(relative),
                "start": round(voice_start, 3),
                "duration": round(clip["duration"], 3),
                "end": round(voice_start + clip["duration"], 3),
                "words": clip["words"],
            }
        out_scenes.append(entry)
        cursor += duration

    result = {
        "length": args.length,
        "locale": script.get("locale"),
        "voice": script.get("voice"),
        "speech_seconds": round(speech, 3),
        "words_per_second": round(rate, 2),
        "scenes": out_scenes,
    }
    output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print()
    for entry in out_scenes:
        voice = entry["voice"]
        spoken_text = f"voice {voice['start']:.2f}-{voice['end']:.2f} s" if voice else "silent"
        print(f"  {entry['scene']}: {entry['start']:.2f} s + {entry['duration']:.2f} s | {spoken_text}")
    if rate > 3.0:
        print(f"NOTE: {rate:.2f} words/s is fast for a store or ad video; 2.2 to 2.8 is comfortable.")
    if slack > args.length * 0.35 and spoken:
        print(f"NOTE: {slack:.1f} s of the video has no speech to carry it; add a line or choose a shorter length.")
    print(f"\nWrote {output}")
    print("RESULT: PASS (set each scene's data-start and data-duration, and each voice clip's data-start, from this file)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

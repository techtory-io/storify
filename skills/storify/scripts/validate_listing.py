#!/usr/bin/env python3
"""Check store listing text against App Store and Google Play field limits and
the most common metadata-policy problems.

Uses only the Python standard library.

Examples:
  python scripts/validate_listing.py storify/listing/listing.json
  python scripts/validate_listing.py listing.json --strict     # warnings fail too

The file format is described in references/store-listing-template.md.
Exit code 0: no errors. 1: at least one error (or warning with --strict).
2: the file could not be read.

This checks lengths and patterns only. It cannot tell whether a keyword is a
trademark or whether a claim is true; that review is done by reading.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

# field: (limit, required)
APPLE_FIELDS = {
    "name": (30, True),
    "subtitle": (30, False),
    "keywords": (100, True),
    "promotional_text": (170, False),
    "description": (4000, True),
    "whats_new": (4000, False),
}
GOOGLE_FIELDS = {
    "title": (30, True),
    "short_description": (80, True),
    "full_description": (4000, True),
    "release_notes": (500, False),
    "feature_graphic_alt": (140, False),
}
EVENT_FIELDS = {"name": 30, "short_description": 50, "long_description": 120}
GOOGLE_MAX_TAGS = 5

# Wording Google's metadata policy and preview-asset guidance tell developers to avoid.
GOOGLE_PROMO = [
    r"best", r"#\s?1", r"no\.?\s?1", r"top", r"new", r"free", r"sale", r"discount",
    r"million downloads", r"app of the year", r"editor'?s'? choice", r"popular",
    r"download now", r"install now", r"play now", r"try now",
]
APPLE_KEYWORD_WASTE = {"app", "apps", "free", "new", "best", "iphone", "ipad"}
EMOJI = re.compile("[\U0001F000-\U0001FAFF☀-➿️‍]")
WORD = re.compile(r"[^\W_]+", re.UNICODE)


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, where: str, text: str) -> None:
        self.errors.append(f"{where}: {text}")
        print(f"  [FAIL] {text}")

    def warn(self, where: str, text: str) -> None:
        self.warnings.append(f"{where}: {text}")
        print(f"  [WARN] {text}")


def words(text: str) -> list[str]:
    return [w.lower() for w in WORD.findall(text)]


def check_lengths(entry: dict, fields: dict, where: str, report: Report) -> None:
    for field, (limit, required) in fields.items():
        value = entry.get(field)
        if value is None or value == "":
            if required:
                report.error(where, f"{field} is required and missing")
            continue
        if not isinstance(value, str):
            report.error(where, f"{field} must be text")
            continue
        length = len(value)
        status = "ok" if length <= limit else "OVER"
        print(f"  {field}: {length}/{limit} {status}")
        if length > limit:
            report.error(where, f"{field} is {length} characters; limit is {limit}")
        if value != value.strip():
            report.warn(where, f"{field} has leading or trailing whitespace")


def shouting(text: str) -> list[str]:
    return [w for w in re.findall(r"\b[^\W\d_]{4,}\b", text, re.UNICODE) if w.isupper()]


def check_apple(locale: str, entry: dict, report: Report) -> None:
    where = f"app_store/{locale}"
    print(f"\nApp Store — {locale}")
    check_lengths(entry, APPLE_FIELDS, where, report)

    name = entry.get("name") or ""
    if name and len(name) < 2:
        report.error(where, "name must be at least 2 characters")
    subtitle = entry.get("subtitle") or ""
    keywords = entry.get("keywords") or ""

    if keywords:
        byte_len = len(keywords.encode("utf-8"))
        if byte_len > 100:
            report.error(where, f"keywords are {byte_len} bytes in UTF-8; Apple's limit is 100 bytes")
        elif len(keywords) < 85:
            report.warn(where, f"keywords use {len(keywords)}/100 characters; unused space is lost ranking coverage")
        if re.search(r",\s", keywords) or re.search(r"\s,", keywords):
            report.warn(where, "keywords have spaces around commas; they waste characters")
        terms = [t.strip().lower() for t in keywords.split(",") if t.strip()]
        seen: set[str] = set()
        for term in terms:
            if term in seen:
                report.warn(where, f"keyword '{term}' is listed twice")
            seen.add(term)
            if len(term) <= 2:
                report.error(where, f"keyword '{term}' is too short; each must be longer than two characters")
        visible = set(words(name)) | set(words(subtitle))
        keyword_words = [w for t in terms for w in words(t)]
        repeated = sorted({w for w in keyword_words if w in visible and len(w) > 2})
        if repeated:
            report.warn(where, "keywords repeat words already in the name or subtitle (indexed once only): " + ", ".join(repeated))
        waste = sorted({w for w in keyword_words if w in APPLE_KEYWORD_WASTE})
        if waste:
            report.warn(where, "keywords contain words that add nothing: " + ", ".join(waste))
        counts: dict[str, int] = {}
        for w in keyword_words:
            counts[w] = counts.get(w, 0) + 1
        dupes = sorted(w for w, n in counts.items() if n > 1 and len(w) > 2)
        if dupes:
            report.warn(where, "words used in more than one keyword: " + ", ".join(dupes))

    shared = sorted((set(words(name)) & set(words(subtitle))) - {"the", "and", "for", "a", "of", "to"})
    if shared:
        report.warn(where, "subtitle repeats words from the name: " + ", ".join(shared))

    for field in ("name", "subtitle"):
        if EMOJI.search(entry.get(field) or ""):
            report.warn(where, f"{field} contains emoji or symbols")

    for index, event in enumerate(entry.get("in_app_events") or [], start=1):
        for field, limit in EVENT_FIELDS.items():
            value = event.get(field) or ""
            if len(value) > limit:
                report.error(where, f"in-app event {index} {field} is {len(value)} characters; limit is {limit}")


def check_google(locale: str, entry: dict, report: Report) -> None:
    where = f"google_play/{locale}"
    print(f"\nGoogle Play — {locale}")
    check_lengths(entry, GOOGLE_FIELDS, where, report)

    title = entry.get("title") or ""
    short = entry.get("short_description") or ""
    full = entry.get("full_description") or ""

    if EMOJI.search(title):
        report.error(where, "title contains emoji or symbols, which the metadata policy does not allow")
    if re.search(r"([^\w\s])\1{2,}", title):
        report.error(where, "title contains repeated special characters")
    for field, text in (("title", title), ("short_description", short)):
        caps = shouting(text)
        if caps:
            report.warn(where, f"{field} has ALL-CAPS words ({', '.join(caps)}); allowed only for a brand name or acronym")
        for pattern in GOOGLE_PROMO:
            match = re.search(rf"(?<!\w){pattern}(?!\w)", text, re.IGNORECASE)
            if match:
                report.error(where, f"{field} contains '{match.group(0)}', wording Google's metadata policy tells developers not to use")
    for pattern in (r"#\s?1", r"no\.?\s?1", r"app of the year", r"editor'?s'? choice", r"download now", r"install now"):
        match = re.search(rf"(?<!\w){pattern}(?!\w)", full, re.IGNORECASE)
        if match:
            report.warn(where, f"full_description contains '{match.group(0)}'; ranking, award, and call-to-action wording risks rejection")

    if full:
        tokens = words(full)
        total = len(tokens)
        if total >= 80:
            counts: dict[str, int] = {}
            for w in tokens:
                if len(w) > 3:
                    counts[w] = counts.get(w, 0) + 1
            stuffed = sorted(((n, w) for w, n in counts.items() if n / total > 0.04 and n >= 8), reverse=True)
            for n, w in stuffed[:5]:
                report.warn(where, f"'{w}' appears {n} times ({n / total:.1%} of the full description); this can read as keyword stuffing")
        if total < 120:
            report.warn(where, f"full_description is only {total} words; Google indexes it, so a short one gives up search coverage")
        lines = [line.strip() for line in full.splitlines() if line.strip()]
        for line in lines:
            if line.count(",") >= 8 and len(words(line)) <= line.count(",") * 3:
                report.warn(where, "full_description has a line that looks like a keyword list: " + line[:60] + "…")
                break

    tags = entry.get("tags")
    if tags is not None:
        if not isinstance(tags, list):
            report.error(where, "tags must be a list")
        elif len(tags) > GOOGLE_MAX_TAGS:
            report.error(where, f"{len(tags)} tags listed; Google Play allows at most {GOOGLE_MAX_TAGS}")

    video = entry.get("video_url") or ""
    if video and ("list=" in video or "t=" in video or "/channel/" in video or "/@" in video):
        report.error(where, "video_url must be a single YouTube video URL with no playlist, channel, or time parameters")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("listing", type=Path, help="Path to listing.json")
    parser.add_argument("--strict", action="store_true", help="Treat warnings as failures")
    args = parser.parse_args()

    try:
        data = json.loads(args.listing.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        print(f"ERROR: could not read {args.listing}: {exc}")
        return 2
    if not isinstance(data, dict) or not (data.get("app_store") or data.get("google_play")):
        print("ERROR: expected an object with 'app_store' and/or 'google_play' entries.")
        return 2

    report = Report()
    for locale, entry in (data.get("app_store") or {}).items():
        check_apple(locale, entry, report)
    for locale, entry in (data.get("google_play") or {}).items():
        check_google(locale, entry, report)

    print("\nSUMMARY")
    print(f"Errors: {len(report.errors)} | Warnings: {len(report.warnings)}")
    failed = bool(report.errors) or (args.strict and bool(report.warnings))
    if failed:
        print("RESULT: FAIL")
        return 1
    print("RESULT: PASS (lengths and patterns only; trademark and claim review is done by reading)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

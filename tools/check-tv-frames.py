#!/usr/bin/env python3
"""Summarize saved Mira Android gfxinfo captures without exposing device data."""
import argparse
import re
from pathlib import Path


def parse(text):
    if not re.search(r"Graphics info for pid [0-9]+ \[app\.mira\.tv\]", text):
        raise ValueError("Expected a Mira TV gfxinfo capture")

    def metric(label, unit=""):
        matches = re.findall(r"^" + re.escape(label) + r":\s*([0-9]+)" + unit + r"(?:\s|$)", text, re.M)
        if len(matches) != 1:
            raise ValueError("Missing or ambiguous metric " + label)
        return int(matches[0])

    frames = metric("Total frames rendered")
    jank = metric("Janky frames")
    median = metric("50th percentile", "ms")
    p95 = metric("95th percentile", "ms")
    if not frames or jank > frames or p95 < median:
        raise ValueError("Invalid or empty frame sample")
    return frames, jank, median, p95


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("captures", nargs="+", type=Path)
    args = parser.parse_args()
    rows = []
    for number, capture in enumerate(args.captures, 1):
        try:
            rows.append(parse(capture.read_text(encoding="utf-8")))
        except (OSError, ValueError) as error:
            parser.error(f"Check sample {number}. {error if not isinstance(error, OSError) else 'File unavailable'}")
    print("| Run | Frames | Janky frames | Median | 95th percentile |")
    print("| ---: | ---: | ---: | ---: | ---: |")
    for number, (frames, jank, median, p95) in enumerate(rows, 1):
        print(f"| {number} | {frames} | {jank} ({100*jank/frames:.1f}%) | {median} ms | {p95} ms |")


if __name__ == "__main__":
    main()

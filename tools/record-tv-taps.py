#!/usr/bin/env python3
"""Measure nine Down and nine Up taps on Mira Home. Run only on a connected test TV."""
import argparse
import re
import runpy
import subprocess
import time
from pathlib import Path

PACKAGE = "app.mira.tv"
parse = runpy.run_path(str(Path(__file__).with_name("check-tv-frames.py")))["parse"]


def sample(shell, expected, wait=time.sleep):
    def ensure_active():
        foreground = shell("dumpsys", "activity", "activities")
        if not any(re.search(r"\bapp\.mira\.tv/", line) for line in foreground.splitlines()
                   if "mResumedActivity" in line or "topResumedActivity" in line):
            raise ValueError("Mira TV must be in the foreground. Return to Home and focus Search.")

    version = re.search(r"\bversionCode=(\d+)\b", shell("dumpsys", "package", PACKAGE))
    if not version or int(version[1]) != expected:
        raise ValueError("Installed build does not match the requested build.")
    ensure_active()
    shell("dumpsys", "gfxinfo", PACKAGE, "reset")
    for key in ("20", "19"):
        ensure_active()
        shell("input", "keyevent", *([key] * 9))
        wait(1)
    ensure_active()
    return parse(shell("dumpsys", "gfxinfo", PACKAGE))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--serial", required=True, help="One already authorized adb target")
    parser.add_argument("--build", type=int, required=True)
    args = parser.parse_args()

    def shell(*parts):
        result = subprocess.run(["adb", "-s", args.serial, "shell", *parts], timeout=25,
                                capture_output=True, text=True, check=True)
        return result.stdout

    try:
        total, jank, median, p95 = sample(shell, args.build)
    except (subprocess.SubprocessError, OSError):
        parser.error("ADB command failed. Check platform tools and the connected test device.")
    except ValueError as error:
        parser.error(str(error))
    print("Build | Input | Frames | Janky frames | Median | 95th percentile")
    print("---: | --- | ---: | ---: | ---: | ---:")
    print(f"{args.build} | 9 down, 9 up | {total} | {jank} ({100*jank/total:.1f}%) | {median} ms | {p95} ms")


if __name__ == "__main__":
    main()

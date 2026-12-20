#!/usr/bin/env python3
"""Test the capture script offline. No device, ADB or account needed."""
from pathlib import Path
import runpy
import unittest

sample = runpy.run_path(str(Path(__file__).with_name("record-tv-taps.py")))["sample"]
STATS = """Graphics info for pid 23 [app.mira.tv]
Total frames rendered: 120
Janky frames: 12 (10%)
50th percentile: 9ms
95th percentile: 28ms
"""


class FakeTV:
    def __init__(self):
        self.foreground = "app.mira.tv"
        self.keys = []
        self.reset = 0

    def shell(self, *args):
        if args == ("dumpsys", "package", "app.mira.tv"):
            return " versionCode=214 minSdk=24"
        if args == ("dumpsys", "activity", "activities"):
            return f"mResumedActivity: ActivityRecord{{abc u0 {self.foreground}/.Launcher}}"
        if args == ("dumpsys", "gfxinfo", "app.mira.tv", "reset"):
            self.reset += 1
            return ""
        if args == ("dumpsys", "gfxinfo", "app.mira.tv"):
            return STATS
        if args[:2] == ("input", "keyevent"):
            self.keys.append(list(args[2:]))
            return ""
        raise AssertionError("Unexpected operation")


class CaptureChecks(unittest.TestCase):
    def test_metric_order_and_keys(self):
        tv = FakeTV()
        self.assertEqual(sample(tv.shell, 214, lambda _: None), (120, 12, 9, 28))
        self.assertEqual(tv.keys, [["20"] * 9, ["19"] * 9])
        self.assertEqual(tv.reset, 1)

    def test_stops_when_focus_moves(self):
        tv = FakeTV()
        with self.assertRaises(ValueError):
            sample(tv.shell, 214, lambda _: setattr(tv, "foreground", "other.app"))
        self.assertEqual(tv.keys, [["20"] * 9])

    def test_wrong_build_or_app_leaves_measurements_intact(self):
        for build, foreground in [(209, "app.mira.tv"), (214, "app.mira.tv.beta")]:
            tv = FakeTV()
            tv.foreground = foreground
            with self.assertRaises(ValueError):
                sample(tv.shell, build, lambda _: None)
            self.assertFalse(tv.keys)
            self.assertFalse(tv.reset)


if __name__ == "__main__":
    unittest.main()

#!/usr/bin/env python3
"""Exercise the test add-on with no network or account."""
import runpy
from pathlib import Path
from unittest.mock import patch

module = runpy.run_path(str(Path(__file__).with_name("fixture-addon.py")))
base = "http://127.0.0.1:8765"

def call(path):
    return module["response"]("/" + path, base)

for name in module["SCENARIOS"]:
    assert call(name + "/manifest.json")[1]["id"].endswith(name)
assert call("ready/catalog/movie/demo/search=ذئاب.json")[1]["metas"]
assert not call("ready/catalog/movie/demo/search=unknown.json")[1]["metas"]
assert call("ready/meta/movie/mira-test%3A1.json")[1]["meta"] == module["TITLE"]
assert call("ready/meta/movie/mira-test%3A2.json")[0] == 404
for action, key in (("stream", "streams"), ("subtitles", "subtitles")):
    path = "/" + action + "/movie/mira-test%3A1.json"
    assert call("offline" + path)[0] == 503
    assert not call("empty" + path)[1][key]
    assert call("malformed" + path)[1][key][-1]["url"]
    with patch("time.sleep") as sleep:
        assert call("slow" + path) == call("ready" + path)
        sleep.assert_called_once_with(18)
notice = call("notice/stream/movie/mira-test:1.json")[1]["streams"][0]
assert "url" not in notice and "externalUrl" in notice
series = module["SERIES"]
assert call("ready/catalog/series/demo/search=%D8%AA%D8%AC%D8%B1%D8%A8%D8%A9.json")[1]["metas"] == [series]
for term in ("unknown%26search%3DMira", "unknown%2FMira", "%2520Mira"):
    assert not call("ready/catalog/movie/demo/search=" + term + ".json")[1]["metas"]
assert call("ready/meta/series/mira-test%3Aseries.json")[1]["meta"]["videos"] == series["videos"]
for action in ("stream", "subtitles"):
    for wrong in ("series/mira-test:series", "series/mira-test:series:1:3",
                  "movie/mira-test:series:1:1", "series/mira-test:1"):
        assert call(f"ready/{action}/{wrong}.json")[0] == 404
for episode in (1, 2):
    key = f"series/mira-test%3Aseries%3A1%3A{episode}.json"
    row = call("ready/stream/" + key)[1]["streams"][0]
    assert row["name"].endswith(f"S01E0{episode}")
    assert row["url"].endswith(f"sample-{episode}.mp4")
    tracks = call("ready/subtitles/" + key)[1]["subtitles"]
    assert len(tracks) == 2
    for track in tracks:
        text = module["caption"](track["url"].removeprefix(base))
        assert text.startswith("WEBVTT") and text.count("-->") == 3
        assert text.count(f" {episode}\n") == 3
        assert ("النهاية" if track["lang"] == "ar-EG" else "End") in text
assert module["caption"]("/ar-3.vtt") is None
print("Passed six profiles, bilingual movie and series search, two distinct episodes, cue timing and recovery cases.")

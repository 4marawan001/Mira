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
print("Passed six fixture profiles, catalog search, episode identity, and provider recovery cases.")

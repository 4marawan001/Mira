#!/usr/bin/env python3
"""Local, deterministic Mira test add-on. No user data or upstream requests."""
import argparse
import json
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, unquote, urlsplit
from unicodedata import normalize

TITLE = {"id": "mira-test:1", "type": "movie", "name": "Mira · ذئاب الجبل", "year": 1993}
SCENARIOS = ("ready", "empty", "malformed", "slow", "offline", "notice")
SERIES = {
    "id": "mira-test:series", "type": "series", "name": "Mira · تجربة الحلقات",
    "videos": [
        {"id": "mira-test:series:1:1", "title": "First light", "season": 1, "episode": 1},
        {"id": "mira-test:series:1:2", "title": "Last light", "season": 1, "episode": 2},
    ],
}
EPISODES = {video["id"]: video["episode"] for video in SERIES["videos"]}
CUES = [
    ("00:00:00.200", "00:00:01.800", "Start", "البداية"),
    ("00:00:03.200", "00:00:04.800", "Middle", "المنتصف"),
    ("00:00:06.200", "00:00:07.800", "End", "النهاية"),
]


def caption(path):
    for lang in ("ar", "en"):
        for episode in (0, *EPISODES.values()):
            suffix = f"-{episode}" if episode else ""
            if path != f"/{lang}{suffix}.vtt":
                continue
            title = ("الحلقة" if lang == "ar" else "Episode") + f" {episode}" if episode else "Mira"
            return "WEBVTT\n\n" + "\n\n".join(
                f"{start} --> {end}\n{ar if lang == 'ar' else en} · {title}"
                for start, end, en, ar in CUES
            ) + "\n"
    return None


def search_key(text):
    return " ".join(normalize("NFC", text).casefold().split())


def response(path, base, media=None):
    # Keep encoded slashes and ampersands in the search term until parse_qs.
    parts = urlsplit(path).path.strip("/").split("/")
    if len(parts) < 2 or parts[0] not in SCENARIOS:
        return 404, {}
    mode, action = parts[:2]
    if action == "manifest.json":
        return 200, dict(id="org.mira.test." + mode, name="Fixture " + mode, version="1.0.0",
                         resources=["catalog", "meta", "stream", "subtitles"], types=["movie", "series"],
                         catalogs=[dict(type=kind, id="demo", extra=[dict(name="search")])
                                   for kind in ("movie", "series")],
                         idPrefixes=["mira-test:"])
    if len(parts) < 4 or parts[2] not in ("movie", "series"):
        return 404, {}
    target = TITLE if parts[2] == "movie" else SERIES
    item = unquote(parts[3].removesuffix(".json"))
    if action == "catalog" and item == "demo":
        query = parse_qs(parts[4].removesuffix(".json") if len(parts) > 4 else "").get("search", [""])[0]
        return 200, {"metas": [target] if search_key(query) in search_key(target["name"]) else []}
    if action == "meta" and item == target["id"]:
        return 200, {"meta": target}
    if action not in ("stream", "subtitles"):
        return 404, {}
    if target is TITLE and item != TITLE["id"] or target is SERIES and item not in EPISODES:
        return 404, {}
    episode = EPISODES.get(item)
    suffix = f"-{episode}" if episode else ""
    if mode == "offline":
        return 503, {"error": "Temporarily unavailable"}
    if mode == "slow":
        time.sleep(18)
    if action == "stream":
        label = f"Local sample S01E{episode:02d}" if episode else "Local sample"
        rows = [{"name": label, "url": media or base + "/sample" + suffix + ".mp4"}]
        if mode == "notice":
            rows = [{"name": "Setup required", "externalUrl": base + "/help"}]
        elif mode == "malformed":
            rows = [None, {"url": {}}, {"url": False}] + rows
        return 200, {"streams": [] if mode == "empty" else rows}
    rows = [{"id": lang + suffix, "lang": lang, "url": base + "/" + code + suffix + ".vtt"}
            for lang, code in (("ar-EG", "ar"), ("eng", "en"))]
    if mode == "malformed":
        rows = [None, {"url": {}}, dict(rows[0], lang=[], language="العربية"), rows[1]]
    return 200, {"subtitles": [] if mode == "empty" else rows}


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_GET(self):
        base = "http://127.0.0.1:" + str(self.server.server_port)
        mime = "application/json"
        body = caption(urlsplit(self.path).path)
        if body is not None:
            status, mime = 200, "text/vtt"
        elif self.path == "/help":
            status, mime, body = 200, "text/plain", "Test notice. No playback or account required."
        else:
            status, data = response(self.path, base, self.server.media)
            body = json.dumps(data)
        payload = body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", mime + "; charset=utf-8")
        self.send_header("Content-Length", str(len(payload)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        try:
            self.wfile.write(payload)
        except (BrokenPipeError, ConnectionResetError):
            pass


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--media", help="Optional public test MP4 URL. Default is an intentional 404.")
    args = parser.parse_args()
    with ThreadingHTTPServer(("127.0.0.1", args.port), Handler) as server:
        server.media = args.media
        for scenario in SCENARIOS:
            print(f"http://127.0.0.1:{server.server_port}/{scenario}/manifest.json", flush=True)
        server.serve_forever()

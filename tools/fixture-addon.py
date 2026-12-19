#!/usr/bin/env python3
"""Local, deterministic Mira test add-on. No user data or upstream requests."""
import argparse
import json
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, unquote, urlsplit

TITLE = {"id": "mira-test:1", "type": "movie", "name": "Mira · ذئاب الجبل", "year": 1993}
SCENARIOS = ("ready", "empty", "malformed", "slow", "offline", "notice")
CAPTION = "WEBVTT\n\n00:00:00.200 --> 00:00:01.800\n{}\n"


def response(path, base, media=None):
    parts = unquote(urlsplit(path).path).strip("/").split("/")
    if len(parts) < 2 or parts[0] not in SCENARIOS:
        return 404, {}
    mode, action = parts[:2]
    if action == "manifest.json":
        return 200, dict(id="org.mira.test." + mode, name="Fixture " + mode, version="1.0.0",
                         resources=["catalog", "meta", "stream", "subtitles"], types=["movie"],
                         catalogs=[dict(type="movie", id="demo", extra=[dict(name="search")])],
                         idPrefixes=["mira-test:"])
    if len(parts) < 4 or parts[2] != "movie":
        return 404, {}
    item = parts[3].removesuffix(".json")
    if action == "catalog" and item == "demo":
        query = parse_qs(parts[4].removesuffix(".json") if len(parts) > 4 else "").get("search", [""])[0]
        return 200, {"metas": [TITLE] if query.lower() in TITLE["name"].lower() else []}
    if item != TITLE["id"]:
        return 404, {}
    if action == "meta":
        return 200, {"meta": TITLE}
    if action not in ("stream", "subtitles"):
        return 404, {}
    if mode == "offline":
        return 503, {"error": "Temporarily unavailable"}
    if mode == "slow":
        time.sleep(18)
    if action == "stream":
        rows = [{"name": "Local sample", "url": media or base + "/sample.mp4"}]
        if mode == "notice":
            rows = [{"name": "Setup required", "externalUrl": base + "/help"}]
        elif mode == "malformed":
            rows = [None, {"url": {}}, {"url": False}] + rows
        return 200, {"streams": [] if mode == "empty" else rows}
    rows = [{"id": lang, "lang": lang, "url": base + "/" + code + ".vtt"}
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
        if self.path in ("/ar.vtt", "/en.vtt"):
            status, mime = 200, "text/vtt"
            body = CAPTION.format("أهلاً من ميرا" if self.path == "/ar.vtt" else "Hello from Mira")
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

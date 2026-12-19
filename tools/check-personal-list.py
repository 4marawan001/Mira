#!/usr/bin/env python3
"""Check a personal list against the Mira TV import format without uploading it."""
import argparse
import json
from pathlib import Path
import re


def check(file):
    if file.stat().st_size > 4 * 1024 * 1024:
        raise ValueError("File exceeds 4 MiB")
    data = json.loads(file.read_text(encoding="utf-8"))
    if (not isinstance(data, dict) or set(data) != {"schema", "movies", "shows"}
            or type(data["schema"]) is not int or data["schema"] != 1):
        raise ValueError("Expected schema 1 with movies and shows")
    seen = set()
    for key in ("movies", "shows"):
        items = data[key]
        if not isinstance(items, list) or not 1 <= len(items) <= 2500:
            raise ValueError(f"Expected between 1 and 2500 {key}")
        for number, row in enumerate(items, 1):
            if not isinstance(row, dict) or set(row) != {"id", "title", "rating", "year", "votes"}:
                raise ValueError(f"Incorrect fields at {key} row {number}")
            code, title, year = row["id"], row["title"], row["year"]
            if (not isinstance(code, str) or not re.fullmatch(r"tt[0-9]{7,12}", code) or code in seen
                    or not isinstance(title, str) or not title.strip() or len(title.encode("utf-16-le")) > 1200
                    or (year is not None and (type(year) is not int or not 1800 <= year <= 2200))
                    or type(row["rating"]) not in (int, float) or not 1 <= row["rating"] <= 10
                    or type(row["votes"]) is not int or not 1 <= row["votes"] <= 2147483647):
                raise ValueError(f"Invalid or duplicate entry at {key} row {number}")
            seen.add(code)
    return len(data["movies"]), len(data["shows"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        movies, shows = check(args.file)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(f"Validated {movies} movies and {shows} shows. No data uploaded.")

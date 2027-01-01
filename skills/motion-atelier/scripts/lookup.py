#!/usr/bin/env python3
"""Offline design lookup. Read records as data and print JSON to stdout."""
import argparse
import gzip
import json
from pathlib import Path
import re
import unicodedata

ASSETS = Path(__file__).resolve().parents[1] / "assets"
NAMES = json.loads((ASSETS / "names.json").read_text(encoding="utf8"))


def words(text):
    raw = unicodedata.normalize("NFKD", text.lower().replace("đ", "d"))
    return set(re.findall("[a-z0-9]+", "".join(c for c in raw if not unicodedata.combining(c))))


def load(scope):
    if scope != "game":
        with gzip.open(ASSETS / "catalog.jsonl.gz", "rt", encoding="utf8") as source:
            for line in source:
                row = json.loads(line)
                typ = "ui" if row["id"].startswith("UI26-") else "mx"
                if scope in ("all", typ):
                    yield typ, row
    if scope in ("game", "all"):
        for row in json.loads((ASSETS / "game.json").read_text(encoding="utf8")):
            yield "game", row


def identity(kind, row):
    if kind == "ui":
        return row["archetype_id"]
    if kind == "mx":
        return row["name"]
    return row["id"]


def hits(scope, query, variants=False):
    tokens = words(query)
    results = {}
    for typ, row in load(scope):
        key = identity(typ, row)
        title = words(row["name"] + " " + NAMES.get(key, "") + " " + row.get("keywords", ""))
        tags = words(" ".join(v for v in row.values() if isinstance(v, str)))
        if not tokens <= title | tags:
            continue
        score = len(tokens & title)
        group = row["id"] if variants else key
        if group not in results or results[group][0] < score:
            results[group] = (score, typ, row)
    return sorted(results.values(), key=lambda hit: -hit[0])


def summarize(typ, row):
    item = {"id": row["id"], "name": row["name"]}
    if typ == "ui":
        item.update(label=NAMES[row["archetype_id"]], category=row["category"])
    if typ == "mx":
        item.update(medium=row["medium"], palette=row["palette"], playback=row["playback"])
    if typ == "game":
        item.update(action=row["event"], sources=row["sources"])
    else:
        item["preview"] = "assets/gallery.html#" + row["id"]
    return item


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("query", nargs="?", default="", help="All terms must match. Vietnamese accents optional.")
    p.add_argument("--scope", choices=("ui", "mx", "game", "all"), default="all")
    p.add_argument("--id", help="Exact ID. Expands the complete record.")
    p.add_argument("--variants", action="store_true", help="Include repeated layouts.")
    p.add_argument("--full", action="store_true", help="Expand every returned record.")
    p.add_argument("--limit", type=int, default=5)
    a = p.parse_args()
    if not 1 <= a.limit <= 100:
        p.error("Use --limit between 1 and 100.")
    if a.id:
        if a.query:
            p.error("Use an exact ID or a query separately.")
        data = next((r for t, r in load(a.scope) if r["id"] == a.id.upper()), None)
        if not data:
            p.error("Unknown ID in this scope.")
    else:
        found = hits(a.scope, a.query, a.variants)
        data = {"matches": len(found), "grouped": not a.variants,
                "results": [r if a.full else summarize(t, r) for _, t, r in found[:a.limit]]}
    print(json.dumps(data, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

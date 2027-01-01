"""Load and query the style catalog (assets/styles/*.json). Standard library only."""
import json
import re
import unicodedata
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / "assets"
STYLES_DIR = ASSETS / "styles"
AXES = ("shape", "finish", "palette", "type", "layout", "motion", "ui")
FAMILIES = {
    "direction": "Art directions",
    "movement": "Art and design movements",
    "illustration": "Illustration and print media",
    "photo-film": "Photography and film looks",
    "animation": "Motion languages",
    "ui": "Interface languages",
    "render": "3D and game rendering",
    "world": "Worlds and genres",
    "type": "Typographic voices",
}


def words(text):
    raw = unicodedata.normalize("NFKD", text.lower().replace("đ", "d"))
    return set(re.findall("[a-z0-9-]+", "".join(c for c in raw if not unicodedata.combining(c))))


def load():
    catalog = {}
    for path in sorted(STYLES_DIR.glob("*.json")):
        if path.stem not in FAMILIES:      # part files from parallel authoring are not part of the catalog
            continue
        for row in json.loads(path.read_text(encoding="utf8")):
            catalog[row["id"]] = row
    return catalog


def flatten(style):
    """Record with its axes promoted to top-level keys: the shape the explore plans always had."""
    out = {k: v for k, v in style.items() if k != "axes"}
    out.update(style["axes"])
    return out


def compact(style):
    return {"id": style["id"], "name": style["name"], "label_vi": style["label_vi"], "family": style["family"],
            "media": style["media"], "mood": style["mood"], "idea": style["idea"], "palette": style["axes"]["palette"]}


def haystack(style):
    return " ".join(str(v) for v in (style["name"], style["label_vi"], style["family"], style["idea"],
                                     *style.get("aliases", []), *style["mood"], *style["signatures"]))


def search(catalog, query="", family=None, media=None, limit=20):
    tokens = words(query)
    found = []
    for style in catalog.values():
        if family and style["family"] != family:
            continue
        if media and not set(media) & set(style["media"]):
            continue
        target = words(haystack(style))
        score = len(tokens & target) if tokens else 0
        if tokens and not tokens <= target:
            continue
        found.append((score, style["id"]))
    if tokens and not found and " " in query.strip():
        # "bau haus", "de stijl": a name typed with a space is one word in the catalog
        compact = "".join(sorted(tokens))
        found = [(1, s["id"]) for s in catalog.values()
                 if (not family or s["family"] == family) and (not media or set(media) & set(s["media"]))
                 and any(w.startswith(compact) for w in words(haystack(s)))]
    found.sort(key=lambda hit: (-hit[0], hit[1]))
    return [catalog[i] for _, i in found[:limit]]

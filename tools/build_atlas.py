#!/usr/bin/env python3
"""Build skills/motion-atelier/assets/atlas.html from the style catalog, the specimen recipes and the template.

  python3 tools/build_atlas.py
Standard library only. The atlas embeds the catalog records (so the detail dialog works offline), a specimen
recipe per style and the fonts already bundled in gallery.html (Fontsource, SIL Open Font License).
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "motion-atelier"
ASSETS = SKILL / "assets"
FAMILIES = {
    "direction": "Art directions", "movement": "Art and design movements", "illustration": "Illustration and print media",
    "photo-film": "Photography and film looks", "animation": "Motion languages", "ui": "Interface languages",
    "render": "3D and game rendering", "world": "Worlds and genres", "type": "Typographic voices",
}
KEEP = ("id", "name", "label_vi", "family", "media", "mood", "idea", "origin", "signatures", "avoid", "axes", "make", "pairs", "aliases")


def load_styles():
    rows = []
    for path in sorted((ASSETS / "styles").glob("*.json")):
        if path.stem not in FAMILIES:
            continue
        rows += json.loads(path.read_text(encoding="utf8"))
    return rows


def fonts():
    gallery = (ASSETS / "gallery.html").read_text(encoding="utf8")
    rules = re.findall(r"@font-face\{[^}]*\}", gallery)
    wanted = []
    for fam, weight in (("Book", "500"), ("Narrow", "700"), ("Viet", "500"), ("Viet", "700")):
        for vietnamese in (False, True):
            for r in rules:
                if f"font-family:{fam};font-weight:{weight};" in r and ("U+1EA0" in r) == vietnamese:
                    wanted.append(r.replace("font-display", "font-display"))
                    break
            else:
                sys.exit(f"font rule missing: {fam} {weight} vietnamese={vietnamese}")
    return "\n".join(wanted)


def js(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


def render(allow_missing=False):
    styles = load_styles()
    specimens = json.loads((ROOT / "tools" / "specimens.json").read_text(encoding="utf8"))
    missing = [s["id"] for s in styles if s["id"] not in specimens]
    if missing and not allow_missing:
        sys.exit("No specimen recipe for: " + ", ".join(missing))
    html = (ROOT / "tools" / "atlas_template.html").read_text(encoding="utf8")
    html = html.replace("__FONTS__", fonts())
    html = html.replace("__STYLES__", js([{k: s.get(k) for k in KEEP if s.get(k) is not None} for s in styles]))
    html = html.replace("__SPECIMENS__", js({k: v for k, v in specimens.items() if k != "_comment"}))
    html = html.replace("__FAMILIES__", js(FAMILIES))
    html = html.replace("__COUNT__", str(len(styles)))
    return html, len(styles)


def main():
    html, count = render("--allow-missing" in sys.argv)
    (ASSETS / "atlas.html").write_text(html, encoding="utf8")
    print(f"atlas.html: {count} styles, {len(html) // 1024} KB")


if __name__ == "__main__":
    main()

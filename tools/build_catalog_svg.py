#!/usr/bin/env python3
"""Write docs/catalog.svg, the colour index used by both READMEs: one tile per style.

A tile is the style's ground colour, its name in the palette colour that contrasts best,
and its palette as a strip. Styles run family by family (the order of the catalog), then by
name. Rebuild after changing the catalog:  python3 tools/build_catalog_svg.py
"""
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STYLES = ROOT / "skills" / "motion-atelier" / "assets" / "styles"
FAMILIES = ("direction", "movement", "illustration", "type", "ui", "animation", "render", "photo-film", "world")
COLS, TILE_W, TILE_H, GAP, PAD = 10, 118, 30, 3, 2
FONT = "Verdana,Geneva,'DejaVu Sans',sans-serif"
MAX_TITLE = 17


def luminance(hex_color):
    def lin(c):
        c /= 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return sum(w * lin(int(hex_color[i:i + 2], 16)) for w, i in zip((0.2126, 0.7152, 0.0722), (1, 3, 5)))


def contrast(a, b):
    la, lb = luminance(a), luminance(b)
    return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)


def esc(text):
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def styles():
    rows = []
    for family in FAMILIES:
        path = STYLES / f"{family}.json"
        if path.is_file():
            rows += sorted(json.loads(path.read_text(encoding="utf8")), key=lambda r: r["name"].lower())
    return rows


def render():
    rows = styles()
    grid_rows = math.ceil(len(rows) / COLS)
    width = COLS * TILE_W + (COLS - 1) * GAP + 2 * PAD
    height = grid_rows * TILE_H + (grid_rows - 1) * GAP + 2 * PAD
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" '
           f'role="img" aria-label="Colour index of {len(rows)} styles">',
           f"<title>Colour index of {len(rows)} styles, one tile each: ground, name, palette</title>",
           f'<rect width="{width}" height="{height}" fill="#F3EFE6"/>']
    for i, style in enumerate(rows):
        x = PAD + (i % COLS) * (TILE_W + GAP)
        y = PAD + (i // COLS) * (TILE_H + GAP)
        palette = style["axes"]["palette"]
        ground = palette[0]
        ink = max(palette[1:], key=lambda c: contrast(c, ground))
        out.append(f'<rect x="{x}" y="{y}" width="{TILE_W}" height="{TILE_H}" fill="{ground}"/>')
        out.append(f'<rect x="{x}" y="{y}" width="{TILE_W}" height="{TILE_H}" fill="none" stroke="{ink}" stroke-opacity=".3"/>')
        name = style["name"]
        fit = f' textLength="{TILE_W - 12}" lengthAdjust="spacingAndGlyphs"' if len(name) > MAX_TITLE else ""
        out.append(f'<text x="{x + 6}" y="{y + 15}" font-family="{FONT}" font-size="11.5" font-weight="600" fill="{ink}"{fit}>{esc(name)}</text>')
        seg = (TILE_W - 12) / len(palette)
        for j, color in enumerate(palette):
            out.append(f'<rect x="{x + 6 + j * seg:.1f}" y="{y + TILE_H - 9}" width="{seg:.1f}" height="4" fill="{color}"/>')
    out.append("</svg>")
    return "\n".join(out) + "\n"


def main():
    path = ROOT / "docs" / "catalog.svg"
    text = render()
    path.write_text(text, encoding="utf8")
    print(f"{path.relative_to(ROOT)}: {len(styles())} styles, {len(text.encode('utf8')) // 1024} KB")


if __name__ == "__main__":
    main()

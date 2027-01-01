#!/usr/bin/env python3
"""Colour tools: WCAG contrast, palette audits and scheme generation. Standard library only; offline.

  python palette.py ink '#0C2B33' '#F4EBDD' '#E8552F'      contrast of each foreground on a background
  python palette.py check '#15272D' '#43645D' '#FAE7C3' '#F88030'
                                                            audit a palette (value range, harmony, indistinct pairs)
  python palette.py scheme '#1F6B66' --kind complementary    derive a harmony from one colour
  python palette.py mix '#1F6B66' '#F1E6D0' 0.18            mix two colours (0..1)
  python palette.py lum '#1F6B66'                            relative luminance (sRGB)
Accepts #RGB, #RRGGBB, rgb(), rgba(). Prints JSON.
"""
import argparse
import colorsys
import json
import math

import re
import sys

HEX = re.compile(r"^#?([0-9a-f]{3}|[0-9a-f]{6})$", re.I)
RGB = re.compile(r"^rgba?\(\s*([\d.]+)\s*[,/\s]\s*([\d.]+)\s*[,/\s]\s*([\d.]+)", re.I)
AI_HUES = (232, 292)   # indigo–violet band of generated gradients


def parse(token):
    t = token.strip()
    m = HEX.match(t)
    if m:
        h = m.group(1)
        if len(h) == 3:
            h = "".join(c * 2 for c in h)
        return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))
    m = RGB.match(t)
    if m:
        return tuple(max(0, min(255, round(float(v)))) for v in m.groups())
    raise ValueError(f"Not a colour: {token!r}")


def to_hex(rgb):
    return "#" + "".join(f"{max(0, min(255, round(c))):02X}" for c in rgb)


def hsl(rgb):
    h, l, s = colorsys.rgb_to_hls(*(c / 255 for c in rgb))
    return {"h": round(h * 360) % 360, "s": round(s, 3), "l": round(l, 3)}


def lum(rgb):
    def lin(c):
        c /= 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = rgb
    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)


def contrast(a, b):
    la, lb = lum(a), lum(b)
    return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)


def verdict(ratio):
    if ratio >= 7:
        return "AAA"
    if ratio >= 4.5:
        return "AA"
    if ratio >= 3:
        return "large text / UI only"
    return "fails"


def hue_distance(a, b):
    d = abs(a - b) % 360
    return min(d, 360 - d)


def clusters(hues):
    """Circular clustering: consecutive hues belong together unless separated by 40 degrees or more."""
    if not hues:
        return []
    hs = sorted(hues)
    if len(hs) == 1 or 360 - (hs[-1] - hs[0]) < 40 and (hs[-1] - hs[0]) < 40:
        return [hs]
    groups = [[hs[0]]]
    for prev, h in zip(hs, hs[1:]):
        (groups.append([h]) if h - prev >= 40 else groups[-1].append(h))
    if hue_distance(hs[-1], hs[0]) < 40 and len(groups) > 1:
        groups[0] = groups[-1] + groups[0]
        groups.pop()
    return groups


def centers(groups):
    out = []
    for g in groups:
        x = sum(math.cos(h * math.pi / 180) for h in g)
        y = sum(math.sin(h * math.pi / 180) for h in g)
        out.append(round((math.atan2(y, x) * 180 / math.pi)) % 360)
    return out


def harmony(colours):
    """Name the harmony from the chromatic colours' hues."""
    hues = [hsl(c)["h"] for c in colours if hsl(c)["s"] >= 0.15 and 0.08 < hsl(c)["l"] < 0.92]
    groups = clusters(hues)
    n = len(groups)
    if n == 0:
        return "neutral"
    if n == 1:
        spread = max(hue_distance(a, b) for a in groups[0] for b in groups[0])
        return "monochrome" if spread <= 12 else "analogous"
    if n == 2:
        d = hue_distance(*centers(groups))
        return "complementary" if d >= 150 else ("analogous" if d <= 60 else "duotone")
    cs = sorted(centers(groups))
    gaps = [hue_distance(cs[i], cs[(i + 1) % n]) for i in range(n)]
    if n == 3:
        g = sorted(gaps)
        if abs(g[0] - 60) <= 25 and abs(g[1] - 150) <= 25:
            return "split-complementary"
        if all(abs(x - 120) <= 20 for x in gaps):
            return "triadic"
    if n == 4 and all(abs(x - 90) <= 20 for x in gaps):
        return "square"
    return "polychromatic"


def audit(colours):
    items = []
    for c in colours:
        c = parse(c)
        items.append({"hex": to_hex(c).lower(), "hsl": hsl(c), "luminance": round(lum(c), 4)})
    items.sort(key=lambda i: i["luminance"])
    lums = [i["luminance"] for i in items]
    notes = []
    if lums[-1] - lums[0] < 0.25:
        notes.append("Flat palette: the lightest and darkest colours are close in value, so nothing separates figure from ground. Add a true ink or a true paper.")
    if len(items) >= 2:
        grounds = {}
        for i in items:
            best = max((j for j in items if j is not i), key=lambda j: contrast(parse(i["hex"]), parse(j["hex"])))
            grounds[i["hex"]] = {"ink": best["hex"], "ratio": round(contrast(parse(i["hex"]), parse(best["hex"])), 2)}
        weak = [g for g, v in grounds.items() if v["ratio"] < 4.5]
        if weak:
            notes.append(f"No colour reaches 4.5:1 on {', '.join(weak)}; do not put body text there, or add an ink.")
    indistinct = [[a["hex"], b["hex"]] for a, b in zip(items, items[1:]) if abs(a["luminance"] - b["luminance"]) < 0.04
                  and hue_distance(a["hsl"]["h"], b["hsl"]["h"]) < 20 and abs(a["hsl"]["s"] - b["hsl"]["s"]) < 0.25]
    if indistinct:
        notes.append(f"Indistinct pairs {indistinct}: they read as the same colour at small size or in greyscale; merge them or separate them.")
    chromatic = [i for i in items if i["hsl"]["s"] >= 0.2 and 0.1 < i["hsl"]["l"] < 0.85]
    if len(chromatic) == len(items):
        notes.append("No neutral: every colour is saturated, so there is no quiet ground for text or rest. Add one paper or one ink.")
    violet = [i["hex"] for i in chromatic if AI_HUES[0] <= i["hsl"]["h"] <= AI_HUES[1]]
    if len(violet) >= 2:
        notes.append(f"Two or more indigo–violet accents ({violet}): this band is the default of generated designs; make sure the subject asked for it.")
    blue = [i["hex"] for i in chromatic if 215 <= i["hsl"]["h"] <= 240 and i["hsl"]["s"] >= 0.4]
    if blue and violet:
        notes.append(f"indigo-to-violet pair ({blue[0]} with {violet[0]}): the stock generated gradient; name a source for these colours or change them.")
    return {"colours": items, "value_range": round(lums[-1] - lums[0], 3), "harmony": harmony([parse(c) for c in colours]),
            "best_ink_per_ground": grounds if len(items) >= 2 else {}, "notes": notes}


def scheme(base, kind, count):
    h, l, s = colorsys.rgb_to_hls(*(c / 255 for c in parse(base)))
    offsets = {"mono": [0], "analogous": [-30, 0, 30], "complementary": [0, 180], "split": [0, 150, 210],
               "triadic": [0, 120, 240], "square": [0, 90, 180, 270], "tetradic": [0, 60, 180, 240]}[kind]
    out = []
    for i, off in enumerate(offsets):
        ll = l if kind == "mono" else max(0.12, min(0.82, l + (0.18 if i % 2 else -0.08)))
        ss = max(0.35, s) if kind != "mono" else s
        out.append(to_hex(tuple(round(255 * v) for v in colorsys.hls_to_rgb((h + off / 360) % 1, ll, ss))).lower())
    if kind == "mono":
        for step in (0.25, -0.25):
            ll = max(0.08, min(0.92, l + step))
            out.append(to_hex(tuple(round(255 * v) for v in colorsys.hls_to_rgb(h, ll, s))).lower())
    return {"kind": kind, "base": to_hex(parse(base)).lower(), "colours": out[:count],
            "note": "Generated hues are a starting point. Adjust lightness for text contrast and check with `palette.py check`."}


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    cmds = p.add_subparsers(dest="command", required=True)
    sub = cmds.add_parser("ink", help="Contrast of each foreground on a background")
    sub.add_argument("background")
    sub.add_argument("foreground", nargs="+")
    sub = cmds.add_parser("check", help="Audit a palette")
    sub.add_argument("colours", nargs="+")
    sub = cmds.add_parser("scheme", help="Derive a harmony from one colour")
    sub.add_argument("base")
    kinds = ("mono", "analogous", "complementary", "split", "triadic", "square", "tetradic")
    sub.add_argument("--kind", choices=kinds, default="complementary")
    sub = cmds.add_parser("mix", help="Mix two colours (0..1)")
    sub.add_argument("a")
    sub.add_argument("b")
    sub.add_argument("t", type=float)
    sub = cmds.add_parser("lum", help="Relative luminance (sRGB)")
    sub.add_argument("colour")
    a = p.parse_args()
    try:
        if a.command == "ink":
            bg = parse(a.background)
            out = {"background": to_hex(bg).lower(), "results": [
                {"foreground": to_hex(parse(f)).lower(), "ratio": round(contrast(parse(f), bg), 2),
                 "verdict": verdict(contrast(parse(f), bg))} for f in a.foreground]}
        elif a.command == "check":
            out = audit(a.colours)
        elif a.command == "lum":
            out = {a.colour: round(lum(parse(a.colour)), 4)}
        elif a.command == "mix":
            if not 0 <= a.t <= 1:
                raise ValueError("t must be between 0 and 1")
            x, y = parse(a.a), parse(a.b)
            out = {"hex": to_hex(tuple(round(x[i] + (y[i] - x[i]) * a.t) for i in range(3))).lower(), "t": a.t}
        else:
            out = scheme(a.base, a.kind, 6)
        print(json.dumps(out, ensure_ascii=False, indent=2))
    except ValueError as e:
        p.error(str(e))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Scan source files for the stock habits of generated design ("AI slop").

Tells live in assets/slop_tells.json. Standard library only; offline; nothing is executed
from the scanned files. Exit status: 1 when a high-severity tell is found (also medium with
--strict), 2 on a usage error. A finding is a question for the designer, not a verdict: a
motivated exception is allowed with `--allow id` or a comment `slop-ok: id, id` in the file.
"""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TELLS = json.loads((ROOT / "assets" / "slop_tells.json").read_text(encoding="utf8"))
EXTS = {".html", ".htm", ".css", ".scss", ".sass", ".less", ".js", ".jsx", ".ts", ".tsx", ".mjs",
        ".vue", ".svelte", ".astro", ".svg", ".md", ".mdx", ".txt", ".py", ".glsl", ".qml", ".kt", ".swift"}
SKIP_DIRS = {"node_modules", ".git", "dist", "build", ".next", ".nuxt", ".cache", "vendor",
             "__pycache__", "out", ".vercel", "coverage"}
MAX_BYTES = 2_000_000
BASE64_RUN = re.compile(r"[A-Za-z0-9+/=]{300,}")
EMOJI = re.compile("[\u2600-\u27BF\u2B00-\u2BFF\U0001F300-\U0001FAFF\U0001F900-\U0001F9FF]")
NAMED = {"black": (0, 0, 0), "white": (255, 255, 255), "red": (255, 0, 0), "green": (0, 128, 0),
         "blue": (0, 0, 255), "yellow": (255, 255, 0), "orange": (255, 165, 0), "purple": (128, 0, 128),
         "cyan": (0, 255, 255), "magenta": (255, 0, 255), "gray": (128, 128, 128), "grey": (128, 128, 128),
         "silver": (192, 192, 192), "navy": (0, 0, 128), "teal": (0, 128, 128), "olive": (128, 128, 0),
         "maroon": (128, 0, 0), "lime": (0, 255, 0), "aqua": (0, 255, 255), "fuchsia": (255, 0, 255)}


def compile_pattern(p):
    return EMOJI if p == "EMOJI" else re.compile(p, re.I)


def luminance(rgb):
    def lin(c):
        c /= 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = rgb
    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)


TOKEN = re.compile(r"rgba?\([^)]*\)|hsla?\([^)]*\)|#[0-9a-fA-F]{3,8}\b|[-+]?\d*\.?\d+(?:px|em|rem|%)?|[A-Za-z-]+")
LENGTH_TOKEN = re.compile(r"[-+]?\d*\.?\d+(?:px|em|rem|%)?")


def parse_color(token):
    """One colour token -> (rgb or None, alpha). rgb None means unknown (currentColor, a name we lack)."""
    low = token.strip().lower()
    if low in ("", "transparent", "none"):
        return None, 0.0
    m = re.match(r"rgba?\(([^)]*)\)", low)
    if m:
        parts = [p.strip() for p in m.group(1).split(",")]
        try:
            rgb = [float(p) * 255 if p.endswith("%") else float(p) for p in parts[:3]]
            return tuple(int(round(max(0, min(255, c)))) for c in rgb), (float(parts[3]) if len(parts) > 3 else 1.0)
        except ValueError:
            return None, 1.0
    if low.startswith("#"):
        h = low[1:]
        if len(h) in (3, 4):
            h = "".join(c * 2 for c in h[:3])
        if len(h) >= 6:
            return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)), 1.0
        return None, 1.0
    if low == "currentcolor":
        return None, 1.0
    if low in NAMED:
        return NAMED[low], 1.0
    return None, 1.0


def split_shadows(value):
    parts, depth, cur = [], 0, []
    for ch in value:
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
        if ch == "," and depth == 0:
            parts.append("".join(cur))
            cur = []
        else:
            cur.append(ch)
    parts.append("".join(cur))
    return [p for p in (s.strip() for s in parts) if p and p.lower() != "none"]


def glowing(value, blur_min, property_name):
    """Parse one shadow declaration; return the blurred coloured shadow's text if it glows."""
    for shadow in split_shadows(value):
        if "var(" in shadow or "calc(" in shadow:
            continue
        tokens = TOKEN.findall(shadow)
        lengths = [t for t in tokens if LENGTH_TOKEN.fullmatch(t)]
        if len(lengths) < 2:
            continue
        blur = float(re.sub(r"[^0-9.+-]", "", lengths[2])) if len(lengths) >= 3 else 0.0
        if blur < blur_min:
            continue
        colors = [t for t in tokens if t[0] in "#rh" or (re.fullmatch(r"[A-Za-z]+", t) and t.lower() not in ("inset", "outset"))]
        rgb, alpha = parse_color(colors[0]) if colors else (None, 1.0)
        if rgb is None:
            if alpha and blur >= blur_min * 2 and not any("transparent" in c for c in colors):
                return shadow
            continue
        if alpha >= 0.15 and luminance(rgb) >= 0.05:
            return shadow
    return None


def line_of(text, pos):
    return text.count("\n", 0, pos) + 1


def sample_line(text, pos):
    start = text.rfind("\n", 0, pos) + 1
    end = text.find("\n", pos)
    return text[start:(end if end >= 0 else len(text))].strip()[:120]


def custom_glow(kind, text, lines):
    out = []
    if kind == "glow_text":
        decls = [(m.start(), m.group(1)) for m in re.finditer(r"text-shadow\s*:\s*([^;}]+)", text)]
        for m in re.finditer(r"text-shadow-\[([^\]]+)\]", text):
            decls.append((m.start(), m.group(1).replace("_", " ")))
        for pos, value in decls:
            hit = glowing(value, 6, "text-shadow")
            if hit:
                out.append((line_of(text, pos), hit))
    else:
        decls = [(m.start(), m.group(1)) for m in re.finditer(r"(?<!text-)box-shadow\s*:\s*([^;}]+)", text)]
        for m in re.finditer(r"(?<![\w-])shadow-\[([^\]]+)\]", text):
            decls.append((m.start(), m.group(1).replace("_", " ")))
        for pos, value in decls:
            hit = glowing(value, 16, "box-shadow")
            if hit:
                out.append((line_of(text, pos), hit))
        for m in re.finditer(r"drop-shadow\(\s*([^)]+)\)", text):
            hit = glowing(m.group(1), 10, "drop-shadow")
            if hit:
                out.append((line_of(text, m.start()), hit))
    return out


def scan_file(path, allow):
    raw = path.read_bytes()
    if len(raw) > MAX_BYTES or b"\0" in raw[:8192]:
        return []
    text = raw.decode("utf8", errors="replace")
    allowed = set(allow)
    for m in re.finditer(r"slop-ok:\s*([a-z0-9-]+(?:\s*,\s*[a-z0-9-]+)*|\*)", text):
        if m.group(1) == "*":
            allowed.add("*")
        else:
            allowed.update(x.strip() for x in m.group(1).split(","))
    # Non-executable data blocks are data, not design decisions.
    text = re.sub(r"<script[^>]*type=[\"']application/json[\"'][^>]*>.*?</script>", "", text, flags=re.S | re.I)
    if "*" in allowed:
        return []
    lines = text.splitlines()
    found = []
    for tell in TELLS:
        if tell["id"] in allowed:
            continue
        hits = []
        if tell.get("custom"):
            hits = custom_glow(tell["custom"], text, lines)
        elif tell.get("all_of"):
            # Every group must match somewhere in the file; report the last group (the accent or effect).
            last = None
            for group in tell["all_of"]:
                last = next((m for pat in group for m in [compile_pattern(pat).search(text)] if m), None)
                if last is None:
                    break
            if last is not None:
                hits = [(line_of(text, last.start()), sample_line(text, last.start()))]
        elif tell.get("patterns"):
            total = 0
            if all(re.compile(n, re.I).search(text) for n in tell.get("near", [])):
                by_line = {}
                for n, line in enumerate(lines, 1):
                    if BASE64_RUN.search(line):      # embedded fonts or binary data, not authored code
                        continue
                    here = [m for pat in tell["patterns"] for m in compile_pattern(pat).finditer(line)]
                    total += len(here)
                    if here:
                        by_line[n] = line.strip()[:120]
                hits = sorted(by_line.items())   # one finding per line; count_min counts matches
            if total < tell.get("count_min", 1):
                hits = []
        for n, sample in hits:
            found.append({"file": str(path), "line": n, "id": tell["id"], "severity": tell["severity"],
                          "tell": tell["tell"], "sample": sample})
    return found


def iter_files(paths):
    for p in paths:
        if p.is_dir():
            for f in sorted(p.rglob("*")):
                if f.is_file() and f.suffix.lower() in EXTS and not (set(f.parts) & SKIP_DIRS):
                    yield f
        elif p.exists():
            yield p


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("paths", nargs="+", help="Files or directories to scan")
    p.add_argument("--allow", default="", help="Tell ids to accept for this project, comma separated")
    p.add_argument("--strict", action="store_true", help="Exit 1 on medium findings too")
    p.add_argument("--max", type=int, default=60, help="Maximum findings to print")
    a = p.parse_args()
    allow = [s.strip() for s in a.allow.split(",") if s.strip()]
    known = {t["id"] for t in TELLS}
    unknown = [s for s in allow if s not in known]
    if unknown:
        p.error("Unknown tell id(s): " + ", ".join(unknown) + ". Known: " + ", ".join(sorted(known)))
    files = list(iter_files([Path(x) for x in a.paths]))
    findings = []
    for f in files:
        findings += scan_file(f, allow)
    findings.sort(key=lambda f: ({"high": 0, "medium": 1, "low": 2}[f["severity"]], f["file"], f["line"]))
    counts = {}
    for f in findings:
        counts[f["id"]] = counts.get(f["id"], 0) + 1
    by_sev = {s: sum(1 for f in findings if f["severity"] == s) for s in ("high", "medium", "low")}
    blocking = by_sev["high"] + (by_sev["medium"] if a.strict else 0)
    print(json.dumps({"files_scanned": len(files), "by_severity": by_sev, "counts": counts,
                      "findings": findings[: a.max],
                      "tells": {t["id"]: {"severity": t["severity"], "why": t["why"], "instead": t["instead"]}
                                for t in TELLS if t["id"] in counts}}, ensure_ascii=False, indent=2))
    sys.exit(1 if blocking else 0)


if __name__ == "__main__":
    main()

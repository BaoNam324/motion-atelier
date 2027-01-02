"""Run from any directory. Standard library only:  python tests/check.py"""
import gzip
import importlib.util
import json
import os
import re
import struct
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "motion-atelier"
ASSETS = SKILL / "assets"
SCRIPTS = SKILL / "scripts"
GAME = json.loads((ASSETS / "game.json").read_text(encoding="utf8"))
TELLS = json.loads((ASSETS / "slop_tells.json").read_text(encoding="utf8"))
FAMILIES = {"direction": "Art directions", "movement": "Art and design movements", "illustration": "Illustration and print media",
            "photo-film": "Photography and film looks", "animation": "Motion languages", "ui": "Interface languages",
            "render": "3D and game rendering", "world": "Worlds and genres", "type": "Typographic voices"}
MEDIA = {"graphic", "ui", "motion", "3d", "type", "photo", "video", "game"}
AXES = ("shape", "finish", "palette", "type", "layout", "motion", "ui")
MINIMUM = {"direction": 14, "movement": 28, "illustration": 24, "photo-film": 16, "animation": 16, "ui": 24, "render": 14,
           "world": 14, "type": 12}


def styles_by_family():
    out = {}
    for path in sorted((ASSETS / "styles").glob("*.json")):
        if path.stem in FAMILIES:
            out[path.stem] = json.loads(path.read_text(encoding="utf8"))
    return out


def catalog():
    merged = {}
    for rows in styles_by_family().values():
        for row in rows:
            merged[row["id"]] = row
    return merged


def run(script, *args, env=None, stdin=None):
    e = {**os.environ, "PYTHONUTF8": "1"}
    if env:
        e.update(env)
    return subprocess.run([sys.executable, "-I", str(SCRIPTS / script), *args], env=e, text=True, encoding="utf8",
                          capture_output=True, input=stdin)


def call(script, *args, fail=False, home=None, status=None):
    p = run(script, *args, env={"XDG_DATA_HOME": home} if home else None)
    if status is not None:
        assert p.returncode == status, p.stdout + p.stderr
    elif fail:
        assert p.returncode == 2, p.stdout
    else:
        assert p.returncode == 0, p.stderr
    return json.loads(p.stdout) if p.stdout.strip() else None


def studio(*args, **kwargs):
    return call("studio.py", *args, **kwargs)


class Check(unittest.TestCase):
    def test_skill(self):
        skill = (SKILL / "SKILL.md").read_text(encoding="utf8")
        self.assertTrue(skill.startswith("---\nname: motion-atelier\ndescription: "))
        self.assertLess(len(skill.splitlines()), 500)
        self.assertLess(len(skill.split("---", 2)[1]), 1100)
        self.assertIn("Reply in the user's language", skill)
        for path in list(SKILL.rglob("*.md")) + list(ROOT.glob("*.md")):
            for href in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf8")):
                if not href.startswith(("https://", "#", "mailto:")):
                    self.assertTrue((path.parent / href.split("#")[0]).exists(), f"{path.name}: {href}")
        for name in ("styles.py", "studio.py", "lookup.py", "slop_audit.py", "palette.py", "prop_study.py"):
            self.assertTrue((SCRIPTS / name).is_file(), name)
        yaml = (SKILL / "agents" / "openai.yaml").read_text(encoding="utf8")
        self.assertIn('display_name: "Motion Atelier"', yaml)

    def test_catalog(self):
        ids = set()
        kinds = set()
        extra = set()
        with gzip.open(ASSETS / "catalog.jsonl.gz", "rt", encoding="utf8") as f:
            for i, line in enumerate(f, 1):
                row = json.loads(line)
                self.assertEqual(row["id"], f"UI26-{i:05}" if i <= 20000 else f"MX-{i-20000:04}")
                ids.add(row["id"])
                if i <= 20000:
                    kinds.add(row["archetype_id"])
                else:
                    extra.add(row["name"])
        self.assertEqual((len(ids), len(kinds), len(extra)), (21440, 42, 36))
        self.assertEqual(kinds, set(json.loads((ASSETS / "names.json").read_text(encoding="utf8"))))
        self.assertEqual(len(GAME), 20)
        for i, row in enumerate(GAME, 1):
            self.assertEqual(row["id"], f"GM-{i:02}")
            self.assertTrue(set(row["sources"]) < ids)
            self.assertTrue(row["test"] and row["reduced"])

    def test_styles(self):
        cat = catalog()
        description = (SKILL / "SKILL.md").read_text(encoding="utf8").split("---", 2)[1]
        promised = int(re.search(r"catalog of (\d+) real styles", description)[1])
        self.assertEqual(len(cat), promised, "SKILL.md description and catalog sizes differ")
        for fam, rows in styles_by_family().items():
            self.assertGreaterEqual(len(rows), MINIMUM[fam], fam)
            self.assertEqual({r["id"] for r in rows}, {cat[r["id"]]["id"] for r in rows})
        examples = []
        for sid, s in cat.items():
            self.assertRegex(sid, r"^[a-z0-9]+(-[a-z0-9]+)*$")
            self.assertEqual(s["family"], next(f for f, r in styles_by_family().items() if sid in {x["id"] for x in r}))
            for key in ("name", "label_vi", "origin", "idea"):
                self.assertTrue(isinstance(s[key], str) and s[key].strip(), f"{sid}: {key}")
            self.assertLessEqual(len(s["origin"]), 170, sid)
            self.assertLessEqual(len(s["idea"]), 240, sid)
            self.assertTrue(3 <= len(s["signatures"]) <= 5 and 2 <= len(s["avoid"]) <= 4 and 2 <= len(s["mood"]) <= 4, sid)
            self.assertTrue(s["media"] and set(s["media"]) <= MEDIA, sid)
            self.assertEqual(set(s["axes"]), set(AXES), sid)
            pal = s["axes"]["palette"]
            self.assertTrue(4 <= len(pal) <= 6 and all(re.fullmatch(r"#[0-9A-Fa-f]{6}", c) for c in pal), sid)
            for ax in AXES:
                if ax != "palette":
                    self.assertTrue(s["axes"][ax].strip(), f"{sid}: axes.{ax}")
            for p in s.get("pairs", []):
                self.assertIn(p, cat, f"{sid}: pairs '{p}'")
                self.assertNotEqual(p, sid)
            self.assertTrue(s.get("aliases"), sid)
            if s.get("example"):
                examples.append(s["example"])
                self.assertTrue((ASSETS / s["example"]).is_file())
        legacy = {r["id"] for r in styles_by_family()["direction"]}
        self.assertEqual(legacy, {"realistic", "fantasy", "comedy", "cartoon", "sci-fi", "sport", "craft", "minimal",
                                  "noir", "pixel", "low-poly", "cozy", "editorial", "ink"})
        self.assertEqual(len(set(examples)), 7)
        self.assertEqual(sum(1 for s in cat.values() if "example" in s), 7)

    def test_models(self):
        for s in catalog().values():
            if "example" not in s:
                continue
            data = (ASSETS / s["example"]).read_bytes()
            self.assertEqual(struct.unpack("<4sII", data[:12]), (b"glTF", 2, len(data)))
            size, kind = struct.unpack("<I4s", data[12:20])
            self.assertEqual(kind, b"JSON")
            doc = json.loads(data[20:20 + size])
            self.assertTrue(doc["meshes"] and doc["materials"] and doc["nodes"])
            self.assertFalse(doc.get("cameras"))
            self.assertFalse(any("uri" in item for item in doc["buffers"]))
            self.assertEqual((ASSETS / s["example"]).with_suffix(".png").read_bytes()[:8], b"\x89PNG\r\n\x1a\n")

    def test_search(self):
        self.assertEqual(call("lookup.py", "--scope", "game", "skin sung")["results"][0]["id"], "GM-18")
        self.assertEqual(call("lookup.py", "--scope", "game", "túi đồ")["results"][0]["id"], "GM-06")
        self.assertEqual(call("lookup.py", "--scope", "mx", "kien truc")["matches"], 1)
        self.assertEqual(call("lookup.py", "--scope", "mx", "kiến trúc", "--variants")["matches"], 40)
        self.assertEqual(call("lookup.py", "--id", "UI26-00001")["category"], "a2ui_dynamic_cards")
        self.assertEqual(call("lookup.py", "--id", "MX-1440")["period_ms"], 4800)
        call("lookup.py", "--id", "GM-99", "--scope", "game", fail=True)

    def test_studio(self):
        cat = catalog()
        listing = studio("styles", "--limit", "3")
        self.assertEqual((len(listing["results"]), listing["total"]), (3, len(cat)))
        self.assertEqual(sum(listing["families"].values()), len(cat))
        self.assertIn("bauhaus", [r["id"] for r in studio("styles", "--query", "bauhaus")["results"]])
        self.assertIn("bauhaus", [r["id"] for r in studio("styles", "--query", "bau haus", "--family", "movement")["results"]])
        for r in studio("styles", "--media", "ui", "--limit", "40")["results"]:
            self.assertIn("ui", r["media"])
        record = studio("style", "noir")
        self.assertEqual(record["id"], "noir")
        for ax in AXES:
            self.assertIn(ax, record)
        self.assertNotIn("axes", record)
        studio("style", "no-such-style", fail=True)

        concept = studio("explore", "Bản đồ thủy triều trên cánh diều", "--style", "comedy", "--blend", "realistic", "--axis", "finish")
        self.assertEqual(len({d["study"] for d in concept["directions"]}), 3)
        for d in concept["directions"]:
            self.assertEqual(d["base"], "comedy")
            self.assertEqual(d["finish"], cat["realistic"]["axes"]["finish"])
            self.assertEqual(d["shape"], cat["comedy"]["axes"]["shape"])
            self.assertEqual(d["secondary"], "realistic")
            self.assertEqual(d["adapted_dimension"], "finish")
        studio("explore", "đèn", "--blend", "fantasy", fail=True)
        studio("explore", "   ", fail=True)
        three = studio("explore", "Hộp nhạc", "--seed", "3")["directions"]
        self.assertEqual(len({d["family"] for d in three}), 3, "directions should come from three different families")
        self.assertEqual(studio("explore", "Hộp nhạc", "--seed", "3")["directions"], three)
        self.assertEqual(len(studio("explore", "Hộp nhạc", "--family", "ui")["directions"]), 3)
        spark = studio("spark", "Máy thu tiếng mưa", "--media", "ui,motion")
        self.assertEqual(len(spark["directions"]), 3)
        for d in spark["directions"]:
            self.assertNotEqual(d["base"], d["secondary"])
            self.assertIn(d["adapted_dimension"], AXES[2:] + AXES[:2])
        self.assertEqual((len(spark["derivation"]), len(spark["gate"])), (2, 6))
        self.assertTrue(spark["constraint"] and spark["shift"] and spark["source"])
        self.assertTrue(spark["forbidden"] and all(set(t) == {"id", "severity", "tell", "instead"} for t in spark["forbidden"]))
        self.assertTrue(all({"ui", "motion"} & set(next(x for x in TELLS if x["id"] == t["id"])["media"]) for t in spark["forbidden"]))

    def test_preferences(self):
        with tempfile.TemporaryDirectory(dir=ROOT / "tests") as home:
            def run_(*args, **kwargs):
                return studio(*args, home=home, **kwargs)
            profile = ["--profile", "mai", "--project", "sky"]
            other = ["--profile", "binh", "--project", "sky"]
            project = ["--profile", "mai", "--project", "city"]
            prompt = ["explore", "Hộp nhạc"]
            start = run_(*prompt)
            self.assertFalse(list(Path(home).iterdir()))
            first = start["directions"][0]["base"]
            target = next(k for k in catalog() if k not in [d["base"] for d in start["directions"]])
            index = run_("learn", target, "like", "--note", "Đường cong lớn", *profile)["saved"]
            voted = run_(*prompt, *profile)
            self.assertEqual(voted["directions"][0]["base"], target)
            self.assertEqual(voted["recent_feedback"][0]["note"], "Đường cong lớn")
            self.assertEqual(run_(*prompt, *other), start)
            self.assertEqual(run_(*prompt, *project), start)
            self.assertEqual(run_(*prompt), start)
            self.assertEqual(run_(*prompt, "--style", first, *profile)["directions"][0]["base"], first)
            self.assertEqual(run_("forget", str(index), *other)["deleted"], 0)
            self.assertEqual(run_("forget", str(index), *profile)["deleted"], 1)
            self.assertEqual(run_(*prompt, *profile), start)
            run_("learn", first, "dislike", *profile)
            self.assertNotIn(first, [d["base"] for d in run_(*prompt, *profile)["directions"]])
            run_("learn", "not-a-style", "like", *profile, fail=True)
            run_("learn", first, "like", "--note", "x" * 241, *profile, fail=True)

    def test_slop_audit(self):
        fixture = ROOT / "tests" / "fixtures"
        p = run("slop_audit.py", str(fixture / "sloppy.html"))
        self.assertEqual(p.returncode, 1)
        report = json.loads(p.stdout)
        counts = report["counts"]
        for tell in ("ai-purple-gradient", "placeholder-content", "gradient-text", "gradient-hero", "glow-text", "glow-shadow",
                     "blur-blob", "default-font", "transition-all", "default-ease", "pill-everything", "fade-up-everything",
                     "emoji-as-icon", "hype-copy", "dark-neon", "particle-soup", "bloom-overdrive", "step-chrome",
                     "three-cards", "dots-background", "bobbing-float", "invented-proof"):
            self.assertIn(tell, counts, tell)
        self.assertNotIn("glass-card", counts, "the slop-ok comment allows it in the fixture")
        self.assertTrue(all(f["sample"] and f["line"] > 0 for f in report["findings"]))
        self.assertEqual(set(report["tells"]), set(counts))
        glass = run("slop_audit.py", str(fixture / "glass.html"))
        self.assertEqual(json.loads(glass.stdout)["counts"], {"glass-card": 1})
        glass = run("slop_audit.py", str(fixture / "glass.html"), "--allow", "glass-card")
        self.assertEqual(json.loads(glass.stdout)["counts"], {})
        self.assertEqual(run("slop_audit.py", str(fixture / "glass.html"), "--allow", "nope").returncode, 2)
        clean = run("slop_audit.py", str(fixture / "crafted.html"), "--strict")
        self.assertEqual((clean.returncode, json.loads(clean.stdout)["findings"]), (0, []))
        # one comment may list several tells
        listed = (fixture / "allowed.html").read_text(encoding="utf8")
        self.assertEqual(run("slop_audit.py", str(fixture / "allowed.html")).returncode, 0)
        with tempfile.TemporaryDirectory() as tmp:
            plain = Path(tmp) / "allowed.html"
            plain.write_text(listed.replace("slop-ok: glass-card, hype-copy", "note: none"), encoding="utf8")
            self.assertEqual(set(json.loads(run("slop_audit.py", str(plain)).stdout)["counts"]), {"glass-card", "hype-copy", "invented-proof"})
        self.assertTrue(all({"id", "media", "severity", "tell", "why", "instead"} <= set(t) for t in TELLS))
        self.assertEqual({t["severity"] for t in TELLS}, {"high", "medium", "low"})

    def test_palette(self):
        ink = call("palette.py", "ink", "#FFFFFF", "#000000", "#767676")
        self.assertEqual([r["verdict"] for r in ink["results"]], ["AAA", "AA"])
        self.assertEqual(ink["results"][0]["ratio"], 21.0)
        self.assertEqual(call("palette.py", "ink", "#F1E6D0", "#C9461E")["results"][0]["verdict"], "large text / UI only")
        audit = call("palette.py", "check", "#667eea", "#764ba2", "#22d3ee", "#F5F5F5")
        self.assertTrue(any("indigo" in n for n in audit["notes"]))
        self.assertIn(audit["harmony"], {"polychromatic", "duotone", "triadic", "split-complementary"})
        flat = call("palette.py", "check", "#777777", "#808080", "#707070")
        self.assertTrue(any(n.startswith("Flat palette") for n in flat["notes"]))
        for kind, name in (("analogous", "analogous"), ("complementary", "complementary"), ("split", "split-complementary"),
                           ("triadic", "triadic"), ("square", "square"), ("mono", "monochrome")):
            colours = call("palette.py", "scheme", "#1F6B66", "--kind", kind)["colours"]
            self.assertEqual(call("palette.py", "check", *colours)["harmony"], name, kind)
        self.assertEqual(call("palette.py", "mix", "#000000", "#FFFFFF", "0.5")["hex"], "#808080")
        self.assertEqual(call("palette.py", "lum", "#FFFFFF")["#FFFFFF"], 1.0)
        call("palette.py", "ink", "#FFFFFF", "#12345G", fail=True)

    def test_atlas(self):
        atlas = (ASSETS / "atlas.html").read_text(encoding="utf8")
        cat = catalog()
        for sid in cat:
            self.assertIn(f'"id":"{sid}"', atlas)
        for token in ("__STYLES__", "__SPECIMENS__", "__FAMILIES__", "__FONTS__", "__COUNT__"):
            self.assertNotIn(token, atlas)
        self.assertEqual(atlas.count("data:font/woff2;base64,"), 8)
        self.assertIn(f"{len(cat)} phong cách", atlas)
        spec = importlib.util.spec_from_file_location("build_atlas", ROOT / "tools" / "build_atlas.py")
        build = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(build)
        self.assertEqual(build.render()[0], atlas, "atlas.html is out of date: run python3 tools/build_atlas.py")
        self.assertTrue(all(sid in json.loads((ROOT / "tools" / "specimens.json").read_text(encoding="utf8")) for sid in cat))
        self.assertEqual(run("slop_audit.py", str(ASSETS / "atlas.html"), "--strict").returncode, 0, "the atlas must pass its own audit")

    def test_bundle_and_repo(self):
        spec = importlib.util.spec_from_file_location("bundle", ROOT / "tools" / "bundle.py")
        bundle = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(bundle)
        text = (ROOT / "dist" / "motion-atelier.md").read_text(encoding="utf8")
        self.assertEqual(bundle.render(), text, "dist/motion-atelier.md is out of date: run python3 tools/bundle.py")
        cat = catalog()
        for sid in cat:
            self.assertIn(f"`{sid}`", text)
        self.assertIn("# Avoiding the generated look", text)
        svg_spec = importlib.util.spec_from_file_location("catalog_svg", ROOT / "tools" / "build_catalog_svg.py")
        catalog_svg = importlib.util.module_from_spec(svg_spec)
        svg_spec.loader.exec_module(catalog_svg)
        index = (ROOT / "docs" / "catalog.svg").read_text(encoding="utf8")
        self.assertEqual(catalog_svg.render(), index, "docs/catalog.svg is out of date: run python3 tools/build_catalog_svg.py")
        self.assertEqual(index.count('fill="none" stroke='), len(cat), "one tile per style")
        for readme in ("README.md", "README.vi.md"):
            self.assertIn("docs/catalog.svg", (ROOT / readme).read_text(encoding="utf8"))
        for name in ("AGENTS.md", "README.md", "README.vi.md", "NOTICE.md", "LICENSE"):
            self.assertTrue((ROOT / name).is_file(), name)
        for name in ("plugin.json", "marketplace.json"):
            self.assertEqual(json.loads((ROOT / ".claude-plugin" / name).read_text(encoding="utf8"))["name"], "motion-atelier")
        for readme, pattern in (("README.md", r"\*\*(\d+) real styles"), ("README.vi.md", r"\*\*(\d+) phong cách thực")):
            self.assertEqual(int(re.search(pattern, (ROOT / readme).read_text(encoding="utf8"))[1]), len(cat), readme)
        readme = (ROOT / "README.vi.md").read_text(encoding="utf8")
        self.assertIn(f"{len(TELLS)} dấu hiệu", readme)
        for readme in ("README.md", "README.vi.md"):
            body = (ROOT / readme).read_text(encoding="utf8").lower()
            for name in ("bauhaus", "cyberpunk", "risograph", "glassmorphism", "kinetic typography"):
                self.assertIn(name, body, readme)

    def test_repo_passes_own_audit(self):
        """The documentation, the atlas and the colour index quote the tells without tripping the audit.

        The offline library (gallery.html) is the user's original asset and predates the audit; it is not scanned here.
        The demo page (site/) is scanned with --strict: its one declared exception is the
        before/after specimen, which is built from the tells it names on purpose."""
        skill = ROOT / "skills" / "motion-atelier"
        paths = [ROOT / n for n in ("README.md", "README.vi.md", "NOTICE.md", "AGENTS.md", "CLAUDE.md")]
        paths += [skill / "SKILL.md", skill / "references", skill / "assets" / "atlas.html",
                  ROOT / "docs" / "catalog.svg", ROOT / "site"]
        p = run("slop_audit.py", *[str(x) for x in paths], "--strict")
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)


if __name__ == "__main__":
    unittest.main(verbosity=2)

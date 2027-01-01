"""Run from any directory. Standard library only."""
import gzip
import io
import json
import os
from pathlib import Path
import re
import struct
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "motion-atelier"
ASSETS = SKILL / "assets"
GAME = json.loads((ASSETS / "game.json").read_text(encoding="utf8"))
STYLES = json.loads((ASSETS / "styles.json").read_text(encoding="utf8"))


def call(script, *args, home=None, fail=False):
    env = {**os.environ, "PYTHONUTF8": "1"}
    if home:
        env["XDG_DATA_HOME"] = home
    p = subprocess.run([sys.executable, str(SKILL/"scripts"/script), *args], env=env,
                       text=True, encoding="utf8", capture_output=True)
    if fail:
        assert p.returncode == 2, p.stdout
    else:
        assert p.returncode == 0, p.stderr
        return json.loads(p.stdout)


def studio(*args, **kwargs):
    return call("studio.py", *args, **kwargs)


class Check(unittest.TestCase):
    def test_skill(self):
        skill = (SKILL/"SKILL.md").read_text(encoding="utf8")
        self.assertTrue(skill.startswith("---\nname: motion-atelier\ndescription: "))
        self.assertLess(len(skill.splitlines()), 500)
        for p in ROOT.rglob("*.md"):
            for href in re.findall(r"\]\(([^)]+)\)",p.read_text(encoding="utf8")):
                if not href.startswith(("https://","#")):
                    self.assertTrue((p.parent/href.split("#")[0]).is_file(), href)

    def test_catalog(self):
        ids=set()
        kinds=set()
        extra=set()
        with gzip.open(ASSETS/"catalog.jsonl.gz","rt",encoding="utf8") as f:
            for i, line in enumerate(f,1):
                row=json.loads(line)
                self.assertEqual(row["id"], f"UI26-{i:05}" if i<=20000 else f"MX-{i-20000:04}")
                ids.add(row["id"])
                if i<=20000:
                    kinds.add(row["archetype_id"])
                else:
                    extra.add(row["name"])
        self.assertEqual((len(ids),len(kinds),len(extra)), (21440,42,36))
        self.assertEqual(kinds,set(json.loads((ASSETS/"names.json").read_text(encoding="utf8"))))
        self.assertEqual(len(GAME),20)
        for i,row in enumerate(GAME,1):
            self.assertEqual(row["id"],f"GM-{i:02}")
            self.assertTrue(set(row["sources"]) < ids)
            self.assertTrue(row["test"] and row["reduced"])

    def test_search(self):
        self.assertEqual(call("lookup.py","--scope","game","skin sung")["results"][0]["id"],"GM-18")
        self.assertEqual(call("lookup.py","--scope","game","túi đồ")["results"][0]["id"],"GM-06")
        self.assertEqual(call("lookup.py","--scope","mx","kien truc")["matches"],1)
        self.assertEqual(call("lookup.py","--scope","mx","kiến trúc","--variants")["matches"],40)
        self.assertEqual(call("lookup.py","--id","UI26-00001")["category"],"a2ui_dynamic_cards")
        self.assertEqual(call("lookup.py","--id","MX-1440")["period_ms"],4800)
        call("lookup.py","--id","GM-99","--scope","game",fail=True)

    def test_new_subject(self):
        subject="Bản đồ thủy triều trên cánh diều"
        self.assertEqual(call("lookup.py",subject)["matches"],0)
        concept=studio("explore",subject,"--style","comedy","--blend","realistic","--axis","finish")
        self.assertEqual(len({d["study"] for d in concept["directions"]}),3)
        for d in concept["directions"]:
            self.assertEqual(d["finish"], STYLES["realistic"]["finish"])
            self.assertEqual(d["shape"],STYLES["comedy"]["shape"])
        studio("explore",subject,"--blend","fantasy",fail=True)

    def test_preferences(self):
        with tempfile.TemporaryDirectory(dir=ROOT/"tests") as home:
            def run(*args):
                return studio(*args,home=home)
            profile=["--profile","mai","--project","sky"]
            other=["--profile","binh","--project","sky"]
            project=["--profile","mai","--project","city"]
            prompt=["explore","Hộp nhạc"]
            start=run(*prompt)
            self.assertFalse(list(Path(home).iterdir()))
            first=start["directions"][0]["base"]
            target=next(k for k in STYLES if k not in [d["base"] for d in start["directions"]])
            index=run("learn",target,"like","--note","Đường cong lớn",*profile)["saved"]
            voted=run(*prompt,*profile)
            self.assertEqual(voted["directions"][0]["base"],target)
            self.assertEqual(voted["recent_feedback"][0]["note"],"Đường cong lớn")
            self.assertEqual(run(*prompt,*other),start)
            self.assertEqual(run(*prompt,*project),start)
            self.assertEqual(run(*prompt),start)
            self.assertEqual(run(*prompt,"--style",first,*profile)["directions"][0]["base"],first)
            self.assertEqual(run("forget",str(index),*other)["deleted"],0)
            self.assertEqual(run("forget",str(index),*profile)["deleted"],1)
            self.assertEqual(run(*prompt,*profile),start)
            run("learn",first,"dislike",*profile)
            self.assertNotIn(first,[d["base"] for d in run(*prompt,*profile)["directions"]])

    def test_models(self):
        self.assertEqual(len(STYLES),14)
        examples=[s["example"] for s in STYLES.values() if "example" in s]
        self.assertEqual(len(set(examples)),7)
        for name in examples:
            mesh=ASSETS/name
            data=mesh.read_bytes()
            self.assertEqual(struct.unpack("<4sII",data[:12]),(b"glTF",2,len(data)))
            size,kind=struct.unpack("<I4s",data[12:20])
            self.assertEqual(kind,b"JSON")
            doc=json.loads(data[20:20+size])
            self.assertTrue(doc["meshes"] and doc["materials"] and doc["nodes"])
            self.assertFalse(doc.get("cameras"))
            self.assertFalse(any("uri" in item for item in doc["buffers"]))
            self.assertEqual(mesh.with_suffix(".png").read_bytes()[:8],b"\x89PNG\r\n\x1a\n")


if __name__=="__main__":
    unittest.main(verbosity=2)

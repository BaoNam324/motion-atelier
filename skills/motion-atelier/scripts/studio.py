#!/usr/bin/env python3
"""Explore styles and rank them by explicit feedback. No network or third-party dependencies."""
import argparse
from contextlib import closing
import json
import os
from pathlib import Path
import random
import sqlite3

ROOT = Path(__file__).resolve().parents[1]
STYLES = json.loads((ROOT / "assets" / "styles.json").read_text(encoding="utf8"))
DB = Path(os.environ.get("XDG_DATA_HOME") or Path.home()/".local"/"share") / "motion-atelier" / "taste.sqlite3"
STUDIES = [
    ("structure", "Design around a support, hinge or path. Draw one continuous line from the user's action to the result. Remove every decorative element for the first pass."),
    ("negative space", "Start with a deliberate void. Frame the focal point on two sides, open the third edge toward the next action. Test the cutout at thumbnail size."),
    ("inversion", "Reverse one expected proportion. Keep the interaction familiar and shift visual weight toward a surprising detail. Test recognition before adding labels."),
    ("modularity", "Choose one repeating unit. Vary spacing and scale to identify the active module. Keep the count low enough to recognize at a glance."),
    ("gesture", "Build around a single sweeping gesture from resting point to destination. Break the rhythm once at the primary action, then leave a quiet area."),
    ("contrast", "Silhouette two opposing masses. Assign them different functions and surface responses. Use a third small connector to tell how the two interact.")
]


def preferences(profile, project):
    if not profile or not DB.is_file():
        return []
    with closing(sqlite3.connect(DB)) as db:
        if not db.execute("SELECT name FROM sqlite_master WHERE name='events'").fetchone():
            return []
        db.row_factory = sqlite3.Row
        rows = db.execute("SELECT id, style, vote, note FROM events WHERE profile=? AND project=? ORDER BY id",
                          (profile, project))
        return [dict(row) for row in rows]


def update(a):
    if a.command == "forget" and not DB.is_file():
        return {"deleted": 0}
    DB.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    with closing(sqlite3.connect(DB)) as db, db:
        if os.name == "posix":
            DB.chmod(0o600)
        db.execute("""CREATE TABLE IF NOT EXISTS events(
            id INTEGER PRIMARY KEY AUTOINCREMENT, profile TEXT, project TEXT,
            style TEXT, vote INTEGER CHECK(vote IN(-1,1)), note TEXT)""")
        if a.command == "forget":
            result = db.execute("DELETE FROM events WHERE id=? AND profile=? AND project=?",
                                (a.id, a.profile, a.project))
            return {"deleted": result.rowcount}
        saved = db.execute("INSERT INTO events(profile,project,style,vote,note) VALUES(?,?,?,?,?)",
                           (a.profile,a.project,a.style,1 if a.vote=="like" else -1,a.note.strip()))
        return {"saved":saved.lastrowid, "style":a.style, "vote":a.vote}


def explore(a, events):
    rng = random.Random(a.subject.casefold().strip()+"|"+str(a.seed))
    weights = dict.fromkeys(STYLES,0)
    for event in events:
        if event["style"] in weights:
            weights[event["style"]] += event["vote"]
    ranked = list(STYLES)
    rng.shuffle(ranked)
    ranked.sort(key=weights.get, reverse=True)
    styles = [a.style]*3 if a.style else ranked[:3]
    studies = rng.sample(STUDIES,3)
    plans=[]
    for style,(label,exercise) in zip(styles,studies):
        base = STYLES[style]
        plan = {"base":style, "study":label, "exercise":exercise, "shape":base["shape"],
                "finish":base["finish"], "palette":base["palette"], "ui":base["ui"],
                "motion":base["motion"]}
        if a.blend:
            plan.update(secondary=a.blend, adapted_dimension=a.axis)
            plan[a.axis]=STYLES[a.blend][a.axis]
        if base.get("example"):
            plan["study_file"]="assets/"+base["example"]
        plans.append(plan)
    return {"subject":a.subject, "seed":a.seed, "directions":plans,
            "feedback_count":len(events),"recent_feedback":events[-6:],
            "ranking_signals":{k:v for k,v in weights.items() if v}}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    cmds=p.add_subparsers(dest="command",required=True)
    cmds.add_parser("styles",help="Print the full style library.")
    for cmd in ("explore","learn","history","forget"):
        sub=cmds.add_parser(cmd)
        sub.add_argument("--profile",required=cmd!="explore")
        sub.add_argument("--project",required=cmd!="explore")
        if cmd=="explore":
            sub.add_argument("subject")
            sub.add_argument("--style",choices=STYLES)
            sub.add_argument("--blend",choices=STYLES)
            sub.add_argument("--axis",choices=("shape","finish","palette","ui","motion"),default="finish")
            sub.add_argument("--seed",default=0,type=int)
        elif cmd=="learn":
            sub.add_argument("style",choices=STYLES)
            sub.add_argument("vote",choices=("like","dislike"))
            sub.add_argument("--note",default="")
        elif cmd=="forget":
            sub.add_argument("id",type=int)
    a=p.parse_args()
    if a.command=="styles":
        output=STYLES
    else:
        if bool(a.profile)!=bool(a.project) or any(s is not None and not s.strip() for s in [a.profile,a.project]):
            p.error("Select a non-empty profile and project together.")
        if a.command=="explore":
            if a.blend and (not a.style or a.style==a.blend):
                p.error("Choose a different base --style when blending.")
            if not a.subject.strip():
                p.error("A subject is required.")
            output=explore(a,preferences(a.profile,a.project))
        elif a.command=="history":
            output=preferences(a.profile,a.project)
        else:
            if len(getattr(a,"note",""))>240:
                p.error("Keep the note under 241 characters.")
            output=update(a)
    print(json.dumps(output,ensure_ascii=False,indent=2))


if __name__=="__main__":
    main()

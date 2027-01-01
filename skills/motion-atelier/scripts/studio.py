#!/usr/bin/env python3
"""Motion Atelier studio: style catalog lookup, direction finder, creativity spark and opt-in taste memory.
Standard library only; no network; nothing from the catalog is executed.

  python studio.py styles [--family F] [--query "menu"] [--media ui,motion] [--limit N]   list styles (compact)
  python studio.py style <id>                                                              one full record
  python studio.py explore "<subject>" [--style ID] [--family F] [--blend ID --axis AX] [--seed N]
                                                                                           three directions to develop
  python studio.py spark "<subject>" [--media ui,motion,3d] [--seed N]                   brief-breaking constraints
  python studio.py learn <style> like|dislike --profile P --project Q [--note ...]      opt-in feedback
  python studio.py history --profile P --project Q      / forget <id> --profile P --project Q
"""
import argparse
import json
import os
import random
import sqlite3
import sys
from contextlib import closing
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))   # sibling module, also under python -I
import styles  # noqa: E402

STYLES = styles.load()
AXES = styles.AXES
ROOT = Path(__file__).resolve().parents[1]
DB = Path(os.environ.get("XDG_DATA_HOME") or Path.home() / ".local" / "share") / "motion-atelier" / "taste.sqlite3"
TELLS = json.loads((ROOT / "assets" / "slop_tells.json").read_text(encoding="utf8"))
STUDIES = [
    ("structure", "Design around a support, hinge or path. Draw one continuous line from the user's action to the result. Remove every decorative element for the first pass."),
    ("negative space", "Start with a deliberate void. Frame the focal point on two sides, open the third edge toward the next action. Test the cutout at thumbnail size."),
    ("inversion", "Reverse one expected proportion. Keep the interaction familiar and shift visual weight toward a surprising detail. Test recognition before adding labels."),
    ("modularity", "Choose one repeating unit. Vary spacing and scale to identify the active module. Keep the count low enough to recognize at a glance."),
    ("gesture", "Build around a single sweeping gesture from resting point to destination. Break the rhythm once at the primary action, then leave a quiet area."),
    ("contrast", "Silhouette two opposing masses. Assign them different functions and surface responses. Use a third small connector to tell how the two interact."),
    ("scale", "Make one element ten times larger or as small as a stamp; keep the function. The tension between the two sizes is the design."),
    ("sequence", "Draw three frames: before, the decision, after. If the middle frame does not explain the change, the design is not finished."),
    ("reduction", "Remove material, texture and light. What remains must still read; add back only what carries meaning."),
    ("translation", "Take one rule from another field: signage, packaging, a ticket, a measuring tool. Apply its logic and leave its branding behind."),
    ("distance", "Design for recognition at three metres and a reward at thirty centimetres; both must exist."),
    ("witness", "Ask what a stranger would photograph here, and make that the focal point."),
]
DERIVATIONS = [
    ("palette", "Name five real things from the subject's world (materials, packaging, light, a place) and sample their colours before choosing any."),
    ("type", "Find the lettering the subject already has: stencils on crates, the engraving on a tool, a ticket, a signboard. Borrow its logic (weight, case, width), not the font file."),
    ("material", "Decide the one material the thing is really made of and let it set roughness, edges and weight, in 2D as in 3D."),
    ("era", "Pick the decade the subject's audience would trust and take one convention from it (a corner radius, a grid, an easing) instead of today's default."),
    ("place", "Set the scene in one specific place at one hour; the light and the clutter come from there."),
    ("ritual", "Find the gesture people already make with this thing (tearing, pouring, tapping, folding) and let the motion echo it."),
]
CONSTRAINTS = [
    "Two materials and one accent colour; everything else is a neutral of the ground.",
    "One type family, two weights, three sizes. No italics, no gradient text.",
    "No rounded corners except where a hand touches.",
    "Remove three things after the first draft; each removal must be explained by function.",
    "Motion only on state change; nothing loops; reduce-motion keeps every state readable.",
    "The design must still read in greyscale at 96 px wide.",
    "No gradients: flat colour, texture from the subject (paper, weave, grain), light as shape.",
    "One dominant shape repeated at three scales (large, medium, small); nothing else competes.",
    "Text in one column of 38–60 characters; the images do the rest of the talking.",
    "A stranger can say what it is within one second; a user finds one delight within five.",
    "Nothing centred: everything aligned to one axis, the composition deliberately asymmetric.",
    "Hierarchy by value first: three greys before any colour.",
]
SHIFTS = [
    "Change the era by fifty years in either direction.",
    "Change the scale: design it as a postage stamp, then as a billboard.",
    "Change the budget: make it a photocopied zine, then a luxury catalogue.",
    "Change the point of view: design it from the maintenance worker's side, not the customer's.",
    "Change the medium: would this work as signage, as packaging, as an instrument panel?",
    "Change the speed: what if the user has two seconds? Two days?",
    "Invert one expectation: the least important element becomes the hero.",
    "Change the weather or the hour: noon glare, humid dusk, a blackout.",
    "Take away the colour: solve it in ink on paper first.",
]
SOURCES = ["transit signage", "pharmaceutical leaflet", "seed catalogue", "train timetable", "museum label",
           "postage stamp", "field guide", "recipe card", "ship manifest", "cinema ticket", "textile pattern",
           "tool engraving", "ledger", "stadium scoreboard", "passport page", "appliance control panel"]
GATE = [
    "Write down what a typical AI would produce for this brief. If the plan matches it, apply one shift before building.",
    "Name the one decision a viewer notices first. If there is none, there is no design yet.",
    "Does the palette come from the subject, or from the last thing seen?",
    "Which element is decoration only? Remove it or give it a job.",
    "Does it still read in greyscale, at 96 px, with motion off?",
    "Is the style earned by a reason in the brief, or applied as a skin?",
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
                           (a.profile, a.project, a.style, 1 if a.vote == "like" else -1, a.note.strip()))
        return {"saved": saved.lastrowid, "style": a.style, "vote": a.vote}


def plan(base_id, study, a):
    label, exercise = study
    base = styles.flatten(STYLES[base_id])
    out = {"base": base_id, "name": base["name"], "label_vi": base["label_vi"], "family": base["family"],
           "idea": base["idea"], "signatures": base["signatures"], "avoid": base["avoid"],
           "study": label, "exercise": exercise}
    for ax in AXES:
        out[ax] = base[ax]
    if a.blend:
        out.update(secondary=a.blend, adapted_dimension=a.axis)
        out[a.axis] = STYLES[a.blend]["axes"][a.axis]
    if base.get("example"):
        out["study_file"] = "assets/" + base["example"]
    return out


def pick_three(rng, weights, family):
    ids = [i for i in STYLES if not family or STYLES[i]["family"] == family]
    order = list(ids)
    rng.shuffle(order)
    ranked = sorted(order, key=lambda i: -weights.get(i, 0))
    liked = [i for i in ranked if weights.get(i, 0) >= 0]
    ranked = liked or ranked
    if family:
        return ranked[:3]
    picks = [ranked[0]]
    for i in ranked[1:]:
        if all(STYLES[i]["family"] != STYLES[p]["family"] for p in picks):
            picks.append(i)
        if len(picks) == 3:
            return picks
    # Few families available: fill with the next best ranked styles.
    return ranked[:3]


def explore(a, events):
    rng = random.Random(a.subject.casefold().strip() + "|" + str(a.seed))
    weights = dict.fromkeys(STYLES, 0)
    for event in events:
        if event["style"] in weights:
            weights[event["style"]] += event["vote"]
    studies = rng.sample(STUDIES, 3)
    if a.style:
        picks = [a.style] * 3
    else:
        picks = pick_three(rng, weights, a.family)
    return {"subject": a.subject, "seed": a.seed,
            "directions": [plan(p, s, a) for p, s in zip(picks, studies)],
            "feedback_count": len(events), "recent_feedback": events[-6:],
            "ranking_signals": {k: v for k, v in weights.items() if v}}


def forbidden(media):
    picks = []
    for tell in TELLS:
        if not media or set(media) & set(tell["media"]):
            picks.append({"id": tell["id"], "severity": tell["severity"], "tell": tell["tell"], "instead": tell["instead"]})
    rank = {"high": 0, "medium": 1, "low": 2}
    return sorted(picks, key=lambda t: (rank[t["severity"]], t["id"]))


def spark(a):
    rng = random.Random(a.subject.casefold().strip() + "|spark|" + str(a.seed))
    groups = {}
    for sid, style in STYLES.items():
        groups.setdefault(style["family"], []).append(sid)
    directions = []
    for _ in range(3):
        if len(groups) > 1:
            fa, fb = rng.sample(sorted(groups), 2)
            base, blend = rng.choice(groups[fa]), rng.choice(groups[fb])
        else:
            base, blend = rng.sample(next(iter(groups.values())), 2)
        axis = rng.choice(AXES[2:]) if rng.random() < 0.6 else rng.choice(AXES[:2])
        directions.append(plan(base, rng.choice(STUDIES), argparse.Namespace(blend=blend, axis=axis)))
    media = a.media.split(",") if a.media else []
    return {"subject": a.subject, "seed": a.seed, "media": media, "directions": directions,
            "derivation": [rng.choice(DERIVATIONS) for _ in range(2)],
            "constraint": rng.choice(CONSTRAINTS), "shift": rng.choice(SHIFTS),
            "source": "Borrow the structure of a " + rng.choice(SOURCES) + " and leave its branding behind.",
            "forbidden": forbidden(media), "gate": GATE,
            "note": "Random picks are starting points, not a verdict. Keep the ones that reveal something about the subject; ignore the rest."}


def similar(term):
    return styles.search(STYLES, term, limit=6)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    cmds = p.add_subparsers(dest="command", required=True)
    lst = cmds.add_parser("styles", help="List the style catalog")
    lst.add_argument("--family", choices=sorted(styles.FAMILIES))
    lst.add_argument("--query", default="")
    lst.add_argument("--media", default="", help="Comma list: graphic,ui,motion,3d,type,photo,video,game")
    lst.add_argument("--limit", type=int, default=30)
    one = cmds.add_parser("style", help="One full style record")
    one.add_argument("id")
    exp = cmds.add_parser("explore", help="Three directions for a subject")
    for cmd in ("explore", "spark", "learn", "history", "forget"):
        sub = exp if cmd == "explore" else cmds.add_parser(cmd)
        sub.add_argument("--profile", required=cmd not in ("explore", "spark"))
        sub.add_argument("--project", required=cmd not in ("explore", "spark"))
        if cmd in ("explore", "spark"):
            sub.add_argument("subject")
            sub.add_argument("--seed", default=0, type=int)
        if cmd == "explore":
            sub.add_argument("--style")
            sub.add_argument("--family", choices=sorted(styles.FAMILIES))
            sub.add_argument("--blend")
            sub.add_argument("--axis", choices=AXES, default="finish")
        elif cmd == "spark":
            sub.add_argument("--media", default="")
        elif cmd == "learn":
            sub.add_argument("style")
            sub.add_argument("vote", choices=("like", "dislike"))
            sub.add_argument("--note", default="")
        elif cmd == "forget":
            sub.add_argument("id", type=int)
    a = p.parse_args()

    def need_style(value, flag):
        if value and value not in STYLES:
            near = ", ".join(f"{s['id']} ({s['label_vi']})" for s in similar(value))
            p.error(f"Unknown {flag} '{value}'. Did you mean: {near or 'no match; run styles --query'}")

    if a.command == "styles":
        media = [m.strip() for m in a.media.split(",") if m.strip()]
        output = [styles.compact(s) for s in styles.search(STYLES, a.query, a.family, media or None, a.limit)]
        output = {"total": len(STYLES), "families": {f: sum(1 for s in STYLES.values() if s["family"] == f) for f in styles.FAMILIES},
                  "results": output}
    elif a.command == "style":
        if a.id not in STYLES:
            need_style(a.id, "style")
        output = styles.flatten(STYLES[a.id])
        output["pairs"] = [{"id": i, "label_vi": STYLES[i]["label_vi"] if i in STYLES else "?"} for i in output.get("pairs", [])]
    else:
        if bool(a.profile) != bool(a.project) or any(s is not None and not s.strip() for s in [a.profile, a.project]):
            p.error("Select a non-empty profile and project together.")
        if a.command == "explore":
            if not a.subject.strip():
                p.error("A subject is required.")
            need_style(a.style, "--style")
            need_style(a.blend, "--blend")
            if a.blend and (not a.style or a.style == a.blend):
                p.error("Choose a different base --style when blending.")
            if a.style and a.family:
                p.error("Use --style or --family, not both.")
            output = explore(a, preferences(a.profile, a.project))
        elif a.command == "spark":
            if not a.subject.strip():
                p.error("A subject is required.")
            output = spark(a)
        elif a.command == "history":
            output = preferences(a.profile, a.project)
        else:
            if a.command == "learn":
                need_style(a.style, "style")
            if len(getattr(a, "note", "")) > 240:
                p.error("Keep the note under 241 characters.")
            output = update(a)
    print(json.dumps(output, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

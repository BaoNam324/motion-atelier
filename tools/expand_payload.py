#!/usr/bin/env python3
"""One-time import of the Motion Atelier 2 sources, run by GitHub Actions.

The GitHub connector used for this release only carries small text files, so the sources travel as
base64 chunks of one tar.xz under payload/, one chunk per commit, on a temporary import branch.
This script joins the chunks, switches the working tree to main and extracts the archive over it.
It stages nothing and commits nothing: the workflow builds the generated files, runs the tests
and commits once.  usage: python3 expand_payload.py <payload directory>
"""
import base64
import io
import sys
import tarfile
from pathlib import Path

DELETES = ["skills/motion-atelier/assets/styles.json"]      # the 14-style catalog file of version 1


def main():
    payload = Path(sys.argv[1] if len(sys.argv) > 1 else "payload")
    if not (payload / "LAST").is_file():
        print("payload incomplete: waiting for the last chunk")
        return 0
    parts = sorted(p for p in payload.iterdir() if p.name.startswith("part"))
    data = b"".join(base64.b64decode(p.read_text(encoding="utf8")) for p in parts)
    repo = Path.cwd()
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:xz") as archive:
        members = archive.getmembers()
        for member in members:
            if not member.isreg() or member.name.startswith("/") or ".." in Path(member.name).parts:
                raise SystemExit("unexpected archive member: " + member.name)
        archive.extractall(repo, filter="data")
    for name in DELETES:
        (repo / name).unlink(missing_ok=True)
    print(f"extracted {len(members)} files from {len(parts)} chunks, {len(data) // 1024} KB")
    return 0


if __name__ == "__main__":
    sys.exit(main())

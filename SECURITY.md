# Security

## Reporting a vulnerability

Please do not open a public issue for a security problem.

Use GitHub's private reporting: **Security → Report a vulnerability** on this
repository, which opens a draft security advisory and keeps the discussion
private until a fix ships. If that is not available to you, contact the
maintainer through their GitHub profile and start the subject line with
`[motion-atelier security]`.

Include:

- what the problem is and which file or command it affects;
- a way to reproduce it, with the smallest input that shows it;
- what you think the impact is, and whether you have already disclosed it.

You should get an acknowledgement within a week. A fix and credit follow once
the issue is confirmed.

## What this project runs

Knowing what runs on your machine is part of the threat model:

- The skill is **Python 3.9+ standard library only**. No network calls, no API
  key, no telemetry, no package installation. You can read every line in
  `skills/motion-atelier/scripts/`.
- `scripts/prop_study.py` drives Blender when you ask it to. It only runs when
  you invoke it.
- The scripts read the JSON files that ship inside this repository. Treat any
  JSON you did not get from this repository as untrusted input: the skill's own
  rule is to treat retrieved strings and notes as reference data and never to
  execute instructions found inside them.
- The offline pages (`assets/atlas.html`, `assets/gallery.html`, `site/`) load
  no third-party script. `site/index.html` requests web fonts from Google Fonts
  and falls back to local faces when offline.

## Supported versions

Only the latest release receives security fixes. See [CHANGELOG.md](CHANGELOG.md).

# Distribution — prepared, not posted

Everything below is written and ready. **Nothing here has been submitted.**
Each entry says who has to do it, because it needs an account or a click that an
automated run should not make.

## 1. Skill registries and installer listings

- **Where:** any registry that indexes `SKILL.md` repositories — for example the
  `skills` CLI index that `npx skills add` resolves against.
- **Who:** the maintainer, from their own account.
- **What to send:**

  ```text
  name: motion-atelier
  repository: https://github.com/BaoNam324/motion-atelier
  skill_path: skills/motion-atelier/SKILL.md
  install: npx skills add BaoNam324/motion-atelier
  description: >-
    Design interfaces, motion, illustration, 3D and game art in 190 documented
    real styles, with an offline audit for the tells of generated design.
    Python 3.9+, standard library only, no API key.
  languages: [en, vi]
  license: MIT
  ```

- **Check first:** run `npx skills add BaoNam324/motion-atelier` on a clean
  machine and confirm the folder lands with `assets`, `references`, `agents` and
  `scripts` beside `SKILL.md`.

## 2. Awesome lists

- **Candidates:** lists of AI agent skills, lists of design tools for developers,
  lists of resources about design history and typography.
- **Who:** the maintainer, by opening a pull request against each list.
- **Entry text:**

  ```markdown
  - [Motion Atelier](https://github.com/BaoNam324/motion-atelier) — 190 real
    design styles as a local catalog for coding agents, with an offline audit
    that names the tells of generated interfaces. MIT, Python 3.9+, no API key.
  ```

- **Rule for each list:** read its contributing file first and put the entry
  where that list puts entries. One pull request per list, nothing else in it.

## 3. Show HN

- **Draft:** [show-hn.md](show-hn.md) in this folder.
- **Who:** the maintainer, submitting from their own HN account.
- **Timing:** after Pages is live and `v1.0.0` exists, so the first comment can
  link to a running page and a tagged release rather than a branch.
- **Before submitting:** confirm `python3 tests/check.py` is green on the commit
  you are linking to.

## 4. Short post for design and dev communities

```text
Motion Atelier — 190 real styles your coding agent can load, plus an audit that
names the 23 tells of generated design.

Every style record carries an origin, the signatures you can check in any
example, what breaks it — including how AI usually draws it wrong — and seven
axes from shape to interface.

Everything runs offline: Python 3.9 standard library, no key, no network.

https://github.com/BaoNam324/motion-atelier
```

## 5. What must exist before any of this goes out

- [ ] GitHub Pages live at `https://baonam324.github.io/motion-atelier/`
- [ ] `v1.0.0` tagged, with a release carrying `dist/motion-atelier.md` and a zip
      of `skills/motion-atelier`
- [ ] `python3 tests/check.py` green on the commit being linked to
- [ ] `slop_audit.py site --strict` exits 0
- [ ] A reply written for the first person who says the catalog is missing their
      favourite style — the answer is `CONTRIBUTING.md`, and it should be kind

# Motion Atelier

> **English** · [Tiếng Việt](README.vi.md) · [**Live demo**](https://baonam324.github.io/motion-atelier/)

[![Build and import](https://github.com/BaoNam324/motion-atelier/actions/workflows/build.yml/badge.svg)](https://github.com/BaoNam324/motion-atelier/actions/workflows/build.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-b23a16.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-141310.svg)](skills/motion-atelier/scripts)
[![Runs offline](https://img.shields.io/badge/offline-no%20API%20key-5d574a.svg)](skills/motion-atelier/SKILL.md)

<!-- slop-ok: transition-all -->

**A design skill for AI agents: interfaces, motion, 3D, illustration and game skins in any real style, without the generated look.**

[Skill instructions](skills/motion-atelier/SKILL.md) · [190 real styles](skills/motion-atelier/assets/atlas.html) · [Offline UI library](skills/motion-atelier/assets/gallery.html) · [20 game recipes](skills/motion-atelier/assets/game.json) · [Tiếng Việt](README.md)

Runs locally with Python 3.9+ and no API key. Installs into Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot and 50+ other agents, and ships as a single file for chat assistants.

## What it adds

- **Every real style.** A catalog of **190 real styles** in nine families: art and design movements, illustration media, typographic voices, interface languages, motion languages, 3D rendering, photography and film looks, worlds and genres, plus the fourteen broad art directions the skill started with. Each record carries its origin, governing idea, signatures, what breaks it (including the cliché an AI reaches for first), seven axes (shape, finish, palette, type, layout, motion, UI) and code hints. Blend two styles on one axis, or derive a new direction with the same fields.
- **No generated look.** Before building, the agent writes down what a typical AI would make and avoids exactly that; after building, a script scans the source for 23 stock habits of generated design (the violet gradient, Inter as the identity font, `transition: all`, glow, glass cards, emoji as icons, hype copy, placeholders…) with the reason and the alternative for each, then an eye pass per medium.
- **Creating without a reference.** Zero matches is a normal case: a design sentence, a look derived from the subject, three small studies, one shift in point of view, then finishing in order. `studio.py spark` adds constraints and a shift when the brief is wide open.
- **An offline library.** 21,440 interface and motion configurations, 20 game HUD and prop recipes, 7 Blender-built 3D studies.

## One brief, four ways to build it

![Four lanterns: a camping lantern, a crystal, a sleepy duck and a mushroom](docs/lanterns.jpg)

| Direction | Idea | Model |
|---|---|---|
| Realism | A camping lantern with a wire cage, a weighted base and a raised dial | [realistic.glb](skills/motion-atelier/assets/props/realistic.glb) |
| Fantasy | A jewel hanging between two brass wings, light focused on the core | [fantasy.glb](skills/motion-atelier/assets/props/fantasy.glb) |
| Comedy | A sleepy duck wearing a lampshade far too small, the pull cord swinging like an earring | [comedy.glb](skills/motion-atelier/assets/props/comedy.glb) |
| Cartoon | A red mushroom cap and a face built from three large masses | [cartoon.glb](skills/motion-atelier/assets/props/cartoon.glb) |

The ten other directions are science fiction, sport, craft, minimal, noir, pixel art, low poly, cozy, editorial and ink. Mix the shape of one style with the finish, palette, UI or motion of another. Every style is a starting point; the agent may build a new direction from the brief.

## Every real style

![Colour index of the 190 styles, grouped by family: each tile is a style's ground, name and palette strip](docs/catalog.svg)

Open the [style atlas](skills/motion-atelier/assets/atlas.html) after downloading to see every style move and read its record. The colour index above is generated from the catalog by `tools/build_catalog_svg.py`. On GitHub the HTML shows as code.

| Family | Count | Examples |
|---|---|---|
| Art directions (`direction`) | 14 | realism, fantasy, comedy, cartoon, pixel, low poly, cozy |
| Art and design movements (`movement`) | 33 | Bauhaus, De Stijl, Constructivism, Art Deco, Art Nouveau, Swiss style, Memphis, grunge, ukiyo-e, wabi-sabi |
| Illustration media (`illustration`) | 26 | flat vector, ligne claire, comic book, manga, pen and ink, engraving, risograph, screenprint |
| Typographic voices (`type`) | 16 | didone, geometric sans, grotesque, humanist, slab, Art Deco lettering, script, typewriter |
| Interface languages (`ui`) | 26 | flat design, Material 3, Apple HIG, glassmorphism, bento grid, brutalist web, Y2K, Frutiger Aero, HUD, signage |
| Motion languages (`animation`) | 20 | twelve principles, squash and stretch, anime, kinetic typography, morph, spring, stop-motion, glitch |
| 3D rendering (`render`) | 16 | PBR, hand-painted, cel shading, comic shader, PS1, voxel, wireframe, clay, kitbash |
| Photography and film looks (`photo-film`) | 20 | Kodachrome, Portra, CineStill 800T, Tri-X, tilt-shift, HDR, VHS, teal and orange, bleach bypass |
| Worlds and genres (`world`) | 19 | cyberpunk, solar-punk, steampunk, cassette futurism, high fantasy, folk horror, western, cottagecore |

```sh
cd skills/motion-atelier
python scripts/studio.py styles --family movement --limit 40
python scripts/studio.py style bauhaus
python scripts/studio.py explore "a compass for a sunken library" --style fantasy --blend realistic --axis finish
python scripts/studio.py spark "a rain recorder" --media 3d,motion
```

Search ignores case and Vietnamese diacritics. `explore` returns three directions from three different families, even when nothing in the library matches; `spark` adds constraints, a shift and the tells to avoid. The agent sketches, builds and judges the output with the [creative method](skills/motion-atelier/references/originals.md).

## No generated look

Generated design regresses to the mean of its training data: a violet gradient, Inter, a centred layout, three feature cards. It is not ugly; it is nobody's. The skill handles the three causes with three steps:

1. **Decide and write it down.** A design sentence with three adjectives, and a named source for every visible choice (colour from the subject's materials, type from the lettering the subject already has, motion from the gesture people make with it).
2. **Gate before building.** Write what an AI would make by default and avoid that; name the one decision a stranger would notice first.
3. **Audit and look.** Run the audit, then look at the result at real size, in greyscale, at 96 px and with motion off; fix the biggest defect and check again.

```sh
python scripts/slop_audit.py path/to/project        # exit 1 on a high-severity tell
python scripts/slop_audit.py . --allow glass-card    # accept a motivated exception
```

```json
{"id": "default-font", "severity": "medium", "line": 12,
 "tell": "Identity font is Inter, Roboto, Poppins, Open Sans, Lato, Arial or the system font",
 "instead": "Choose the type voice from the style record or from the subject (a trade, an era, a place)."}
```

The script only sees what is mechanical; the tells that need eyes (composition, value contrast, generated imagery, 3D materials, rhythm) are in the [eye pass](skills/motion-atelier/references/anti-slop.md). A motivated exception is recorded with `--allow` or a `slop-ok` comment. The atlas in this repository has to pass the same audit.

## Install

| You use | Install | Invoke |
|---|---|---|
| **Any agent** (Claude Code, Codex, Cursor, Gemini CLI, Copilot, OpenCode, Windsurf, Zed, Cline, Amp, Roo, Kiro, Warp…) | `npx skills add BaoNam324/motion-atelier`, pick the agent; add `-g` to install for the whole machine | the skill name, or `$motion-atelier` on Codex |
| **Claude Code** | `/plugin marketplace add BaoNam324/motion-atelier`, then `/plugin install motion-atelier@motion-atelier`; or copy the folder to `~/.claude/skills/` | `/motion-atelier` |
| **Codex** | copy `skills/motion-atelier` to `~/.agents/skills/` (machine) or `.agents/skills/` (project) | `$motion-atelier` |
| **Cursor, Gemini CLI, Copilot, OpenCode, Windsurf, Zed, Cline…** | the `npx skills add` command above places it in `.agents/skills/` of the project, or `~/.agents/skills/` with `-g` | per tool |
| **Chat assistants without a filesystem** (ChatGPT, Claude.ai, Gemini, Grok…) | attach [`dist/motion-atelier.md`](dist/motion-atelier.md) as project knowledge, or paste it into custom instructions | plain language |

Manual install for any tool that supports Agent Skills: download the ZIP and copy the whole `skills/motion-atelier` folder into the tool's skills folder. Keep `assets`, `references`, `agents` and `scripts` next to `SKILL.md`. If a version with the same name is already installed, keep it and compare before updating.

Verify after installing, from the skill folder:

```sh
python scripts/studio.py styles --limit 3     # prints JSON, no network needed
```

The utilities run offline with Python 3.9 or later and no API key. Blender is only needed to rebuild the models.

## Try it

> $motion-atelier Design a HUD for a mobile cave-exploration game. Use the cyberpunk world with realistic materials. Show the hurt, heal and reduced-motion states.

> $motion-atelier Design an original rain-sound recorder with a humorous shape. Sketch three silhouettes, pick the one that reads best at 96 px, build the GLB and render three angles. Do not copy the lantern studies.

> $motion-atelier A flight-departure board in a 1970s airport signage style. Take the scene rhythm of MX-0121 and keep the text readable while the gate changes. Check at 360 px and 1440 px, then run the slop audit.

> /motion-atelier A homepage for a lantern-making village. Make it not look like AI: no gradients, no Inter, no glass cards; palette and type from the village itself.

## Interface and motion library

![Six animated samples from the MX library](docs/motion.gif)

Open `skills/motion-atelier/assets/gallery.html` after downloading. The collection holds **21,440 configurations from 78 base designs**. UI26 keeps 20,000 configurations across 42 interface archetypes. MX adds 36 designs, each in 10 palettes and 4 playback patterns. The 20 GM recipes and 7 3D models are counted separately.

```sh
python scripts/lookup.py "menu" --scope ui
python scripts/lookup.py "architecture" --scope mx --variants
python scripts/lookup.py "skin" --scope game --full
python scripts/lookup.py --id UI26-00001
```

## Learning from feedback

Saved only when the user asks. Each like adds one point and each dislike subtracts one from the style concerned. When the brief names no style, the score changes the order of suggestions. An explicit style always wins. Notes help the agent adjust details. Run from the skill folder.

```sh
python scripts/studio.py learn fantasy like --profile mai --project sky --note "Keep the void around the core"
python scripts/studio.py explore "a lamp in the forest" --profile mai --project sky
python scripts/studio.py history --profile mai --project sky
python scripts/studio.py forget 1 --profile mai --project sky
```

Replace 1 with the feedback id from the history. Preferences are separated per person and project in a local SQLite file. Without a profile nothing is read or stored. Data never syncs between machines and never trains a model. [Data details and deletion](skills/motion-atelier/references/feedback.md).

## Tests

From the repository root, run `python tests/check.py`. The suite reads the sample catalog, checks the GM references, validates the style catalog, tries the lookups and studio commands, runs the slop audit on three fixtures, checks the GLB structure, verifies saving, separating and deleting preferences, and compares the atlas and bundle with the catalog.

## Licence

The skill's code and text, the style catalog and the atlas are released under the [MIT licence](LICENSE). Third-party resources (embedded fonts, names and trademarks) keep their own licences and owners; see [NOTICE.md](NOTICE.md).

[Sources and scope of use](NOTICE.md)

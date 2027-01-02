# AGENTS.md

Motion Atelier is a design skill in the Agent Skills format, not an application. It teaches an AI agent to design interfaces, motion, game art and 3D work in a real style or an invented one, and to keep the result from looking generated.

- Skill: [`skills/motion-atelier/SKILL.md`](skills/motion-atelier/SKILL.md). Install with `npx skills add BaoNam324/motion-atelier` (Claude Code, Codex, Cursor, Gemini CLI, Copilot and 50+ other agents) or as a Claude Code plugin (`/plugin marketplace add BaoNam324/motion-atelier`).
- Install notes for each tool: [README.md](README.md#install) (English) or [README.vi.md](README.vi.md#cài-đặt) (Tiếng Việt).

## Route a request to the skill

| The user asks for | Read first |
|---|---|
| Anything visual: UI, dashboard, website, poster, logo, icons, illustration, animation, 3D model, skin | `skills/motion-atelier/SKILL.md` |
| A named style ("in the style of Bauhaus, risograph, PS1, cyberpunk") or a mix of styles | `skills/motion-atelier/references/styles.md`, then `python skills/motion-atelier/scripts/studio.py style <id>` |
| "It looks AI-generated / generic / template-like" | `skills/motion-atelier/references/anti-slop.md`, then `python skills/motion-atelier/scripts/slop_audit.py <project>` |
| A new subject with no reference | `skills/motion-atelier/references/originals.md`, then `studio.py explore` or `studio.py spark` |
| Game HUD, inventory, feedback, a game world or skin | `skills/motion-atelier/references/game-art.md` |
| 3D modeling, materials, light, engine export | `skills/motion-atelier/references/modeling-3d.md` |
| Timing, easing, reduced motion | `skills/motion-atelier/references/motion-craft.md` |
| Colour, typography, Vietnamese text | `skills/motion-atelier/references/color-and-type.md` |

Scripts need Python 3.9+ and nothing else; they are offline and print JSON. Run them from `skills/motion-atelier/` or by path.

## Working on this repository

```sh
python tests/check.py                     # the whole suite: catalog, scripts, audit fixtures, atlas and bundle in sync
python3 tools/build_atlas.py              # regenerate skills/motion-atelier/assets/atlas.html from the style catalog
python3 tools/bundle.py                   # regenerate dist/motion-atelier.md (single file for chat assistants)
```

- The style catalog is `skills/motion-atelier/assets/styles/<family>.json`, one file per family (`direction`, `movement`, `illustration`, `photo-film`, `animation`, `ui`, `render`, `world`, `type`). A record carries `id`, `name`, `label_vi`, `aliases`, `media`, `origin`, `idea`, 3–5 `signatures`, 2–4 `avoid`, seven `axes` (`shape`, `finish`, `palette`, `type`, `layout`, `motion`, `ui`), `mood`, `pairs` and optional `make` hints. Only real styles; facts only when certain.
- A new style also needs a specimen recipe in `tools/specimens.json`, then `python3 tools/build_atlas.py` and `python3 tools/bundle.py`. Never edit `atlas.html` or `dist/` by hand.
- The slop tells are `skills/motion-atelier/assets/slop_tells.json`; a new tell needs a fixture line in `tests/fixtures/` and a test.
- `assets/gallery.html`, `catalog.jsonl.gz`, `game.json`, `names.json` and `assets/props/` are the original offline library and Blender studies; keep them as they are (the slop audit does not scan the gallery).
- The README states the number of styles in two places; `tests/check.py` compares both with the catalog.
- `assets/atlas.html`, `docs/catalog.svg` and `dist/motion-atelier.md` are generated: after a push to `main` that touches the catalog, the tools or the docs, [GitHub Actions](.github/workflows/build.yml) rebuilds them, runs the tests and commits the result. Never edit them by hand.

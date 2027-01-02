# Contributing

Cảm ơn bạn muốn bỏ công vào Motion Atelier. Tài liệu này viết bằng tiếng Anh vì
người đọc repo là cộng đồng quốc tế; bản tiếng Việt ở cuối trang.

Thank you for putting work into Motion Atelier. This file is in English because
the repository is read worldwide; the Vietnamese version is at the bottom.

## Ground rules

1. **The repository must pass its own audit.** Before you push:

   ```sh
   python3 skills/motion-atelier/scripts/slop_audit.py . --strict
   python3 tests/check.py
   ```

   The first command must exit 0. If one of your files genuinely needs a tell,
   declare it in the file with a comment that says which one and why:

   ```html
   <!-- slop-ok: glass-card -->
   ```

   An undeclared exception is a bug; a declared one is a decision.

2. **No runtime dependencies.** The skill runs on Python 3.9+ standard library,
   offline, with no API key. Keep it that way.

3. **Keep the folder layout.** `assets`, `references`, `agents` and `scripts`
   stay next to `SKILL.md`. That layout is what `npx skills add` and the
   `.claude-plugin` manifests depend on.

4. **Write in the language of the file.** `references/*.md` are English;
   `README.vi.md` is Vietnamese. Do not machine-translate one over the other.

## Adding a style record

A style is one object in one of `skills/motion-atelier/assets/styles/*.json`.

```jsonc
{
  "id": "bauhaus",              // ^[a-z0-9]+(-[a-z0-9]+)*$, unique across all nine families
  "name": "Bauhaus",            // English display name, non-empty
  "label_vi": "Bauhaus",        // Vietnamese label, non-empty
  "aliases": ["stbauhaus"],     // search aliases, with and without diacritics
  "family": "movement",         // must match the file it lives in
  "media": ["ui", "graphic"],   // subset of: graphic ui motion 3d type photo video game
  "origin": "…",                // max 170 characters
  "idea": "…",                  // max 240 characters
  "signatures": ["…", "…", "…"], // 3 to 5
  "avoid": ["…", "…"],           // 2 to 4 — include how AI usually gets it wrong
  "mood": ["…", "…"],            // 2 to 4
  "axes": { "shape": "", "finish": "", "palette": "", "type": "", "layout": "", "motion": "", "ui": "" },
  "make": { "css": "", "js": "" }, // optional code hints
  "pairs": ["other-style-id"]     // styles it blends with, one axis at a time
}
```

The contract is enforced by `tests/check.py::test_styles`, not by this prose.
When you add a record you also have to:

- bump the count in the `SKILL.md` description (`catalog of N real styles`);
- bump `**N real styles` in `README.md` and `**N phong cách thực` in `README.vi.md`;
- keep the family at or above its minimum: direction 14, movement 28,
  illustration 24, photo-film 16, animation 16, ui 24, render 14, world 14, type 12;
- regenerate the generated files — CI does it, or run them yourself:

  ```sh
  python3 tools/build_atlas.py
  python3 tools/build_catalog_svg.py
  python3 tools/bundle.py
  ```

## Reporting a slop tell

If you produced something with the skill and it still looks generated, that is
the most useful bug you can file. Include:

- the output (HTML, CSS, screenshot or the source that produced it);
- the command you ran and the style you asked for;
- which tell you think was missed, or which one fired wrongly.

Use the **Anti-slop tell report** issue form. A tell that only your project
trips should become an `--allow` with a reason in your project, not a change
here; a tell the audit misses should become a new entry in
`assets/slop_tells.json` with `tell`, `why`, `instead` and `patterns`.

## Pull requests

- One concern per pull request.
- Run `python3 tests/check.py` and paste the tail of the output into the PR.
- Generated files are generated: do not hand-edit `docs/catalog.svg`,
  `assets/atlas.html` or `dist/motion-atelier.md`.
- Commit messages in English, one line saying what changed and why.

## Reporting security issues

See [SECURITY.md](SECURITY.md). Do not open a public issue for a vulnerability.

---

## Tiếng Việt

1. **Repo phải tự vượt được audit của chính nó.** Chạy
   `python3 skills/motion-atelier/scripts/slop_audit.py . --strict` và
   `python3 tests/check.py` trước khi push; file cần ngoại lệ phải tuyên bố
   bằng chú thích `slop-ok: <id>` kèm lý do.
2. **Không thêm dependency runtime**: Python 3.9+ stdlib, ngoại tuyến, không khóa API.
3. **Giữ nguyên cấu trúc thư mục** `assets`, `references`, `agents`, `scripts`
   cạnh `SKILL.md`.
4. **Thêm một phong cách** thì đọc mục trên, làm đúng hợp đồng của
   `tests/check.py::test_styles`, rồi cập nhật số đếm ở `SKILL.md` và hai README
   và chạy lại ba lệnh `tools/build_*.py`.
5. **Báo tell mới** bằng mẫu issue “Anti-slop tell report”, kèm sản phẩm đầu ra.

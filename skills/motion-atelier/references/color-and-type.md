# Colour and typography

Two decisions carry most of a look. Both are derivable from the subject and both are checkable with numbers.

## Colour: value before hue

**Give every colour a job.** Ground (paper, surface), surface (a raised card), ink (text), ink-2 (secondary text), accent (one action), signal (error, warning, success), highlight. A palette of five does all of this; a palette of twelve does none of it.

**Derive, then prune.** Name five real things from the subject's world and sample their colours; keep one ground, one ink, one accent and one or two supports. Signal colours are semantic and never decorative. Sixty per cent ground, thirty per cent support, ten per cent accent is a workable default: **the larger the area, the quieter the colour.**

**Value structure first.** Convert the palette to greyscale: there should be a light, a mid and a dark that separate figure from ground. Hue differences that vanish in greyscale (red text on green) fail colour-blind and low-vision readers; separate by value, then decorate by hue.

**Harmony is a choice, not an accident.**

| Structure | Reads as | Use when | Command |
|---|---|---|---|
| Monochrome | Unified, calm, precise | Data, documents, minimal | `palette.py scheme <base> --kind mono` |
| Analogous | Cohesive, warm or cool as a whole | Nature, comfort, atmosphere | `--kind analogous` |
| Complementary | Energetic, complete | Sport, sales, attention | `--kind complementary` |
| Split-complementary | Livelier than analogous, calmer than complementary | Most brands | `--kind split` |
| Triadic, square | Playful, graphic, loud | Children, posters, games | `--kind triadic`, `--kind square` |

Reduce saturation on at least two members; a palette where every colour is at full chroma has no rest.

**Contrast is a floor.** Body text 4.5:1, large text (24 px or 19 px bold) and meaningful boundaries 3:1. Check with `python scripts/palette.py ink '<background>' '<ink>' '<accent>'`, and check it on the composite the user actually sees: over a photo, under a translucent bar, on the hovered state. Never use contrast below the floor to carry meaning, and never encode a state by colour alone.

**Palettes to distrust** because they arrive unasked: the violet-to-indigo gradient, slate with a violet accent, neon on near-black, teal and orange on everything. They are fine when the style or the subject asks for them; as defaults they say "generated".

## Typography: voice, hierarchy, measure

**Choose the voice by classification.** The style record's `axes.type` names a class and its logic (geometric sans, humanist serif, condensed stencil, dot matrix). Resolve it to an available face of that class with a full Vietnamese subset; the classification matters, the font file does not.

- Serif (old-style, transitional, didone, slab): editorial, institutional, literary, luxurious.
- Sans (grotesque, geometric, humanist, neo-grotesque): neutral, modern, technical, friendly.
- Script and blackletter: ceremony, craft, signage, with extreme care.
- Monospace and dot-matrix: data, timetables, instruments, terminals.

**Pairing logic.** Contrast the classes or the size, never both display faces at once: one display voice, one workhorse text face; monospace for numbers and code. Two fonts that are nearly the same class fight each other; pick one.

**Hierarchy with clear jumps.** Three sizes are enough: body, a caption at about 0.8×, a headline at 2–3×. Display line-height 1.05–1.2, body 1.45–1.65, data 1.3. Measure 38–70 characters; longer lines tire, shorter break rhythm. Tracking follows size: slightly tighter for very large sizes, never crushed; looser for small caps. Uppercase in short labels only. Numerals: tabular in tables and clocks, proportional elsewhere; old-style figures for editorial warmth.

**Test the real content.** Set the longest real headline and the longest real label; a face that works at 64 px often collapses at 13 px.

## Vietnamese typography

Vietnamese doubles the number of marks and stacks them (ế, ộ, ữ). That changes five things:

1. **Line-height and box padding need room for stacked marks.** Body at 16 px: at least 1.45; small labels 12–14 px: 1.5 or more; buttons and input fields need extra top and bottom padding, or the marks clip.
2. **Uppercase with stacked marks (Ế, Ệ, Ộ, Ữ) collides under tight tracking.** Avoid condensed all-caps Vietnamese for long labels; prefer sentence case.
3. **Never synthesise bold or italic.** Faux bold thickens strokes but not marks; skewing detaches marks from vowels. Use real styles of a family with the Vietnamese subset.
4. **Faces with full Vietnamese support** under open licences include Be Vietnam Pro, Barlow, Inter, IBM Plex (Sans, Serif, Mono, Sans Condensed), Noto Sans and Noto Serif, Archivo, Playfair Display, Libre Franklin, Work Sans, Montserrat, Roboto, Oswald and Crimson Pro. Check the specimen for the Vietnamese subset and the precomposed characters before relying on a face at runtime; fall back through a Noto family, never through a default that silently swaps glyphs.
5. **Break by syllable, not by letter.** Use `lang="vi"`, `hyphens: auto` only if the dictionary is present, and `overflow-wrap: anywhere` for long identifiers.

Specimen for every type test (all tones and stacked marks):

> Tiếng Việt có sáu thanh điệu: a à á ả ã ạ, ă ằ ắ ẳ ẵ ặ, â ầ ấ ẩ ẫ ậ, đ, e è é ẻ ẽ ẹ, ê ề ế ể ễ ệ, i ì í ỉ ĩ ị, o ò ó ỏ õ ọ, ô ồ ố ổ ỗ ộ, ơ ờ ớ ở ỡ ợ, u ù ú ủ ũ ụ, ư ừ ứ ử ữ ự, y ỳ ý ỷ ỹ ỵ.

## Quick checks

```sh
python scripts/palette.py check '#15272D' '#43645D' '#FAE7C3' '#F88030'    # value range, harmony, indistinct pairs, best ink per ground
python scripts/palette.py ink '#F1E6D0' '#1E1B17' '#C9461E'                # contrast and WCAG verdict
python scripts/palette.py mix '#1F6B66' '#F1E6D0' 0.18                       # a tint of one colour in another
```

Then look: the greyscale conversion, the longest real headline, the specimen above at 13 px, and a 200 % text zoom on the narrowest viewport.

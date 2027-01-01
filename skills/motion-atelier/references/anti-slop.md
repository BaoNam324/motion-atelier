# Avoiding the generated look

<!-- This page quotes the tells as examples; they are listed here so the audit skips them: -->
<!-- slop-ok: placeholder-content, transition-all, hype-copy, invented-proof -->

"AI slop" is output that fell back to the average of everything the model has seen: the palette, the font, the layout and the motion everyone has seen ten thousand times. It is rarely ugly; it is **unowned** — nothing in it could only have come from this subject, for this audience. Readers feel that before they can name it.

It happens for three reasons, and each has a specific cure:

| Cause | What it looks like | Cure |
|---|---|---|
| Defaults | The most probable choice wins: Inter, a violet gradient, a centered hero, three feature cards | **Decide, and write the decision down** before building |
| Templates | A remembered layout solves the problem faster than a composition does | **Derive from the subject** (its materials, lettering, place, ritual) instead of from a pattern |
| No feedback loop | Nobody looked at the result, so nothing was corrected | **Audit and look**: run the script, render, inspect, fix the biggest defect |

### The gate, before you build

1. **Write the default.** One sentence: "Given this brief, an AI would make ___". That is now the thing not to make. If your plan reads the same, apply one shift (era, scale, budget, medium, point of view) before any code.
2. **Name the source of every visible choice.** Palette, type voice, material, layout logic and motion family each point at something real: the subject, its audience, a place, a named style. A choice with no source is a default. `studio.py spark` seeds this step when the brief is open.
3. **Name the decision a stranger would notice first.** If there is none, there is no design yet, only content.

### While you build

- Spend decisions where the eye lands; defaults are fine where nobody sees one (a spacing scale, focus rings, tabular figures).
- One idea, carried through. A second idea competes with the first; a third cancels both.
- Real content only. Nothing is finished with lorem ipsum, a placeholder name or an invented statistic.
- Constraints are not limits on craft; they are what makes the result specific.

### After you build: the audit

```sh
python scripts/slop_audit.py path/to/project            # static tells in HTML/CSS/JS/SVG/MD; exit 1 on a high-severity tell
python scripts/slop_audit.py . --allow glass-card      # accept a motivated exception by id
python scripts/slop_audit.py . --strict                # also fail on medium
```

The script finds what is mechanical: the stock gradient, the identity font, `transition: all`, glow, blur blobs, the fade-up-everything pattern, emoji as icons, hype phrases, placeholders, neon-on-black, particle soup, bloom overdrive, scaffolding left on screen (timecodes, step counters). Each finding carries the reason and the alternative; the catalog is `assets/slop_tells.json`. It is a list of questions, not a verdict.

It cannot see. The tells below need eyes. If your model cannot see images, say so and treat the visual pass as not done.

### The eye pass

Look at the result at its real size, in greyscale, at thumbnail size, and with motion off. Then read this list against it.

**Composition**
- Everything centred and symmetrical → pick one axis; asymmetry with a reason is a decision, centring is a default.
- No focal point; every block the same weight → rank the content: one hero, the rest support, one quiet zone.
- Equal cards in rows of three → bento with one large cell, a list, or an editorial grid; let content size follow importance.
- Voids that hide unfinished design → every empty area earns its place by framing something.

**Colour**
- Violet-to-indigo gradient, or Tailwind's slate/violet as the brand → sample the subject (materials, packaging, light) or a style record's palette.
- Neon accents on near-black for anything that is not a night scene or a screen → ground the palette in the product's world; one accent.
- Hue-only contrast (red text on green) → separate by value first; check with `palette.py ink`.
- Pastel everything, no ink → add a true ink and a true paper; value structure before hue.

**Typography**
- One sans, one weight, no hierarchy → three sizes with clear jumps; a display voice from the subject; line length 38–70 characters.
- Display face on body text, or tight tracking on a huge headline to look "modern" → body in a reading face; tracking follows size (looser when small, tighter when very large, never crushed).
- Text over busy images with no scrim → move it, or give it a solid or gradient scrim that keeps 4.5:1.
- Synthetic italics and fake-bold on Vietnamese diacritics → use real styles of a face with full Vietnamese support; check stacked marks (ế, ữ, ộ).

**Imagery and illustration**
- The stock generated image: rim light, teal and orange, shallow depth of field everywhere, plastic skin, random lettering → art-direct the image like a photo shoot: one light, a palette, a film stock, no text in the picture.
- Glass 3D blobs and gradient icons as "modern illustration" → draw in the style's medium (flat vector with a grain, risograph, line art), with a subject.
- Floating app cards in 3D perspective with soft shadows → show the real interface at one honest angle, or a flat crop.

**3D**
- Uniform noise and scratches over every surface → wear only at edges and contact points; grime where hands and weather reach.
- Bloom on everything, emissive everywhere → one motivated light; emissive only for real light sources (LED, screen).
- Everything bevelled the same, everything smooth → bevels follow function (a handle is rounded, a panel edge is sharp); set roughness per material.
- Objects floating without contact shadows and without scale reference → add a ground, a shadow, something of known size.
- Greebles and panels with no function → one fictional technology that decides the forms (see `sci-fi`).

**Motion**
- Every block fades up on scroll, same duration → one transition family, 2–3 durations scaled by travel; text readable at once.
- Bounce on everything, or `linear`/`ease` on entrances → entrances ease out, exits ease in; overshoot only where the brand is playful.
- Idle loops everywhere (floating heroes, pulsing dots) → at most one ambient layer, slow and low contrast.
- Motion without a reduced-motion state → every state stays readable with motion off.

**Copy**
- "Unlock", "elevate", "seamlessly", "welcome to the future", "10k+ users" → what it does, for whom, in the user's words; numbers only if true.
- Emoji in headings and buttons → an icon in the style's line weight, or nothing.
- Three generic benefits → one specific promise, shown rather than claimed.

**Interface**
- Frosted card with a 1px white 10% border on a gradient → opaque surface from the palette, or glass only where depth is the point.
- Gradient text, glow borders, pill tags, centered hero with two CTAs, logo cloud → the product's own world: its instruments, its signage, its paper.
- Invented proof (stars, counts, "trusted by") → real numbers or none.

### Earned exceptions

A flagged pattern is fine when all of these hold: a named style owns it (glassmorphism → glass; Y2K → gradients; synthwave → glow), the subject motivates it (a lantern app may glow), you tested it (contrast, reduced motion, legibility at size), and you can state the reason in one sentence. Record the reason with `--allow <id>` or a `<!-- slop-ok: <id>, <id> -->` comment next to the code or at the top of the file, so the next audit knows.

### Do not over-correct

Anti-slop is not maximalism. A quiet page with one good idea, well set, is not slop; emptiness chosen is a decision, emptiness defaulted is not. Legibility, accessibility and the user's action always win over style: never trade contrast for atmosphere, never slow a task for a flourish, never hide meaning for a look.

# Interface and motion

<!-- slop-ok: transition-all -->

Three sources feed an interface: the style catalog (what the interface language is), UI26 and MX (how a specific control or motion has been solved), and the product's own world (palette, type voice, materials). Read in that order.

## Choose the interface language first

`python scripts/studio.py styles --family ui --media ui` lists the interface languages (flat design, Material 3 Expressive, Apple HIG, glassmorphism, bento grid, web brutalism, Y2K, Frutiger Aero, cassette futurism, spatial UI, automotive HMI, signage, terminal, and more). Read the full record of the one that fits the design sentence; keep its `axes.ui` rules for controls and legibility and its `axes.motion` spring and easing vocabulary. When the product has its own design system, that system wins and the catalog only fills gaps.

## Translate a catalog item into the project

UI26 describes 20,000 configurations across 42 interface archetypes. MX contains 36 additional scenes, each in 10 palettes and 4 playback patterns. The gallery renders all 21,440 configurations. These counts describe combinations. The 20 GM recipes and 3D examples are separate resources.

1. Query the component or behavior first. Default results group repeated layouts. Add `--variants` only when examining different treatments. Search combines every supplied term and ignores case and Vietnamese accents.
2. Inspect the exact ID. Extract the semantic role, what the user does, start and end states, interrupt rule, fallback and intended emotion. A UI26 quality score, target frame rate or contrast field is input metadata. Measure the final design yourself.
3. Map the selected colors onto existing semantic tokens for surface, ink, action, focus and error. Recalculate contrast against the actual composite surface, including every relevant animation state. Use 4.5:1 for ordinary body text, 3:1 for large text and meaningful non-text boundaries where WCAG AA applies. Add a label or shape for color-dependent information. `python scripts/palette.py ink '<surface>' '<ink>' '<accent>'` gives the ratios.
4. Define the component contract. Specify initial, active, loading, empty, success, disabled, failure and recovery states as relevant. Provide real copy in the user's language. Reserve space for translations, avoid blocking the user's next action and preserve input on errors.
5. Prefer transform and opacity for motion that leaves layout unchanged. Animate a real state change. Snap to the live value on interruption. Respect the platform's reduce-motion setting and offer an equivalent state cue. Treat Android snippets as implementation hints for that platform only. MX's 4.8-second cycle is an illustration duration, unsuitable as a default delay for input.
6. Test keyboard order, visible focus and focus return, high text zoom, safe areas, touch, screen-reader names, and phone/desktop endpoints. Verify actual outcomes after a second click, failed request and a quick reversal.

## Sample adaptation

For a file sync control, inspect `MX-1281` and `UI26-04085`. Keep the indicator near the file name. Announce "Đang đồng bộ" immediately. Draw a short progress arc only when progress is measurable. A local check mark appears after server confirmation. On failure retain the file name and offer "Thử lại". With reduced motion, replace rotation with a static sync symbol plus status text. Verify that two rapid clicks cannot create two uploads.

## Before delivery

Run `python scripts/slop_audit.py <project>` and act on every finding (the frosted card on a gradient, the identity font, `transition: all`, fade-up everywhere, glow, hype copy). Do the eye pass from [anti-slop.md](anti-slop.md) at 360 px and 1440 px: alignment axis, spacing scale, one accent, hierarchy by value, the accent used only for the action, text readable at 200 % zoom. Timing numbers live in [motion-craft.md](motion-craft.md).

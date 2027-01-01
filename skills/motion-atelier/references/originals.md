# Creating without a matching reference

Zero matches in the library is a normal design case, not a failure. The catalog gives you starting points; the subject gives you the design. This page is the method for turning a brief into an original direction that no template would have produced.

## Start from what the thing must do

Decide what the viewer should recognize in one second and what can wait for close inspection. List the hard boundaries: a fixed silhouette, an existing identity, an accessibility requirement, a format, a budget. Keep the two most important constraints in one sentence; they settle most later arguments.

Write the design sentence before anything else:

> For **[audience]** this **[thing]** should feel **[three adjectives]** so that **[action or understanding]**. It is **[the idea]**, seen through **[the look's source]**.

Example: "For night fishermen on a pier, this tide board should feel calm, exact and salty so that they can read the next high water from ten metres. It is a harbour clock, seen through enamelled pier signage."

The three adjectives are load-bearing: "calm, exact, salty" rules out bouncy motion (not exact), a glass card (not salty) and a violet gradient (none of the three).

## Derive the look from the subject

Every visible choice should be able to name its source. The subject has more of them than any template:

- **Palette**: real things in its world. A coffee roaster is kraft paper, roast brown, one ember red; a ferry pier is wet concrete, enamel white, tide-green, rust. Name five things and sample their colours.
- **Type**: the lettering the subject already has — stencils on crates, an engraving on a tool, a ticket, a signboard. Borrow the logic (weight, case, width), not a font file.
- **Material**: the one material the thing is really made of; it sets roughness, edges and weight, in 2D as in 3D.
- **Era and place**: the decade this audience would trust, one specific place at one hour. Take one convention from it instead of today's default.
- **Ritual**: the gesture people already make with the thing (tearing, pouring, tapping, folding). Let the motion echo it.

`python scripts/studio.py spark "<subject>"` seeds this step with random derivations, a constraint and a shift when the brief is wide open. Keep the picks that reveal something about the subject; ignore the rest.

## Generate independent alternatives

1. **Build three tiny studies without colour or texture.** For a screen, the order and width of text blocks. For a prop, its contour, centre of mass and one characteristic void. For motion, three frames: origin, decision, consequence. The studies must differ in structure, not in finish.
2. **Borrow from another field.** Pick a behaviour or structure and re-express it: a transit sign can teach a spell selector to announce the next available ability; the folded sections of an architectural drawing can teach a garment how to reveal layers; a seed catalogue can teach a settings page how to present variants. Leave the source's branding behind.
3. **Set a dominant visual language.** Name a primary geometry, one deliberate exception, a material hierarchy, a restrained region and one point of maximum contrast. The piece must still work with its signature effect switched off.
4. **Shift once if all three look alike.** Change the era by fifty years, the scale (stamp, billboard), the budget (zine, luxury catalogue), the medium (signage, packaging, instrument panel), the point of view (the maintenance worker, not the customer), the weather, or invert one expectation. A palette shift alone is a variation, not an alternative.
5. **Stress the options equally.** Score legibility at use size, fit to the brief, originality, feasibility and accessibility as pass, uncertain or fail, and record the observable reason for each failure. Reject a beautiful option that fails the core task; keep one successful detail from a weaker attempt when it reinforces the winner.
6. **Finish in order.** Rebuild the winning silhouette or layout at full size, then value, then colour, then texture and light, then detail, then motion. Check again in its use context. Save final files in the user's project, separate from the bundled samples.

## Pass the gate

Before committing, run the checks in [anti-slop.md](anti-slop.md): write the default an AI would produce, name the source of every visible choice, and name the one decision a stranger notices first. If you cannot, the direction is still a template.

## Name it and mix with care

Give new work its own name and never invent a catalog ID or require a matching asset. When two styles are mixed, one is dominant and the other lends a single axis (its palette, its motion, its finish); see [styles.md](styles.md) for the rules and the commands.

## Worked example, a prop

A reader needs a compass for a fictional underwater archive. The brief requires recognition in a dark scene and an obvious direction without text. Search for its purpose; if nothing matches, derive three concepts:

- A split shell creates a triangular opening toward the next shelf. The void stays readable without glow.
- A ribbon of bubbles points toward the target. Motion makes it easy to miss when paused.
- A folding paper fin points from the spine of a book. It conveys the archive, yet the folded tip could read as a bookmark.

Develop the shell with a single folded tip. Treat porcelain as the largest mass and copper as the narrow hinge colour. Leave the inside edge sharp in value. Close the two halves only on arrival and provide a static stamped checkmark for reduced motion. Verify recognition in silhouette, with the glow off, and at the smallest HUD size before calling the design successful.

## Worked example, an interface

A small ferry operator wants a departure board for a windy pier. The default an AI would make is a dark dashboard with glass cards, a violet accent and a centered title. The sources say otherwise: harbour clocks with enamel faces, stencil numbers on hulls, chalk on a slate by the ticket window, rust on the railings.

- Study 1: a column of enamel plates, one per sailing, with a clock face on top — order and width only.
- Study 2: a slate grid written in two weights, the next departure circled in chalk.
- Study 3: a strip of hull stencil: one large time, the destination underneath, nothing else.

Study 3 wins legibility at ten metres; it borrows the circled next departure from study 2. Palette from the pier: wet concrete, enamel white, tide-green and one rust accent as ink; type in a condensed stencil voice for times and a plain sans for notes; no rounded corners except where a hand touches the ticket button. Motion only when a departure changes: the row slides up like a mechanical split-flap settling (ease out, 320 ms), and a reduced-motion state swaps the text in place. The audit finds no gradient, no glow, no default font; the eye pass at 96 px wide still reads the time.

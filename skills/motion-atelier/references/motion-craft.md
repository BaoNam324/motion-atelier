# Motion craft

Timing, easing, weight and rhythm, independent of the tool. The output is numbers: durations, cubic-bezier curves, stagger offsets, spring configurations, frame rates.

## Decide the intent, then the numbers

What should the viewer feel: calm, trust, urgency, delight? A number set chosen before the feeling is always the default one. Write the three adjectives from the design sentence; they rule out families of motion (precise rules out overshoot; warm rules out mechanical snaps).

## Easing

Linear reads as robotic; reserve it for continuous loops (spinners, marquees, ambient drift) and for machinery that is meant to feel mechanical.

| Event | Curve | `cubic-bezier` | Typical duration |
|---|---|---|---|
| Enter / appear | Ease out: fast start, soft landing | `0.16, 1, 0.3, 1` | 300–500 ms |
| Exit / disappear | Ease in: slow start, fast end | `0.7, 0, 0.84, 0` | 200–300 ms |
| Reposition in view | Ease in out | `0.65, 0, 0.35, 1` | 300–400 ms |
| Playful, branded pop | Overshoot then settle | `0.34, 1.56, 0.64, 1` | 400–600 ms |
| Premium reveal | Emphasised deceleration | `0.22, 1, 0.36, 1` | 400–800 ms |

The eye forgives a slow start far more than a slow end: when in doubt, decelerate into rest. Two curves at most per piece: one in, one out. A third must justify itself.

## Timing and weight

| Element | Duration |
|---|---|
| Micro-interaction (hover, toggle, tap feedback) | 100–200 ms |
| UI transition (panel, modal, region) | 200–400 ms |
| Hero or full-screen move | 400–800 ms |
| Cinematic camera move | 800–2000 ms |

Distance and size scale duration: an icon moving 20 px and a panel moving 800 px must not share a duration. Add roughly 30–50 % when distance or area doubles, so perceived speed stays believable. Heavy objects start slowly and overshoot less; light objects snap and may bounce. System response budgets still win: under 100 ms feels instant, up to a second keeps flow, beyond that show progress.

## Stagger and rhythm

Never reveal a list, grid or group at once. Lists: 40–80 ms between items. Dense grids: 20–40 ms. Cap a group reveal at about 600–800 ms; shrink the offset or switch to distance-based stagger from an origin. Stagger in the direction the eye reads (top to bottom, or radiating from a focal point).

## Physics that sells it

- **Anticipation**: a small counter-move before the main action (a button dips to 0.95 before popping), 60–120 ms.
- **Follow-through and overlap**: attached parts settle 40–80 ms after the main body (a card lands, its label and shadow arrive late).
- **Arcs**: organic things travel on curves; straight-line translation of a living object looks mechanical.
- **Squash and stretch**: keep the volume; 10 % is plenty in UI, more only in full cartoon styles.
- **Smears and multiples**: for a very fast move, two or three in-between frames stretched along the path read faster than a blur.

## Three layers, two rules

Primary (the hero move), secondary (parts reacting to it), ambient (background life that never demands attention). **One-third rule, distance:** no element travels more than a third of the frame without an intermediate keyframe or a scale and opacity change. **One-third rule, simultaneity:** with three or more elements, no more than a third in active motion at once.

## Choreography across time

Map energy before timing moves: a low-energy open, a build, one peak, a settled end. Exactly one "wow" moment; a second cancels the first. Hold at least 0.5 s after any landing so the viewer can read; stillness after a fast sequence makes the next move hit harder. With music, land impacts and cuts on the beat: at 120 BPM a beat is 500 ms, an eighth note 250 ms; quantise to that grid. Never startle: no cut lands within a few frames of an unexpected loud hit unless the brief asks for it.

## Interactive and interruptible motion

Springs fit gestures and direct manipulation (they self-determine duration); duration plus easing fits timeline-locked sequences. Snappy spring: stiffness 300, damping 30, mass 1. Bouncy: 200 and 12. Heavy: 120 and 14. When interrupted, retarget from the current position and velocity and snap to the live value; never restart from zero.

## Reduced motion

Offer an equivalent that keeps every state readable: crossfade under 120 ms with zero displacement, a text or icon cue in place of a rotation, a static highlight instead of a sweep. Reduced motion is not no motion; it is no movement of large things.

## 3D, stop motion and film

Film runs 24 fps; animation "on twos" at 12 fps for a stop-motion and limited-animation feel; pixel and sprite motion lives on a fixed grid at 8–12 fps. Interpolate mechanical parts linearly, organic parts with Bézier ease; add follow-through on cloth and hair. Camera moves ease in and out; handheld noise is 0.5–1 px amplitude with slow drift, never shake.

## Data motion

Numbers ease to their value (0.8–1.2 s), never overshoot, and hold at least 0.5 s before anything else moves; axes stay still; crossfade between data states and never wipe a chart. Caption after the count, not during it.

## Diagnosing

| Symptom | Cause | Fix |
|---|---|---|
| Stiff, robotic | Linear or symmetric ease on an entrance | Ease out on enters, ease in on exits |
| Floaty, sluggish | Too long or too gentle | Cut duration by 30 %, sharpen the curve |
| Cheap, janky | Everything at once, one duration for all sizes | Stagger, scale duration by travel |
| Mechanical despite easing | No anticipation, follow-through or arcs | Add the physics above |
| Busy, noisy | Too many things moving, idle loops everywhere | One-third rule, one ambient layer, rest |
| Muddy 3D render | Bloom, oversmooth interpolation | Emissive only on light sources, mechanical parts linear |

## Checks

- Contact sheet of one move: frames every 50 ms; spacing should bunch at the slow end.
- Interruption test: reverse mid-move; nothing jumps or restarts.
- Reduced motion on: every state still legible.
- The hero lands on the beat; the reading holds after landings.

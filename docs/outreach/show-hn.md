# Show HN — draft

Chưa đăng. Đây là bản nháp để người duyệt sửa và gửi; xem cả `submissions.md`.

Not posted yet. A draft for the maintainer to edit and submit; see `submissions.md`.

---

## Title options

1. `Motion Atelier: an offline skill that gives an AI agent 190 real design styles and audits its output`
2. `I built an offline catalog of 190 real design styles so generated UI stops looking generated`
3. `A skill for coding agents that names the 23 tells of AI-designed interfaces`

Pick one. The first says what it is; the second leads with the number; the third
leads with the problem. HN prefers the first or third.

## First comment to post immediately after submitting

> I make UI and game art for a living, and every model I use eventually returns
> the same page: a violet gradient, three equal cards, and a font nobody chose.
>
> Motion Atelier is the folder I built so that stops being the default. It is one
> skill directory: 190 styles with an origin, the signatures you can check in any
> example, what breaks each one — including how models usually draw it wrong — and
> seven axes from shape to interface.
>
> The part I care about most is `slop_audit.py`. It scans HTML, CSS, JS, SVG and
> Markdown for 23 named tells, and every finding carries a reason and a
> replacement. It exits 1 on a high-severity tell, so it can sit in CI. If a tell
> is legitimate for your project you declare it with `slop-ok: <id>` and a reason
> instead of turning the check off.
>
> Everything runs offline on Python 3.9 standard library. No key, no network, no
> telemetry. The style catalog is JSON you can read.
>
> The demo page in `site/` holds its own before/after: the same brief written
> twice, and the left half is deliberately built from the tells the audit names.
> It passes `slop_audit.py site --strict` with one declared exception.
>
> Would find it useful to hear: which of the nine families do you actually reach
> for, and which tell do you think is missing?

## Questions to expect, and the honest answers

**Is this not just a prompt?**
It is a folder: JSON catalog, ten reference guides, seven Python scripts, and
`SKILL.md` describing a method. The scripts do the lookup and the checking; the
judgment is written down in the references.

**What is the catch?**
No catch and no pricing. MIT. The catalog was written by hand, so it is 190
styles and not every style that exists. Missing entries are the main thing
people will ask for — see `CONTRIBUTING.md`.

**Does the audit actually work, or is it vibes?**
It is 23 regex and custom checks with fixtures: `tests/fixtures/sloppy.html` is
expected to fail, `crafted.html` is expected to pass under `--strict`, and a
third file proves that `slop-ok` works. `python3 tests/check.py` runs twelve
checks in about four seconds.

**Why should I trust the style descriptions?**
Each record names a source — a studio, a decade, a print process, a film stock —
so you can check it. Where a record is an interpretation rather than a fact, it
is written as one.

**How is this different from the other design skills?**
Breadth plus a checker. Most cover motion or UI; this one covers illustration,
type, photography and film looks, 3D rendering and game worlds in the same
catalog, and it audits the result rather than only advising on it.

## Do not claim

- No user counts, no ratings, no endorsements, no benchmark scores. None exist yet.
- Do not say "top 1", "the best", or compare star counts with other skills.
- Do not promise a style that is not in `assets/styles/`.

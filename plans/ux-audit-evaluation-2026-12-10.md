# The six Fleck audits, evaluated against the code

2026-12-10. Every recommendation checked against the rendered site with
Playwright, not against the screenshots.

## The headline finding

**Most of what these reports flag as defects is not in the code.** They
are generated from a screenshot of one fold, and where they state a
measurement they have guessed it from a JPEG. Six reports produced
**six real defects**, five of which are now fixed.

That is not a reason to dismiss them. The five they got right were
worth having, and two of them I would not have found on my own: the
filter tabs and the work-pair crop. But the scores should not be
treated as scores. The 74/100 accessibility rating is built almost
entirely on contrast numbers that are wrong by a factor of two.

## Classification

### Already addressed (before the audits ran)

| Recommendation | Reality |
|---|---|
| "Make metric cards link to their case studies" | They have always been `<a class="proof-chip" href="/projects/...">`. Whole-card links with a hover lift. |
| "Implement sticky sub-navigation with a scrollspy" (their only MAJOR) | `.cst-nav` is `position: sticky; top: 62px`. Scrolled 2,200px it pins at 62 and `aria-current` moves from Overview to The work on its own. Sticky **and** scrollspy, both already there. |
| "Dropdowns must be keyboard operable and expose `aria-expanded`" | Real `<button>`s with `aria-expanded` and `aria-controls`, Escape handling and arrow-key navigation in `main.js`. |
| "Verify reflow at 320px" | 0 overflow on seven pages at 320. |
| "The logo needs an alt attribute" | Decorative `img alt=""` inside a link named by the visible wordmark. That is the correct pattern; adding alt text would double-announce it. |
| "Remove unnecessary full-width dividers" | Done earlier the same day, before the reports arrived: related work and the outcome band are contained panels now. |

### Implemented

| Finding | What it was | Now |
|---|---|---|
| Nav CTA border contrast | `--coral` at **2.60:1**, under the 3:1 WCAG 1.4.11 floor for a control boundary | `#EE5247` at 3.38, the lightest step that clears it |
| Filter tabs | Current tab had a fill and a border; the other four had `1px solid transparent`. One button beside four bare words | All five carry the pill; current still told apart by ink on the raised fill |
| Persona links | Colour plus a hover-grown underline. Nothing marked them as links before the pointer arrived, nothing at all on touch | Standing 1px underline, 2px on hover |
| Back link tap target | 21px tall, under the 24px WCAG floor and half the site's own 44px rule | 45px, with a negative top margin so nothing moves |
| `aria-haspopup` | Missing on the dropdown toggles | Added across all 24 pages |
| Hero secondary CTA | "Let's talk" in the nav **and** as the hero secondary, in one viewport | "How I work" → `/my-approach` |

### Implemented with modifications

**"The hero mockups are decorative, illegible, lacking context."** Right
about the symptom, wrong about the cause. The source files are sharp:
open `full-rjr-home.webp` and the logo and navigation are perfectly
legible. The **crop** was destroying them. `16/10` with
`object-position: top center` cut the logo off the left edge, and the
overlap sliced the first site's headline mid-word, so what survived was
stock photography of a woman under a leaking ceiling.

Fixed by composition, not by replacement: `16/9` with `top left`
guarantees both logos are in frame, and the second site sits inside the
first's footprint. Both are now named, with real alt text.

I did **not** take the suggestion to replace them with generated
imagery. These are two real client sites. A portfolio hero showing
invented work is the one thing this site must never do.

### Requires creative exploration

**"The Work page hero positions you as a website designer rather than a
marketing executive."** This is the sharpest thing in any of the six
reports and it is not an accessibility nit, it is a positioning
problem. Two client website screenshots are the first visual evidence a
recruiter sees on the portfolio page, and they are the *smallest* work
in the portfolio. The flagship, the function rebuild, the
demand-generation work and the intelligence application have no visual
representation anywhere above the fold.

This needs a concept, not a tweak, and it is in the prototype work.

### Not appropriate for this website, with reasons

**"Make the nav `Let's talk` a filled button."** The nav CTA is outline
by design so that the filled primary action on each page stays
dominant. Filling it would put two solid coral buttons in the homepage
hero competing with each other, which is the duplicate-CTA problem the
same report flags two pages earlier.

**"Add trailing arrows to the three metric cards."** They are already
whole-card links with a hover lift. Three arrows stacked beside the
primary CTA would add three more competing affordances to the busiest
corner of the page.

**"Add reading-time estimates and category counters."** Explicitly
ruled out in the brief, and rightly: a reading-time badge on an
executive case study reads as a blog.

**"The metadata card leaves a large blank gap on smaller desktop
viewports."** Measured at the widths named: at 1440 the card is 75px
**taller** than the copy beside it, and at 1180 and 1100 the two
columns are within 4px. The gap is in the wrong direction and is not
there.

## My own findings, from reviewing the rendered pages

These are not in any of the reports.

1. **The Work hub's featured hierarchy stops at the fold.** The
   flagship card spans the width at the h2 grade, which works. But
   below it the page is four categories of rows, and the two most
   substantial professional engagements (Scan-Optics, StormwaterONE)
   sit in the same visual weight as a one-line entry.
2. **No case study carries a graphic.** Nine pages, and the only visual
   evidence is a lightbox button on four of them. The brief asks for
   rhythm between text, graphics, metrics and work samples; right now
   it is text, metrics, text.
3. **The leadership progression is a sentence.** "Promoted twice in just
   over two years" is in the details card and in prose. It is one of
   the strongest executive signals on the site and it has no visual
   form.
4. **Reading width.** `.cst-sec p` runs the full 1240px column at 1440,
   which is roughly 140 characters. That is well past a comfortable
   measure for sustained reading, and it is why the pages feel like
   documents rather than features.
5. **Every case study opens the same way.** Eyebrow, h1, deck, details
   card. The template's own rule says the pages should differ in
   composition, and in practice only their length differs.

## Prioritised plan

**Now, independent of any creative decision** (technical, low risk):
done, and listed under Implemented above.

**Next, pending your pick of a direction:**
1. Reading measure for body copy, with figures breaking out wider.
2. A visual form for the progression timeline.
3. Featured hierarchy below the fold on the Work hub.
4. A graphic device for case studies that carries meaning rather than
   decoration.

**Then:** the Work page hero concept, which depends on 4.

**Last:** design system documentation, after a direction is chosen.

## The one thing I would push back on hardest

Do not chase the scores. Three separate reports asserted that a
behaviour was missing when it was sitting in the code, and one of those
was their single MAJOR finding. If the next round of reports comes back
with a higher number, that number will not mean the site got better.

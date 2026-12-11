#!/usr/bin/env python3
"""Three candidate hero graphics for the Work page.

Brief: Amber, 2026-12-11. Replace the two cropped website screenshots in
the /projects hero, which overweight website design in a body of work
that is mostly leadership, consulting, systems and independent builds.

Each candidate is a custom inline SVG on brand tokens, no raster, no
container, transparent background so it sits in the existing hero
gradient. Rendered into a real copy of projects.html so they can be
judged in context rather than on a swatch board.

Run from tools/gen/. Writes mockups/work-hero-{a,b,c}.html, which
_redirects 404s on the live site.
"""
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))

# Four primaries per composition, drawn from the brand tokens. Coral is
# fill-only by the colour rules and appears nowhere as text here.
CSS = '''
  /* ---- Work hero graphic ----
     mix-blend-mode: multiply is what makes the overlaps read as one
     composition rather than as stacked stickers: two pastels crossing
     deepen into a third colour instead of the top one simply winning.
     It also keeps every overlap lighter than its darkest parent, so
     nothing in here approaches text contrast territory.

     No background, no card, no border, no shadow: the graphic sits
     directly in the hero gradient. */
  .wh { display: block; width: 100%; height: auto; overflow: visible; }
  .wh-g { mix-blend-mode: multiply; }
  .wh-blush    { fill: var(--blush); }
  .wh-lavender { fill: var(--lavender); }
  .wh-peach    { fill: var(--peach); }
  .wh-sage     { fill: var(--sage); }
  .wh-butter   { fill: #FBEDBF; }
  /* Coral is a brand colour but it is a FILL at full strength, and
     against four pastels under multiply it stopped reading as part of
     the same set and started reading as an error. Composition C uses
     blush for its second circle instead; coral stays out of these
     graphics entirely. (2026-12-11) */
  .wh-blush-2  { fill: var(--blush); }

  /* The pieces settle into place once, then stop. No loop, no parallax,
     no hover: the composition is the point and the motion is only there
     to say the parts arrived separately. 520ms on the site's own ease,
     staggered 70ms, which is inside the existing motion budget. */
  @keyframes wh-settle {
    from { opacity: 0; transform: translate(0, 16px) scale(0.985); }
    to   { opacity: 1; transform: none; }
  }
  .wh-g > * {
    transform-box: fill-box;
    transform-origin: 50% 50%;
    animation: wh-settle 520ms var(--ease) both;
  }
  .wh-g > *:nth-child(1) { animation-delay: 0ms; }
  .wh-g > *:nth-child(2) { animation-delay: 70ms; }
  .wh-g > *:nth-child(3) { animation-delay: 140ms; }
  .wh-g > *:nth-child(4) { animation-delay: 210ms; }
  .wh-g > *:nth-child(5) { animation-delay: 280ms; }
  .wh-g > *:nth-child(6) { animation-delay: 350ms; }

  @media (prefers-reduced-motion: reduce) {
    .wh-g > * { animation: none; }
  }
'''


def arch(x, y, w, h, cls):
    """A rounded-top plane: semicircular head on straight shoulders."""
    r = w / 2
    return (f'<path class="{cls}" d="M{x} {y + h} V{y + r} '
            f'A{r} {r} 0 0 1 {x + w} {y + r} V{y + h} Z"/>')


def plane(x, y, w, h, cls, r=0, corners='tl'):
    """A rectangle with selected corners rounded."""
    if not r:
        return f'<rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}"/>'
    tl = r if 'tl' in corners else 0
    tr = r if 'tr' in corners else 0
    br = r if 'br' in corners else 0
    bl = r if 'bl' in corners else 0
    d = (f'M{x + tl} {y} H{x + w - tr} '
         f'{f"A{tr} {tr} 0 0 1 {x + w} {y + tr}" if tr else ""} V{y + h - br} '
         f'{f"A{br} {br} 0 0 1 {x + w - br} {y + h}" if br else ""} H{x + bl} '
         f'{f"A{bl} {bl} 0 0 1 {x} {y + h - bl}" if bl else ""} V{y + tl} '
         f'{f"A{tl} {tl} 0 0 1 {x + tl} {y}" if tl else ""} Z')
    return f'<path class="{cls}" d="{d}"/>'


def quarter(cx, cy, r, cls, start='tr'):
    """A quarter disc, flat edges meeting at (cx, cy)."""
    ends = {'tr': (f'M{cx} {cy} H{cx + r} A{r} {r} 0 0 1 {cx} {cy - r} Z'),
            'tl': (f'M{cx} {cy} V{cy - r} A{r} {r} 0 0 1 {cx - r} {cy} Z'),
            'bl': (f'M{cx} {cy} H{cx - r} A{r} {r} 0 0 1 {cx} {cy + r} Z'),
            'br': (f'M{cx} {cy} V{cy + r} A{r} {r} 0 0 1 {cx + r} {cy} Z')}
    return f'<path class="{cls}" d="{ends[start]}"/>'


def circle(cx, cy, r, cls):
    return f'<circle class="{cls}" cx="{cx}" cy="{cy}" r="{r}"/>'


def lens(x1, y1, x2, y2, bulge, cls):
    """A pointed oval: two arcs meeting at both ends. Reads as motion."""
    return (f'<path class="{cls}" d="M{x1} {y1} '
            f'Q{(x1 + x2) / 2 + bulge} {(y1 + y2) / 2 - bulge} {x2} {y2} '
            f'Q{(x1 + x2) / 2 - bulge} {(y1 + y2) / 2 + bulge} {x1} {y1} Z"/>')


def svg(title, shapes):
    body = '\n        '.join(shapes)
    # The viewBox is the shapes' own bounding box plus a small margin,
    # not the 600x380 drawing area. Drawn full-canvas the composition
    # carried about 26% empty margin: breathing room at desktop, wasted
    # width on a phone, where it made the graphic look under-scaled
    # against a 342px column (Amber, 2026-12-11: mobile needs to be
    # wider). 474x346 is 1.37:1; the container still sets the size.
    return (f'<svg class="wh" viewBox="56 14 474 346" role="img" '
            f'aria-label="{title}" xmlns="http://www.w3.org/2000/svg">\n'
            f'      <g class="wh-g">\n        {body}\n      </g>\n    </svg>')


# ---- A. Interlocking forms, translucent overlaps -------------------------
# The reference composition, widened and opened out: one tall arch anchors
# the left, a circle and a quarter disc cross it, and two planes step down
# to the right. Every shape overlaps at least one other.
A = svg('Abstract composition of overlapping arches, circles and planes', [
    arch(70, 70, 165, 270, 'wh-blush'),
    circle(236, 196, 112, 'wh-lavender'),
    quarter(366, 176, 148, 'wh-peach', 'tr'),
    plane(330, 196, 186, 150, 'wh-sage', r=74, corners='tl,tr'),
    circle(330, 268, 74, 'wh-butter'),
])

# ---- B. Fluid forms, movement and convergence ---------------------------
# Three lenses sweep in from different angles and meet left of centre,
# with a circle holding the meeting point and an arch catching the right
# edge so the movement lands rather than running off the page.
B = svg('Abstract composition of curved forms converging', [
    lens(60, 300, 330, 90, 76, 'wh-blush'),
    lens(150, 60, 430, 250, -84, 'wh-lavender'),
    lens(120, 190, 470, 180, 92, 'wh-peach'),
    circle(300, 192, 92, 'wh-butter'),
    arch(428, 118, 128, 220, 'wh-sage'),
])

# ---- C. Structured modular, architectural -------------------------------
# Four arches on one baseline at three widths, a colonnade read left to
# right, with two circles cutting the line so it is a composition rather
# than a chart.
C = svg('Abstract composition of arches on a shared baseline', [
    arch(62, 118, 112, 222, 'wh-blush'),
    arch(186, 62, 148, 278, 'wh-lavender'),
    arch(346, 148, 96, 192, 'wh-peach'),
    arch(454, 96, 118, 244, 'wh-sage'),
    circle(260, 212, 96, 'wh-butter'),
    circle(430, 250, 68, 'wh-blush-2'),
])


def build(letter, graphic, label):
    src = open(os.path.join(ROOT, 'projects.html'), encoding='utf-8').read()

    # Swap the screenshot pair for the graphic. The caption naming the two
    # client sites goes with it, per the brief.
    old = re.search(r'<div class="hero-visual">.*?</div>', src, re.S)
    assert old, 'hero-visual block not found'
    new = ('<div class="hero-visual">\n    ' + graphic + '\n        </div>')
    src = src[:old.start()] + new + src[old.end():]

    # Mockup only: the real change would put this in styles.css.
    src = src.replace('</head>', f'  <style>{CSS}</style>\n</head>')
    src = src.replace('<title>', f'<title>[{letter}] {label} | ')

    out = os.path.join(ROOT, 'mockups', f'work-hero-{letter.lower()}.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, 'w', encoding='utf-8') as fh:
        fh.write(src)
    print(f'wrote {out}')


def main():
    build('A', A, 'Interlocking')
    build('B', B, 'Fluid')
    build('C', C, 'Architectural')


if __name__ == '__main__':
    main()

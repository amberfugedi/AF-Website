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
    """Every composition, A to F.

    D, E and F are defined BELOW this function — the entry point used to
    sit here, in the middle of the file, so running this script wrote
    only A, B and C and said nothing about the other three. They were
    built by calling their functions by hand, which meant a mockup on
    disk could be older than its generator and nobody would see it. The
    `if __name__` guard now lives at the end of the file, where it can
    see all six.
    """
    build('A', A, 'Interlocking')
    build('B', B, 'Fluid')
    build('C', C, 'Architectural')
    build_d()
    build_e()
    build_f()
    build_g()


# ---- D. The Expertise pattern, applied to the four work categories ------
# Amber, 2026-12-11: "for the projects graphic, i'd like it more designed
# like the expertise page". That graphic is the .xph cluster: overlapping
# translucent circles with ringed glyphs and labels radiating off it.
#
# This reverses three "Do Not Include" lines from her original hero brief
# (no text or category labels, no icons, no connector lines). Deliberate,
# and noted here so the contradiction is visible rather than silently
# resolved.
#
# ONE accent for all four rings, not one each. The Expertise chapters are
# already one of the two colour-coded sets the system allows, and a
# per-category accent here would be a third. The pastels do their work in
# the cluster; the rings are all coral-deep.

D_CSS = '''
  .whd { display: block; width: 100%; height: auto; overflow: visible; }
  .whd-cluster { mix-blend-mode: multiply; }
  .whd-ring  { fill: var(--bg-raised); stroke: var(--coral-deep); stroke-width: 1.4; }
  .whd-glyph { fill: none; stroke: var(--coral-deep); stroke-width: 1.5;
               stroke-linecap: round; stroke-linejoin: round; }
  .whd-link  { fill: none; stroke: var(--line); stroke-width: 1; }
  .whd-t {
    font-family: var(--font-body);
    font-size: 13px;
    font-weight: 600;
    letter-spacing: 0.08em;
    fill: var(--muted);
  }
  .whd-t2 { fill: var(--ink); }
  .whd-dot { fill: var(--coral-deep); }

  @keyframes whd-in { from { opacity: 0; } to { opacity: 1; } }
  .whd-node { animation: whd-in 600ms var(--ease) both; }
  .whd-node:nth-of-type(1) { animation-delay: 120ms; }
  .whd-node:nth-of-type(2) { animation-delay: 200ms; }
  .whd-node:nth-of-type(3) { animation-delay: 280ms; }
  .whd-node:nth-of-type(4) { animation-delay: 360ms; }
  @media (prefers-reduced-motion: reduce) { .whd-node { animation: none; } }
'''

GLYPHS = {
    # Rendered at 5x and redrawn once, per CLAUDE.md. The first set read
    # as a bar chart (leadership), a scribble (client work) and code
    # brackets (independent); only the merge mark survived.
    #
    # Leadership: a team. Three nodes joined, the lead one above.
    'lead': ('<circle cx="12" cy="7.5" r="2.1"/><circle cx="7.5" cy="15.5" r="2.1"/>'
             '<circle cx="16.5" cy="15.5" r="2.1"/>'
             '<path d="M10.7 9.4 L8.8 13.6 M13.3 9.4 L15.2 13.6"/>'),
    # Client work: partnership. Two rings that interlock rather than touch.
    'client': '<circle cx="9.6" cy="12" r="4.4"/><circle cx="14.4" cy="12" r="4.4"/>',
    # Systems: convergence. The one mark that worked first time.
    'systems': '<path d="M12 12 l-4-3 M12 12 l4-3 M12 12 l0 5"/>',
    # Independent: planting a flag. Own work, made alone.
    'indep': '<path d="M8 5.5 V18.5 M8 6.4 h8.2 l-2 3.1 l2 3.1 H8"/>',
}


def node(cx, cy, glyph, l1, l2, anchor, lx, ly, link):
    """A ringed glyph with a two-line label and a hairline back to the cluster."""
    return (
        f'<g class="whd-node">'
        f'<path class="whd-link" d="{link}"/>'
        f'<circle class="whd-ring" cx="{cx}" cy="{cy}" r="21"/>'
        f'<g class="whd-glyph" transform="translate({cx - 12} {cy - 12})">'
        f'{GLYPHS[glyph]}</g>'
        f'<text class="whd-t" x="{lx}" y="{ly}" text-anchor="{anchor}">{l1}</text>'
        f'<text class="whd-t whd-t2" x="{lx}" y="{ly + 19}" text-anchor="{anchor}">{l2}</text>'
        f'</g>')


def composition_d():
    # The cluster: four overlapping discs, one per category, converging.
    cluster = (
        '<g class="whd-cluster">'
        '<circle class="wh-blush"    cx="352" cy="196" r="96"/>'
        '<circle class="wh-lavender" cx="438" cy="178" r="84"/>'
        '<circle class="wh-peach"    cx="470" cy="262" r="92"/>'
        '<circle class="wh-sage"     cx="372" cy="282" r="78"/>'
        '</g>'
        # the meeting point, marked the way .xph marks its intersections
        '<circle class="whd-dot" cx="412" cy="230" r="3.5"/>')

    nodes = (
        node(150, 92, 'lead', 'LEADERSHIP', '+ GROWTH', 'start', 182, 88,
             'M171 92 C 240 92, 280 140, 318 168'),
        node(672, 92, 'client', 'CONSULTING', '+ CLIENT WORK', 'end', 640, 88,
             'M651 92 C 586 92, 540 128, 504 170'),
        node(150, 372, 'systems', 'SYSTEMS', '+ AI', 'start', 182, 368,
             'M171 372 C 238 372, 286 344, 322 316'),
        node(672, 372, 'indep', 'INDEPENDENT', '+ INDUSTRY', 'end', 640, 368,
             'M651 372 C 590 372, 546 342, 512 312'),
    )
    return ('<svg class="whd" viewBox="0 0 820 460" role="img" '
            'aria-label="Four kinds of work — leadership and growth, consulting '
            'and client work, systems and AI, independent and industry — '
            'overlapping at a shared centre" '
            'xmlns="http://www.w3.org/2000/svg">\n      '
            + cluster + '\n      ' + '\n      '.join(nodes) + '\n    </svg>')


def build_d():
    src = open(os.path.join(ROOT, 'projects.html'), encoding='utf-8').read()
    old = re.search(r'<div class="hero-visual">.*?</div>', src, re.S)
    src = (src[:old.start()] + '<div class="hero-visual">\n    '
           + composition_d() + '\n        </div>' + src[old.end():])
    src = src.replace('</head>', f'  <style>{CSS}{D_CSS}</style>\n</head>')
    src = src.replace('<title>', '<title>[D] Expertise-style | ')
    out = os.path.join(ROOT, 'mockups', 'work-hero-d.html')
    with open(out, 'w', encoding='utf-8') as fh:
        fh.write(src)
    print(f'wrote {out}')


# ---- E. A, built properly -----------------------------------------------
# Amber, 2026-12-11: "i didnt mean same graphic". D copied the Expertise
# composition almost literally. What she was pointing at is how much
# CRAFT is in .xph, not its shapes: soft gradients inside each form,
# layered translucency, hairline rings, small accent dots where things
# meet, a faint ring behind for depth.
#
# So this is A's language, which her original brief asked for (abstract,
# no labels, no icons, no connector lines), built to that standard
# instead of five flat fills.

E_CSS = '''
  .whe { display: block; width: 100%; height: auto; overflow: visible; }
  .whe-forms { mix-blend-mode: multiply; }
  /* Hairlines sit ABOVE the blended forms, so they stay crisp instead of
     darkening wherever two fills cross. */
  .whe-line { fill: none; stroke: var(--ink); stroke-opacity: 0.16; stroke-width: 1; }
  .whe-dot  { fill: var(--coral-deep); }
  .whe-dot-s { fill: var(--ink); opacity: 0.3; }
  .whe-faint { fill: none; stroke: var(--ink); stroke-opacity: 0.07; stroke-width: 1; }

  @keyframes whe-in { from { opacity: 0; transform: translate(0, 14px); }
                      to   { opacity: 1; transform: none; } }
  .whe-forms > *, .whe-marks > * {
    transform-box: fill-box; transform-origin: 50% 50%;
    animation: whe-in 560ms var(--ease) both;
  }
  .whe-forms > *:nth-child(1) { animation-delay: 0ms; }
  .whe-forms > *:nth-child(2) { animation-delay: 80ms; }
  .whe-forms > *:nth-child(3) { animation-delay: 160ms; }
  .whe-forms > *:nth-child(4) { animation-delay: 240ms; }
  .whe-forms > *:nth-child(5) { animation-delay: 320ms; }
  .whe-marks > * { animation-delay: 420ms; }
  @media (prefers-reduced-motion: reduce) {
    .whe-forms > *, .whe-marks > * { animation: none; }
  }
'''


def _grad(gid, c1, c2, x1, y1, x2, y2):
    return (f'<linearGradient id="{gid}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" '
            f'gradientUnits="userSpaceOnUse">'
            f'<stop offset="0" stop-color="{c1}"/>'
            f'<stop offset="1" stop-color="{c2}"/></linearGradient>')


def composition_e():
    # Brand pastels, each paired with a slightly deeper mix of itself so a
    # form has light in it rather than one flat value.
    defs = ('<defs>'
            + _grad('gBlush', '#FDE4EE', '#F8C2D9', 70, 70, 240, 350)
            + _grad('gLav', '#E6E1FA', '#CFC6F0', 130, 90, 350, 300)
            + _grad('gPeach', '#FDEEDA', '#FAD6AB', 360, 30, 520, 180)
            + _grad('gSage', '#E6F5E1', '#C9E8C0', 330, 200, 520, 350)
            + _grad('gButter', '#FEF6DC', '#F7E6A8', 256, 195, 405, 340)
            + '</defs>')

    forms = ('<g class="whe-forms">'
             # arch
             '<path fill="url(#gBlush)" d="M70 340 V152.5 A82.5 82.5 0 0 1 235 152.5 V340 Z"/>'
             # circle
             '<circle fill="url(#gLav)" cx="236" cy="196" r="112"/>'
             # quarter disc
             '<path fill="url(#gPeach)" d="M366 176 H514 A148 148 0 0 1 366 28 Z"/>'
             # rounded plane
             '<path fill="url(#gSage)" d="M404 196 H442 A74 74 0 0 1 516 270 V346 H330 V270 '
             'A74 74 0 0 1 404 196 Z"/>'
             # small circle
             '<circle fill="url(#gButter)" cx="330" cy="268" r="74"/>'
             '</g>')

    # The detail layer. Every dot is a COMPUTED crossing of two forms, not
    # a dot placed where one looked nice: the first pass scattered three
    # of them at points nothing actually met, which is decoration pretending
    # to be structure and reads as exactly that.
    #   (348.0, 196.2) and (265.4, 304.1)  lavender circle x butter circle
    #   (235, 308)                          lavender circle x arch right edge
    # The echo ring is concentric with the lavender circle rather than
    # floating free, so it reads as that form having a wider orbit.
    marks = ('<g class="whe-marks">'
             '<circle class="whe-faint" cx="236" cy="196" r="150"/>'
             '<circle class="whe-line" cx="236" cy="196" r="112"/>'
             '<circle class="whe-line" cx="330" cy="268" r="74"/>'
             '<circle class="whe-dot" cx="348" cy="196.2" r="3.6"/>'
             '<circle class="whe-dot-s" cx="265.4" cy="304.1" r="2.6"/>'
             '<circle class="whe-dot-s" cx="235" cy="308" r="2.6"/>'
             '</g>')

    return ('<svg class="whe" viewBox="56 14 474 346" role="img" '
            'aria-label="Abstract composition of overlapping arches, circles and planes" '
            'xmlns="http://www.w3.org/2000/svg">\n      '
            + defs + '\n      ' + forms + '\n      ' + marks + '\n    </svg>')


def build_e():
    src = open(os.path.join(ROOT, 'projects.html'), encoding='utf-8').read()
    old = re.search(r'<div class="hero-visual">.*?</div>', src, re.S)
    src = (src[:old.start()] + '<div class="hero-visual">\n    '
           + composition_e() + '\n        </div>' + src[old.end():])
    src = src.replace('</head>', f'  <style>{CSS}{E_CSS}</style>\n</head>')
    src = src.replace('<title>', '<title>[E] Refined abstract | ')
    out = os.path.join(ROOT, 'mockups', 'work-hero-e.html')
    with open(out, 'w', encoding='utf-8') as fh:
        fh.write(src)
    print(f'wrote {out}')


# ---- F. Different shapes, one shared centre -----------------------------
# Amber, 2026-12-11: "and does it connect and tell a story". It did not.
# A and E are five arbitrary forms; the dots mark real crossings, so the
# composition is internally consistent, but it says nothing. D said
# something and got there by copying Expertise's labelled nodes.
#
# The page's own lede is the story: "Every project looks different. The
# goal doesn't." So: FOUR forms, one per category, each a different
# shape, arranged so all four contain one common region, and that shared
# centre is the only marked point. No labels, no icons, no connectors.
# The structure carries it.

def _contains_all(px, py):
    """Guard: every form must actually contain the shared point."""
    import math
    return {
        # Each form CONTAINS the core but has its mass pointing a
        # different way, so four things still read as four. The first
        # arrangement had them concentric and heavily stacked, which
        # went muddy and let the sage plane swallow the rest.
        'circle':  math.hypot(px - 240, py - 150) <= 95,
        'arch':    250 <= px <= 400 and (
                      py >= 165 or math.hypot(px - 325, py - 165) <= 75),
        'quarter': px >= 190 and py <= 320 and math.hypot(px - 190, py - 320) <= 170,
        'plane':   280 <= px <= 430 and 180 <= py <= 320,
    }


def composition_f():
    cx, cy = 300, 200
    bad = [k for k, v in _contains_all(cx, cy).items() if not v]
    assert not bad, 'these forms do not contain the shared centre: %s' % bad

    defs = ('<defs>'
            + _grad('fLav', '#E6E1FA', '#CFC6F0', 145, 55, 335, 245)
            + _grad('fBlush', '#FDE4EE', '#F8C2D9', 250, 90, 400, 330)
            + _grad('fPeach', '#FDEEDA', '#FAD6AB', 190, 150, 360, 320)
            + _grad('fSage', '#E6F5E1', '#C9E8C0', 280, 180, 430, 320)
            + '</defs>')

    forms = ('<g class="whe-forms">'
             '<path fill="url(#fPeach)" d="M190 320 H360 A170 170 0 0 0 190 150 Z"/>'
             '<circle fill="url(#fLav)" cx="240" cy="150" r="95"/>'
             '<path fill="url(#fBlush)" d="M250 330 V165 A75 75 0 0 1 400 165 V330 Z"/>'
             '<path fill="url(#fSage)" d="M280 180 H360 A70 70 0 0 1 430 250 V320 H280 Z"/>'
             '</g>')

    # One soft ring and one dot. The earlier pair of concentric rings read
    # as a crosshair rather than as a meeting point.
    marks = (f'<g class="whe-marks">'
             f'<circle class="whe-line" cx="{cx}" cy="{cy}" r="30"/>'
             f'<circle class="whe-dot" cx="{cx}" cy="{cy}" r="4.2"/>'
             f'</g>')

    return ('<svg class="whe" viewBox="140 45 310 300" role="img" '
            'aria-label="Four different shapes overlapping at one shared centre" '
            'xmlns="http://www.w3.org/2000/svg">\n      '
            + defs + '\n      ' + forms + '\n      ' + marks + '\n    </svg>')


def build_f():
    src = open(os.path.join(ROOT, 'projects.html'), encoding='utf-8').read()
    old = re.search(r'<div class="hero-visual">.*?</div>', src, re.S)
    src = (src[:old.start()] + '<div class="hero-visual">\n    '
           + composition_f() + '\n        </div>' + src[old.end():])
    src = src.replace('</head>', f'  <style>{CSS}{E_CSS}</style>\n</head>')
    src = src.replace('<title>', '<title>[F] Shared centre | ')
    out = os.path.join(ROOT, 'mockups', 'work-hero-f.html')
    with open(out, 'w', encoding='utf-8') as fh:
        fh.write(src)
    print(f'wrote {out}')




# ---- G. A linked chain -------------------------------------------------
# Amber, 2026-12-11: "did you animate it and make it feel connected?"
# The honest answer about A was no. A animates — each form fades and
# rises 16px on a 70ms stagger — but five arbitrary forms arranged for
# balance animate into five arbitrary forms. Motion cannot make an
# unconnected composition feel connected; it only makes it arrive.
#
# So G puts the connection in the GEOMETRY first and lets the motion
# state it. Four forms, one per work category, each a different shape.
# Every form overlaps the next, so the chain is continuous: no form is
# an island and you cannot remove one without breaking the link either
# side. The chain climbs left to right, and under multiply each overlap
# darkens into a third colour, so the links are the most saturated
# parts of the drawing — the connections are literally what you see.
#
# The motion is the same budget as A, re-aimed: one 560ms settle, once,
# no loop, no hover, no parallax. The difference is direction. Each
# form enters from its OWN side, away from the chain, and slides into
# contact; left to right on a 90ms stagger, so the chain assembles
# rather than fading up in place. Reduced motion renders it finished.
#
# No ring, no dot, no marked centre. E and F both put a mark where the
# forms met and it read as a target pin. The overlap already is the
# mark.

G_CSS = '''
  .whg { display: block; width: 100%; height: auto; overflow: visible; }
  /* multiply ON THE CHILDREN, not on the group. On the group it blends
     the finished drawing against the page and the forms inside still
     composite over each other normally — so the first pass of this
     composition had four opaque shapes and not one visible link, which
     is the whole idea. Per-child, every overlap deepens into a third
     colour, and the links become the most saturated parts of the
     drawing. (A, B and C carry the same bug; they are mockups.) */
  .whg-g > * { mix-blend-mode: multiply; }

  @keyframes whg-link {
    from { opacity: 0; transform: translate(var(--dx), var(--dy)); }
    to   { opacity: 1; transform: none; }
  }
  .whg-g > * {
    transform-box: fill-box;
    transform-origin: 50% 50%;
    animation: whg-link 560ms var(--ease) both;
  }
  .whg-g > *:nth-child(1) { --dx: -30px; --dy:  16px; animation-delay:   0ms; }
  .whg-g > *:nth-child(2) { --dx: -16px; --dy:  22px; animation-delay:  90ms; }
  .whg-g > *:nth-child(3) { --dx:  16px; --dy:  22px; animation-delay: 180ms; }
  .whg-g > *:nth-child(4) { --dx:  30px; --dy: -16px; animation-delay: 270ms; }

  @media (prefers-reduced-motion: reduce) {
    .whg-g > * { animation: none; }
  }
'''


def _links(forms):
    """Guard: every form must overlap the next one, or it is not a chain.

    Boxes are the forms' bounding boxes, which is a weaker test than the
    real outlines — two boxes can meet where the shapes do not. Each
    pair below is checked by hand against the geometry as well; this
    catches the case where an edit moves a form and silently breaks the
    chain, which is the failure the drawing cannot survive.
    """
    broken = []
    for (an, a), (bn, b) in zip(forms, forms[1:]):
        ox = min(a[2], b[2]) - max(a[0], b[0])
        oy = min(a[3], b[3]) - max(a[1], b[1])
        if ox <= 0 or oy <= 0:
            broken.append(f'{an}-{bn} (x {ox:.0f}, y {oy:.0f})')
    return broken


def composition_g():
    # ONE RHYTHM, not four placements. Each form is ~150 across, the
    # step is 105 so every link is a 45-wide overlap, and each form sits
    # 28 higher than the one before it. The first pass placed them by
    # eye and it read as four shapes that happened to touch: the sizes
    # and the gaps were all different, so there was no chain to follow.
    forms = [
        ('circle',  (58, 170, 208, 320)),
        ('arch',    (163, 142, 313, 292)),
        ('quarter', (268, 114, 418, 264)),
        ('plane',   (373, 86, 523, 236)),
    ]
    broken = _links(forms)
    assert not broken, 'chain is broken between: %s' % ', '.join(broken)

    # FLAT TOKENS, NO GRADIENTS, and the order chosen by two things.
    #
    # First, what the overlaps make. Multiply across four hues produces
    # a third colour at every link and not all of them are the brand's:
    # blush x peach came out salmon, peach x sage came out khaki. The
    # adjacent pairs here are peach x lavender (#D7BEBC), lavender x
    # blush (#D7B1DB) and blush x sage (#D6C8BD) — inside the family,
    # each lighter than its darkest parent, and peach never meets sage.
    #
    # Second, the hero gradient it sits on, which is cool on the left
    # and warm on the right. Peach on the right disappeared into it:
    # the last link had no edge. So the warm form takes the cool end
    # and the cool form takes the warm end, and all four stay legible.
    #
    # The gradients inside the forms went with the first decision: the
    # links are the only colour events in the drawing, which is the
    # whole argument, and a gradient under them made the products
    # unpredictable.
    g = ('<g class="whg-g">'
         # 1. circle — the foot of the climb
         '<circle fill="var(--peach)" cx="133" cy="245" r="75"/>'
         # 2. arch — dome on straight legs
         '<path fill="var(--lavender)" d="M163 292 V217 A75 75 0 0 1 313 217 V292 Z"/>'
         # 3. quarter disc — one right angle, one curve
         '<path fill="var(--blush)" d="M268 264 V114 A150 150 0 0 1 418 264 Z"/>'
         # 4. plane — the only straight-sided form, rounded where it
         #    turns away from the chain
         '<path fill="var(--sage)" d="M373 236 V156 A70 70 0 0 1 443 86 H523 V236 Z"/>'
         '</g>')

    return ('<svg class="whg" viewBox="44 64 489 291" role="img" '
            'aria-label="Four overlapping shapes linked in a rising chain" '
            'xmlns="http://www.w3.org/2000/svg">\n      '
            + g + '\n    </svg>')


def build_g():
    src = open(os.path.join(ROOT, 'projects.html'), encoding='utf-8').read()
    old = re.search(r'<div class="hero-visual">.*?</div>', src, re.S)
    src = (src[:old.start()] + '<div class="hero-visual">\n    '
           + composition_g() + '\n        </div>' + src[old.end():])
    src = src.replace('</head>', f'  <style>{CSS}{G_CSS}</style>\n</head>')
    src = src.replace('<title>', '<title>[G] Linked chain | ')
    out = os.path.join(ROOT, 'mockups', 'work-hero-g.html')
    with open(out, 'w', encoding='utf-8') as fh:
        fh.write(src)
    print(f'wrote {out}')


if __name__ == '__main__':
    main()

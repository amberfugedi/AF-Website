#!/usr/bin/env python3
"""Refine the "made you look." wordmark into three variants.

Source: merch/recraft/myl-redraw-1.svg, Recraft's vector redraw of Amber's
design. Each letter is lifted out as its own shape, then:

- the two eye o's are rebuilt from the plain o in "you", so they carry the
  same stroke weight as every other letter and the eye lives in the counter;
- every letter sits on one baseline (round letters keep a small overshoot);
- spacing is set from a table, not from the trace.

Variants (pupil position is (dx, dy) as a fraction of the free travel
inside the counter; -1 is fully left/up, +1 fully right/down):

  glance    both pupils up and to the left, back toward the reader's
            start of the line. Curious.
  side-eye  pupils right and low, at the full stop. Knowing.
  stitch    embroidery-safe: looser spacing, bigger full stop, and each
            pupil fused to the counter wall, so there is no free-floating
            dot or hairline gap for a needle to lose.

Writes merch/wordmark/<variant>.png (black on transparent, 4000 px wide)
and <variant>-eyes.png (the two eye o's alone, a supporting graphic).
"""
import io
import os

import cairosvg
import numpy as np
from PIL import Image, ImageDraw, ImageOps
from scipy import ndimage

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
SRC = os.path.join(ROOT, "merch", "recraft", "myl-redraw-1.svg")
OUT = os.path.join(ROOT, "merch", "wordmark")
os.makedirs(OUT, exist_ok=True)

png = cairosvg.svg2png(url=SRC, output_width=4000, background_color="white")
grey = ImageOps.invert(Image.open(io.BytesIO(png)).convert("L"))
grey = grey.crop(grey.getbbox())
G = np.array(grey)
lab, _ = ndimage.label(G > 128)
objs = ndimage.find_objects(lab)

# Components by left edge, in reading order, pupils and eye rings dropped.
comps = []
for i, s in enumerate(objs):
    area = (lab[s] == i + 1).sum()
    if area > 5000:
        comps.append((s[1].start, i + 1, s, area))
comps.sort()
names = "m a d e y o u l O p O p k .".split()
# The trace gives: m a d e y o u l [ring][pupil][ring][pupil] k . with the
# pupils interleaved by x; drop rings and pupils, keep the rest.
glyphs = {}
order = []
for (x, idx, s, area), name in zip(comps, names):
    if name in ("O", "p"):
        continue
    key = name if name not in glyphs else name + "2"
    mask = np.where(lab[s] == idx, G[s], 0).astype(np.uint8)
    glyphs[key] = (Image.fromarray(mask), s[0].start, s[0].stop)
    order.append(key)

O_IMG, O_TOP, O_BOT = glyphs["o"]
BASE = 480          # common baseline (px in source scale)
OVERSHOOT = {"o": 6, "e": 4, "d": 4, "a": 2, "u": 4, "O": 6, ".": 0}


# The eye o: the outer shape of Amber's own eye o (the first ring in the
# trace), filled, with an upright oval counter cut so its side walls match
# the stem weight of the plain o. Upright counters read as eyes; the
# slanted counter of a text o reads as a squint.
_ring = [c for c in comps if c[3] < 40000 and c[3] > 25000][0]
_s = _ring[2]
OUTER = ndimage.binary_fill_holes(lab[_s] == _ring[1])
EYE_TOP, EYE_BOT = _s[0].start, _s[0].stop
_o = np.array(O_IMG) > 128
_row = _o[_o.shape[0] // 2]
_xs = np.nonzero(_row)[0]
_inner = np.nonzero(~_row[_xs[0]:_xs[-1]])[0]
SIDE = _inner[0]                         # left wall thickness at mid-height
TOPW = SIDE * 0.62                       # thinner top and bottom, as the o


_k = (O_BOT - O_TOP) * 1.04 / OUTER.shape[0]
OUTER = np.array(Image.fromarray((OUTER * 255).astype(np.uint8)).resize(
    (round(OUTER.shape[1] * _k), round(OUTER.shape[0] * _k)), Image.LANCZOS)) > 128


def eye(dx, dy, fused):
    h, w = OUTER.shape
    yy, xx = np.mgrid[0:h, 0:w]
    ys, xs = np.nonzero(OUTER)
    cx, cy = (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2
    # Counter proportions from Amber's original eye o: open enough for the
    # pupil to travel, walls as heavy as the l beside it.
    a = (xs.max() - xs.min()) / 2 * 0.46      # counter half-width
    b = (ys.max() - ys.min()) / 2 * 0.64      # counter half-height
    counter = ((xx - cx) / a) ** 2 + ((yy - cy) / b) ** 2 <= 1
    r = a * (0.84 if fused else 0.80)
    gap = 0 if fused else a * 0.10
    tx, ty = a - r - gap, b - r - gap
    if fused:
        tx, ty = a - r * 0.55, b - r * 0.55
    px, py = cx + dx * tx, cy + dy * ty
    pupil = (xx - px) ** 2 + (yy - py) ** 2 <= r * r
    shape = (OUTER & ~counter) | (pupil & OUTER)
    # keep the trace's soft edge on the outside
    return Image.fromarray((shape * 255).astype(np.uint8)).filter(
        __import__("PIL.ImageFilter", fromlist=["x"]).GaussianBlur(1.2))


VARIANTS = {
    # name: (pupils [(dx,dy),(dx,dy)], fused, tracking px, word space px,
    #        full-stop scale)
    "glance":   ([(-0.85, -0.55), (-0.85, -0.55)], False, 10, 118, 1.0),
    "side-eye": ([(0.9, 0.45), (0.9, 0.2)], False, 10, 118, 1.0),
    "stitch":   ([(-0.9, -0.5), (-0.9, -0.5)], True, 26, 140, 1.25),
}
# Optical pair adjustments (px, added to tracking), from the trace's own
# fitting: y tucks under the o, a and d sit close in the m-a-d run.
PAIRS = {("y", "o"): -55, ("m", "a"): -6, ("l", "O"): -4, ("O2", "k"): -8,
         ("k", "."): 4}


def build(name, pupils, fused, track, space, stop_scale):
    seq = []
    for k in order:
        if k == "l":
            seq.append(("l", glyphs["l"]))
            seq.append(("O", (eye(*pupils[0], fused), EYE_TOP, EYE_BOT)))
            seq.append(("O2", (eye(*pupils[1], fused), EYE_TOP, EYE_BOT)))
            continue
        img, top, bot = glyphs[k]
        if k == "." and stop_scale != 1:
            img = img.resize((round(img.width * stop_scale),
                              round(img.height * stop_scale)), Image.LANCZOS)
            top = bot - img.height
        seq.append((k, (img, top, bot)))
    W = sum(g[1][0].width for g in seq) + 40 * len(seq) + 3 * space
    canvas = Image.new("L", (W, 760), 0)
    x, prev = 20, None
    for k, (img, top, bot) in seq:
        base = k.rstrip("2")
        if prev is not None:
            gap = track + PAIRS.get((prev, k), 0)
            if k == "y" or (k == "l" and prev == "u"):
                gap = space
            x += gap
        is_desc = base == "y"
        if is_desc:
            y = BASE - (glyphs["u"][2] - glyphs["y"][1]) + (glyphs["y"][1] - glyphs["u"][1]) + 0
            y = top + (BASE - glyphs["u"][2])  # keep y's own drop
        else:
            y = BASE + OVERSHOOT.get(base, 0) - img.height
        canvas.paste(img, (x, y + 60), img)
        x += img.width
        prev = k
    canvas = canvas.crop(canvas.getbbox())
    return canvas


def save(mask, path, width=4000):
    m = mask.resize((width, round(mask.height * width / mask.width)),
                    Image.LANCZOS)
    rgba = Image.new("RGBA", m.size, (0, 0, 0, 0))
    rgba.putalpha(m)
    rgba.save(path, optimize=True)


for name, (pupils, fused, track, space, stop) in VARIANTS.items():
    wm = build(name, pupils, fused, track, space, stop)
    save(wm, os.path.join(OUT, f"{name}.png"))
    e1, e2 = eye(*pupils[0], fused), eye(*pupils[1], fused)
    pair = Image.new("L", (e1.width * 2 + track + 24, e1.height), 0)
    pair.paste(e1, (0, 0))
    pair.paste(e2, (e1.width + track + 24, 0), e2)
    save(pair, os.path.join(OUT, f"{name}-eyes.png"), 1600)
    print(name, wm.size)

#!/usr/bin/env python3
"""Reference sheets for the three "made you look." concepts.

Each sheet shows a concept's marks in one ink on a plain ground. They feed
Recraft image_edit as the artwork reference for mockups; production files
come from build_artwork.py once a concept is approved.

  python3 concept_sheets.py /path/to/fonts OUTDIR
"""
import io
import os
import sys

import cairosvg
from PIL import Image, ImageOps

from typeset import outline

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
FONTS, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)


def svg_mask(path=None, data=None, w=4000):
    png = cairosvg.svg2png(url=path, bytestring=data, output_width=w,
                           background_color="white")
    m = ImageOps.invert(Image.open(io.BytesIO(png)).convert("L"))
    m = m.point(lambda v: 0 if v < 24 else min(255, int((v - 24) * 255 / 200)))
    return m.crop(m.getbbox())


def text_mask(font, text, tracking=0.0):
    d, (x0, y0, x1, y1) = outline(os.path.join(FONTS, font), text, tracking)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0} {y0} '
           f'{x1 - x0} {y1 - y0}"><path d="{d}"/></svg>')
    return svg_mask(data=svg.encode())


def fit(m, w=None, h=None):
    if w:
        return m.resize((round(w), round(m.height * w / m.width)), Image.LANCZOS)
    return m.resize((round(m.width * h / m.height), round(h)), Image.LANCZOS)


def sheet(name, items, ink, ground, W=2400, H=1600):
    img = Image.new("RGB", (W, H), ground)
    solid = Image.new("RGB", (W, H), ink)
    for m, cx, cy in items:
        img.paste(solid.crop((0, 0) + m.size),
                  (round(cx - m.width / 2), round(cy - m.height / 2)), m)
    img.save(os.path.join(OUT, name + ".png"))
    print(name)


WORDMARK = svg_mask(os.path.join(ROOT, "merch/recraft/myl-redraw-1.svg"))
EYES = svg_mask(os.path.join(ROOT, "merch/concepts/side-eye.svg"))
ITALIC = text_mask("Newsreader_ital_wght_1_400.ttf", "made you look.")
AF = text_mask("Newsreader_ital_wght_0_500.ttf", "af.")
CAPS = text_mask("Manrope_wght_600.ttf", "MADE YOU LOOK.", 0.25)

CREAM, INK = (242, 230, 207), (46, 42, 39)
ground = (250, 247, 242)

# 1 Look Twice: the retro wordmark with eye o's, af. small beneath.
sheet("c1-look-twice", [(fit(WORDMARK, w=1900), 1200, 700),
                        (fit(AF, h=110), 1200, 1130)], INK, ground)
# 2 Small Print: Newsreader italic, quiet, af. as a separate signature.
sheet("c2-small-print", [(fit(ITALIC, w=1500), 1200, 720),
                         (fit(AF, h=110), 1200, 1100)], INK, ground)
# 3 Side Eye: the glancing eyes, tracked Manrope caps beneath.
sheet("c3-side-eye", [(fit(EYES, w=1100), 1200, 640),
                      (fit(CAPS, w=1000), 1200, 1020),
                      (fit(AF, h=90), 1200, 1260)], INK, ground)

#!/usr/bin/env python3
"""Options for the af. signature, built glyph by glyph.

Each option sets a, f and the full stop separately so the spacing and the
stop are controlled, not left to the font's defaults.

  python3 af_options.py FONTS_DIR RETRO_PNG OUT_DIR
FONTS_DIR holds static Newsreader instances named NR_o<opsz>_w<wght>.ttf,
made from the variable font with fontTools varLib.instancer.
"""
import io
import os
import sys

import cairosvg
import numpy as np
from PIL import Image, ImageDraw, ImageOps

from typeset import outline

FONTS, RETRO, OUT = sys.argv[1:4]
os.makedirs(OUT, exist_ok=True)


def glyph(font, ch):
    d, (x0, y0, x1, y1) = outline(os.path.join(FONTS, font), ch)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0} {y0} '
           f'{x1 - x0} {y1 - y0}"><path d="{d}"/></svg>')
    scale = 2.0  # px per font unit
    png = cairosvg.svg2png(bytestring=svg.encode(),
                           output_width=round((x1 - x0) * scale),
                           background_color="white")
    m = ImageOps.invert(Image.open(io.BytesIO(png)).convert("L"))
    return m, round(y1 * scale)  # mask, px below baseline (descent)


def compose(font, gap_af, gap_stop, dot=None):
    """gap_* in px at 2 px/unit; negative overlaps. dot: diameter px for a
    round full stop, else the font's own."""
    a, ad = glyph(font, "a")
    f, fd = glyph(font, "f")
    if dot:
        s = Image.new("L", (dot * 4, dot * 4), 0)
        ImageDraw.Draw(s).ellipse([0, 0, dot * 4 - 1, dot * 4 - 1], fill=255)
        p, pd = s.resize((dot, dot), Image.LANCZOS), 0
    else:
        p, pd = glyph(font, ".")
    parts = [(a, ad, 0), (f, fd, gap_af), (p, pd, gap_stop)]
    H = max(m.height - d for m, d, _ in parts) + 40
    W = sum(m.width + g for m, _, g in parts) + 80
    c = Image.new("L", (W, H + 40), 0)
    x, base = 40, H
    for m, d, g in parts:
        x += g
        c.paste(m, (x, base - (m.height - d)), m)
        x += m.width
    return c.crop(c.getbbox())


def retro():
    g = ImageOps.invert(Image.open(RETRO).convert("L"))
    g = g.point(lambda v: 0 if v < 40 else min(255, int((v - 40) * 255 / 160)))
    return g.crop(g.getbbox())


def stem_dot(font):
    f, _ = glyph(font, "f")
    return int((np.array(f)[f.height * 3 // 4] > 128).sum() * 1.05)


def hx(font):
    """x-height of the a in px: spacing is set as a fraction of it."""
    return glyph(font, "a")[0].height


S, D = "NR_o6_w700.ttf", "NR_o72_w700.ttf"
OPTIONS = {
    "1-current": compose("Newsreader_ital_wght_0_500.ttf", 0, 0),
    # heavier, low optical size (sturdy at label sizes), tight, round stop
    "2-sturdy": compose(S, round(-0.02 * hx(S)), round(-0.14 * hx(S)),
                        dot=stem_dot(S)),
    # f's crossbar runs into the a's shoulder: one shape, not two letters
    "3-joined": compose(S, round(-0.10 * hx(S)), round(-0.14 * hx(S)),
                        dot=stem_dot(S)),
    # display cut: more contrast, for large uses only
    "4-display": compose(D, round(-0.04 * hx(D)), round(-0.12 * hx(D))),
    # drawn by Recraft in the wordmark's own retro serif
    "5-cousin": retro(),
}
for name, m in OPTIONS.items():
    rgba = Image.new("RGBA", m.size, (0, 0, 0, 0))
    rgba.putalpha(m)
    rgba.save(os.path.join(OUT, name + ".png"))
    print(name, m.size)

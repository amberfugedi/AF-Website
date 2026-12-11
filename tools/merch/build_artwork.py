#!/usr/bin/env python3
"""Build print-ready artwork for the "made you look." collection.

The marks are Recraft's: the wordmark (merch/recraft/wordmark-1.svg) and the
af. signature (merch/recraft/af-1.svg). Recraft draws counters as cream
shapes on top of dark ones rather than as holes, so the SVGs cannot go to a
printer as-is: a DTG press would lay down cream ink in every bowl. Each mark
is rendered large, its darkness becomes the alpha channel, and it is filled
with one ink on a transparent canvas. The result is a single-colour PNG with
true holes.

Every file is composed on the provider's real print canvas, in pixels, so it
goes to Printify at scale 1, centred. Two inks: INK for light blanks, CREAM
for dark ones.

Run from tools/merch/ with the fonts directory as the only argument:
  python3 build_artwork.py /path/to/fonts
Manrope (for the neck label's address line) comes from that directory.
"""
import io
import os
import sys

import cairosvg
from PIL import Image, ImageOps

from typeset import outline

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
OUT = os.path.join(ROOT, "merch", "artwork")
RECRAFT = os.path.join(ROOT, "merch", "recraft")
FONTS = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

INKS = {"ink": (0x2E, 0x2A, 0x27), "cream": (0xFD, 0xF9, 0xF5)}
DPI = 300


def mask_from_svg(path, render_w=6000):
    """Render an SVG, return a cropped L-mode mask: 255 where the mark is."""
    png = cairosvg.svg2png(url=path, output_width=render_w,
                           background_color="white")
    grey = Image.open(io.BytesIO(png)).convert("L")
    mask = ImageOps.invert(grey)
    # Recraft's cream background is not pure white; clip the faint floor so
    # it does not print as a tint.
    mask = mask.point(lambda v: 0 if v < 24 else min(255, int((v - 24) * 255 / 200)))
    return mask.crop(mask.getbbox())


def mask_from_text(font, text, tracking=0.0):
    d, (x0, y0, x1, y1) = outline(font, text, tracking)
    w, h = x1 - x0, y1 - y0
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0} {y0} {w} {h}">'
           f'<path fill="#000" d="{d}"/></svg>')
    png = cairosvg.svg2png(bytestring=svg.encode(), output_width=3000,
                           background_color="white")
    m = ImageOps.invert(Image.open(io.BytesIO(png)).convert("L"))
    return m.crop(m.getbbox())


WORDMARK = mask_from_svg(os.path.join(RECRAFT, "wordmark-1.svg"))
AF = mask_from_svg(os.path.join(RECRAFT, "af-1.svg"))
URL = mask_from_text(os.path.join(FONTS, "Manrope_wght_600.ttf"),
                     "AMBERFUGEDI.COM", 0.2)


def placed(mask, cx, cy, width_px=None, height_px=None):
    if width_px:
        size = (round(width_px), round(mask.height * width_px / mask.width))
    else:
        size = (round(mask.width * height_px / mask.height), round(height_px))
    m = mask.resize(size, Image.LANCZOS)
    return m, (round(cx - size[0] / 2), round(cy - size[1] / 2))


def write(name, W, H, items, rgb):
    alpha = Image.new("L", (W, H), 0)
    for m, xy in items:
        alpha.paste(m, xy, m)
    img = Image.new("RGBA", (W, H), rgb + (0,))
    img.putalpha(alpha)
    img.save(os.path.join(OUT, name + ".png"), dpi=(DPI, DPI), optimize=True)
    print(f"{name}: {W}x{H}")


for ink, rgb in INKS.items():
    # Beanie, AS Colour 1107 (blueprint 5385): front embroidery 1200x675 =
    # 4 x 2.25 in. The signature alone, 0.9 in tall. af-1 is the heaviest of
    # Recraft's set: no hairlines, so every stroke clears the 0.05 in
    # minimum stitch width at this size.
    write(f"beanie-af-{ink}", 1200, 675,
          [placed(AF, 600, 337, height_px=0.9 * DPI)], rgb)

    # Tee, Stanley/Stella Creator 2.0 (3169): front_dtg canvas at L is
    # 4200x5400 = 14 x 18 in. Left-chest wordmark 4.5 in wide on the
    # wearer's left (viewer's right).
    write(f"tee-front-{ink}", 4200, 5400,
          [placed(WORDMARK, 4200 * 0.68, 3.4 * DPI, width_px=4.5 * DPI)], rgb)
    # Back: the signature under the collar, 0.8 in tall.
    write(f"tee-back-{ink}", 4200, 5400,
          [placed(AF, 2100, 1.4 * DPI, height_px=0.8 * DPI)], rgb)

    # Crewneck, Stanley/Stella Changer 2.0 (2674): front canvas at L+
    # 3600x4110 = 12 x 13.7 in. Centred chest wordmark, 8.5 in wide.
    write(f"crew-front-{ink}", 3600, 4110,
          [placed(WORDMARK, 1800, 3.2 * DPI, width_px=8.5 * DPI)], rgb)

    # Inside neck label (DTF), 600x600 = 2 x 2 in: signature, wordmark,
    # address.
    write(f"label-neck-{ink}", 600, 600,
          [placed(AF, 300, 205, height_px=200),
           placed(WORDMARK, 300, 405, width_px=430),
           placed(URL, 300, 490, width_px=330)], rgb)

    # Mugs (blueprint 478). Sublimation wrap; the handle sits on the seam,
    # so the faces centre near 0.23 and 0.77.
    for oz, (W, H) in {"11oz": (2475, 1155), "15oz": (2475, 1275)}.items():
        write(f"mug-{oz}-{ink}", W, H,
              [placed(WORDMARK, W * 0.77, H / 2, width_px=W * 0.30),
               placed(AF, W * 0.23, H / 2, height_px=H * 0.34)], rgb)

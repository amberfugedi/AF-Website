#!/usr/bin/env python3
"""Build print-ready artwork for the "made you look." collection.

Every file is composed on the provider's real print canvas, in pixels, so it
can go to Printify at scale 1, centred, with no further placement maths. Each
artwork exists in two inks: INK for light blanks, CREAM for dark blanks.

Run from tools/merch/ with the fonts directory as the only argument:
  python3 build_artwork.py /path/to/fonts
Writes SVG + PNG pairs to merch/artwork/.
"""
import os
import sys

import cairosvg

from typeset import outline

FONTS = sys.argv[1]
OUT = os.path.join(os.path.dirname(__file__), "..", "..", "merch", "artwork")
os.makedirs(OUT, exist_ok=True)

ITALIC = os.path.join(FONTS, "Newsreader_ital_wght_1_500.ttf")
ROMAN_600 = os.path.join(FONTS, "Newsreader_ital_wght_0_600.ttf")
MANROPE = os.path.join(FONTS, "Manrope_wght_600.ttf")

INKS = {"ink": "#2E2A27", "cream": "#FDF9F5"}
DPI = 300


def word(font, text, tracking=0.0):
    d, (x0, y0, x1, y1) = outline(font, text, tracking)
    return {"d": d, "x0": x0, "y0": y0, "w": x1 - x0, "h": y1 - y0}


def place(w, cx, cy, width_px=None, height_px=None):
    """Return an SVG <path> placing outlined text centred on (cx, cy)."""
    s = width_px / w["w"] if width_px else height_px / w["h"]
    tx = cx - (w["x0"] + w["w"] / 2) * s
    ty = cy - (w["y0"] + w["h"] / 2) * s
    return f'<path transform="translate({tx:.2f} {ty:.2f}) scale({s:.5f})" d="{w["d"]}"/>'


def write(name, W, H, paths, fill):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
           f'viewBox="0 0 {W} {H}"><g fill="{fill}">{"".join(paths)}</g></svg>\n')
    base = os.path.join(OUT, name)
    with open(base + ".svg", "w") as f:
        f.write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=base + ".png",
                     output_width=W, output_height=H, dpi=DPI)
    print(f"{name}: {W}x{H}")


myl = word(ITALIC, "made you look.")
af = word(ROMAN_600, "af.")
url = word(MANROPE, "AMBERFUGEDI.COM", 0.2)
myl_caps = word(MANROPE, "MADE YOU LOOK.", 0.2)

for ink, fill in INKS.items():
    # Beanie, AS Colour 1107 (blueprint 5385): front embroidery 1200x675 =
    # 4 x 2.25 in. The signature alone, 0.9 in tall. Newsreader 600 keeps the
    # f's crossbar and the a's bowl above the 0.05 in minimum stitch width.
    write(f"beanie-af-{ink}", 1200, 675,
          [place(af, 600, 337, height_px=0.9 * DPI)], fill)

    # Tee, Stanley/Stella Creator 2.0 (3169): front_dtg canvas at L is
    # 4200x5400 = 14 x 18 in; smaller sizes keep the same aspect. Left-chest
    # wordmark 4.5 in wide, on the wearer's left (viewer's right). At 3.6 in
    # and 2.6 in down, the first mockups read it as a tag at the collar.
    write(f"tee-front-{ink}", 4200, 5400,
          [place(myl, 4200 * 0.68, 3.4 * DPI, width_px=4.5 * DPI)], fill)
    # Back: the signature under the collar, 0.8 in tall.
    write(f"tee-back-{ink}", 4200, 5400,
          [place(af, 2100, 1.4 * DPI, height_px=0.8 * DPI)], fill)

    # Crewneck, Stanley/Stella Changer 2.0 (2674): front_dtg canvas at L+
    # 3600x4110 = 12 x 13.7 in. Centred chest wordmark, 8.5 in wide.
    write(f"crew-front-{ink}", 3600, 4110,
          [place(myl, 1800, 3.2 * DPI, width_px=8.5 * DPI)], fill)

    # Inside neck label (DTF), 600x600 = 2 x 2 in. Replaces the tear-away
    # brand label: signature, collection line, address.
    write(f"label-neck-{ink}", 600, 600,
          [place(af, 300, 215, height_px=190),
           place(myl_caps, 300, 400, width_px=420),
           place(url, 300, 470, width_px=420)], fill)

    # Mugs (blueprint 478). Sublimation wrap; the handle sits on the seam
    # (x = 0 and 1), so the two faces centre near 0.22 and 0.78. At 0.36 of
    # the wrap the wordmark curled into the handle in the back view.
    for oz, (W, H) in {"11oz": (2475, 1155), "15oz": (2475, 1275)}.items():
        write(f"mug-{oz}-{ink}", W, H,
              [place(myl, W * 0.77, H / 2, width_px=W * 0.30),
               place(af, W * 0.23, H / 2, height_px=H * 0.30)], fill)

#!/usr/bin/env python3
"""Build print files for the "made you look." v2 line (approved 2026-12-12).

Sources: the Stitch wordmark and its eyes (merch/wordmark/stitch*.png, built
by wordmark.py) and the bold ligature af. (merch/af/af-signature.svg).
Every file is composed on the provider's real canvas at 300 dpi, so it goes
to Printify centred at scale 1. One ink per file, transparent ground.

Run from anywhere: python3 tools/merch/build_v2.py
"""
import io
import os

import cairosvg
from PIL import Image, ImageChops, ImageOps

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
WM = os.path.join(ROOT, "merch", "wordmark")
OUT = os.path.join(ROOT, "merch", "artwork", "v2")
os.makedirs(OUT, exist_ok=True)
DPI = 300

INK = {
    "ink": (0x2B, 0x2A, 0x28),      # washed black
    "cream": (0xF2, 0xE6, 0xCF),    # warm cream
    "burgundy": (0x5C, 0x1A, 0x24),
    "olive": (0x6B, 0x6B, 0x47),
}


def alpha_of(png):
    # stitch.png draws its letters at alpha 237, not 255. Stretch the
    # channel so solid strokes print at full ink; edges keep their ramp.
    a = Image.open(png).split()[-1]
    h = a.histogram()
    body = max(range(1, 255), key=lambda v: h[v])   # the stroke level, 237
    a = a.point(lambda v: min(255, round(v * 255 / body)))
    return a.crop(a.getbbox())


WORDMARK = alpha_of(os.path.join(WM, "stitch.png"))
EYES = alpha_of(os.path.join(WM, "stitch-eyes.png"))


def af_mask():
    png = cairosvg.svg2png(url=os.path.join(ROOT, "merch", "af", "af-signature.svg"),
                           output_width=3000)
    a = Image.open(io.BytesIO(png)).split()[-1]
    return a.crop(a.getbbox())


AF = af_mask()


def stacked():
    """made / you / look. on three lines, centred, for the accent mug."""
    full = Image.open(os.path.join(WM, "stitch.png")).split()[-1]
    h = full.histogram()
    body = max(range(1, 255), key=lambda v: h[v])
    full = full.point(lambda v: min(255, round(v * 255 / body)))
    cuts = [(0, 1389), (1535, 2549), (2695, full.width)]
    words = []
    for x0, x1 in cuts:
        w = full.crop((x0, 0, x1, full.height))
        bb = w.getbbox()
        words.append(w.crop((bb[0], 0, bb[2], full.height)))
    # Every word keeps the full line height, so baselines stay on one grid.
    pitch = int(full.height * 0.80)
    W = max(w.width for w in words)
    H = pitch * 2 + full.height
    out = Image.new("L", (W, H), 0)
    for i, w in enumerate(words):
        layer = Image.new("L", (W, H), 0)
        layer.paste(w, ((W - w.width) // 2, i * pitch))
        out = ImageChops.lighter(out, layer)
    return out.crop(out.getbbox())


STACK = stacked()


def placed(mask, cx, cy, width_px=None, height_px=None):
    if width_px:
        size = (round(width_px), round(mask.height * width_px / mask.width))
    else:
        size = (round(mask.width * height_px / mask.height), round(height_px))
    m = mask.resize(size, Image.LANCZOS)
    return m, (round(cx - size[0] / 2), round(cy - size[1] / 2))


def top_placed(mask, cx, top, width_px):
    h = mask.height * width_px / mask.width
    return placed(mask, cx, top + h / 2, width_px=width_px)


def write(name, W, H, items, ink):
    alpha = Image.new("L", (W, H), 0)
    for m, xy in items:
        layer = Image.new("L", (W, H), 0)
        layer.paste(m, xy)
        alpha = ImageChops.lighter(alpha, layer)
    img = Image.new("RGBA", (W, H), INK[ink] + (0,))
    img.putalpha(alpha)
    img.save(os.path.join(OUT, name + ".png"), dpi=(DPI, DPI), optimize=True)
    print(f"{name}: {W}x{H}")


i = DPI  # one inch

# Hoodie, Lane Seven LS19001 (blueprint 2001, Monster Digital), chosen
# 2026-12-12 over Comfort Colors 1567 to sell at $70. Canvas at L: front
# 4200x2799, back 4200x4800 (14 x 16 in).
FW, FH, BW, BH = 4200, 2799, 4200, 4800
# "Look back": eyes 10 in wide across the upper back, wordmark 5.5 in under.
eyes_h = EYES.height * 10 * i / EYES.width
for ink in ("cream", "ink"):
    write(f"hoodie-back-eyes-{ink}", BW, BH,
          [top_placed(EYES, BW / 2, 1.5 * i, 10 * i),
           top_placed(WORDMARK, BW / 2, 1.5 * i + eyes_h + 0.75 * i, 5.5 * i)], ink)
    # Front: af. 1.1 in tall on the wearer's left chest (viewer's right).
    write(f"hoodie-front-af-{ink}", FW, FH,
          [placed(AF, FW * 0.70, 2.0 * i, height_px=1.1 * i)], ink)
    # Wordmark hoodie: 9 in across the chest; af. 0.8 in tall on the back.
    write(f"hoodie-front-wordmark-{ink}", FW, FH,
          [placed(WORDMARK, FW / 2, 3.0 * i, width_px=9 * i)], ink)
    # The hood covers the top of the back canvas, so the af. sits 2.6 in
    # down, just below where the hood falls.
    write(f"hoodie-back-af-{ink}", BW, BH,
          [placed(AF, BW / 2, 2.6 * i, height_px=0.8 * i)], ink)

# Tee, Comfort Colors 1717 (blueprint 706, Printful). Canvas at L 4500x5100.
# "Eyes in the back of your head": eyes 4 in wide, 1.25 in under the collar.
for ink in ("ink", "cream"):
    write(f"tee-back-eyes-{ink}", 4500, 5100,
          [top_placed(EYES, 2250, 1.25 * i, 4 * i)], ink)
# Pastel tee: wordmark 3.5 in wide on the wearer's left chest.
for ink in ("burgundy", "ink", "olive"):
    write(f"tee-front-wordmark-{ink}", 4500, 5100,
          [placed(WORDMARK, 4500 * 0.70, 3.0 * i, width_px=3.5 * i)], ink)
# Sleeve embroidery, 600x900 (2 x 3 in): af. 0.75 in tall, stitched.
for ink in ("ink", "cream", "burgundy", "olive"):
    write(f"sleeve-af-{ink}", 600, 900,
          [placed(AF, 300, 450, height_px=0.75 * i)], ink)

# Crewneck, Comfort Colors 1566 (blueprint 1296, Monster Digital).
# Embroidered wordmark, centre chest, 1200x1200 (4 in): 4 in wide.
for ink in ("cream", "ink", "burgundy"):
    write(f"crew-chest-wordmark-{ink}", 1200, 1200,
          [placed(WORDMARK, 600, 600, width_px=4 * i - 20)], ink)
# Back: af. 0.8 in under the collar (printed). Canvas at L 4200x4800.
for ink in ("cream", "ink", "burgundy"):
    write(f"crew-back-af-{ink}", 4200, 4800,
          [placed(AF, 2100, 1.2 * i, height_px=0.8 * i)], ink)

# Beanies. Stitch is the embroidery-safe cut. The beanie carries no af.
# AS Colour 1115 wool blend (10861, Fulfill Engine): 1500x705 = 5 x 2.35 in.
# AS Colour 1107 cuff (5385, Printify Choice): 1200x675 = 4 x 2.25 in.
for ink in ("cream", "ink", "burgundy"):
    write(f"beanie-wool-wordmark-{ink}", 1500, 705,
          [placed(WORDMARK, 750, 352, width_px=4.0 * i)], ink)
    write(f"beanie-cuff-wordmark-{ink}", 1200, 675,
          [placed(WORDMARK, 600, 337, width_px=3.6 * i)], ink)

# Mugs. Sublimation wrap; the handle sits on the seam, so the two faces
# centre near 0.25 and 0.75 of the canvas.
# Almond Traditional (10725, Printify Choice) 4725x1725: wordmark on one
# face, af. small near the base under it, other face blank.
W, H = 4725, 1725
mug_in = H / 3.45            # canvas is about 3.45 in tall
write("mug-almond-burgundy", W, H,
      [placed(WORDMARK, W * 0.75, H * 0.40, width_px=W * 0.30),
       placed(AF, W * 0.75, H - 0.4 * mug_in - 0.175 * mug_in,
              height_px=0.35 * mug_in)], "burgundy")
# Accent mug (1151, Printify Choice) 2538x1211: stacked wordmark on one face,
# af. small on the opposite face.
W, H = 2538, 1211
for ink in ("burgundy", "ink"):
    write(f"mug-accent-{ink}", W, H,
          [placed(STACK, W * 0.75, H / 2, height_px=H * 0.74),
           placed(AF, W * 0.25, H / 2, height_px=H * 0.13)], ink)

# Round two (2026-12-12): cap, tote, pocket mirror. Printify has no
# printable sleep mask, so that idea needs another supplier.

# Dad cap, Yupoong 6245CM (blueprint 1447, Printful). Front embroidery
# 1200x675 (4 x 2.25 in): the eyes alone, 2.6 in wide, stitched. Back strap
# 600x300 (2 x 1 in): af. 0.6 in tall, stitched.
for ink in ("ink", "cream"):
    write(f"cap-front-eyes-{ink}", 1200, 675,
          [placed(EYES, 600, 337, width_px=2.6 * i)], ink)
    write(f"cap-back-af-{ink}", 600, 300,
          [placed(AF, 300, 150, height_px=0.6 * i)], ink)

# Tote, Liberty Bags OAD113 12 oz canvas (blueprint 1313, Monster Digital).
# Front 3000x3600 (10 x 12 in): the eyes peek over the top edge, 7 in wide;
# the wordmark sits 0.6 in under them; af. 0.7 in tall near the base.
eyes7 = EYES.height * 7 * i / EYES.width
write("tote-front-eyes-ink", 3000, 3600,
      [top_placed(EYES, 1500, 0.3 * i, 7 * i),
       top_placed(WORDMARK, 1500, 0.3 * i + eyes7 + 0.6 * i, 5 * i),
       placed(AF, 1500, 3600 - 1.0 * i, height_px=0.7 * i)], "ink")


# Compact mirror (blueprint 10698, M.i.A Merchandise), UV print, 750x750
# (2.5 in). Full colour, so the lid is a burgundy square with the stacked
# wordmark in cream: you open it and you are the one looking.
def write_filled(name, W, H, items, ink, ground):
    alpha = Image.new("L", (W, H), 0)
    for m, xy in items:
        layer = Image.new("L", (W, H), 0)
        layer.paste(m, xy)
        alpha = ImageChops.lighter(alpha, layer)
    img = Image.new("RGB", (W, H), INK[ground])
    img.paste(Image.new("RGB", (W, H), INK[ink]), (0, 0), alpha)
    img.save(os.path.join(OUT, name + ".png"), dpi=(DPI, DPI), optimize=True)
    print(f"{name}: {W}x{H}")


write_filled("mirror-lid-stack", 750, 750,
             [placed(STACK, 375, 375, width_px=750 * 0.52)], "cream", "burgundy")

# Printed sleeve af. for the tees (left_sleeve, DTG, 1050x1050 = 3.5 in),
# tried 2026-12-12 as a cheaper alternative to the embroidered one.
for ink in ("ink", "cream", "burgundy", "olive"):
    write(f"sleeve-print-af-{ink}", 1050, 1050,
          [placed(AF, 525, 525, height_px=0.9 * i)], ink)

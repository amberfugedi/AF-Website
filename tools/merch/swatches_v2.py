#!/usr/bin/env python3
"""Swatch board: current and proposed colourways for the v2 line."""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
WM = os.path.join(ROOT, "merch", "wordmark")
FONT = "/tmp/claude-0/s/130981016139/scratchpad/fonts/Manrope_wght_600.ttf"
INK = {"ink": "#2B2A28", "cream": "#F2E6CF", "burgundy": "#5C1A24", "olive": "#6B6B47"}
eyes = Image.open(os.path.join(WM, "stitch-eyes.png")).split()[-1]
eyes = eyes.crop(eyes.getbbox())

# (product, [(colour, hex, ink, new?)])
ROWS = [
 ("hoodie — look back  (Lane Seven)", [("Black","#1a1a1a","cream",0),("Storm","#666563","cream",0),
   ("Navy Blue","#4d6589","cream",1),("Paprika","#9A3324","cream",1),("Mushroom","#edcbab","ink",1)]),
 ("hoodie — wordmark  (Lane Seven)", [("Heather Grey","#bababa","ink",0),("Mushroom","#edcbab","ink",0),
   ("White","#ffffff","ink",1),("Paprika","#9A3324","cream",1),("Navy Blue","#4d6589","cream",1)]),
 ("tee — eyes in the back of your head  (Comfort Colors)", [("Butter","#F5E1A4","ink",0),("Ivory","#FFF7E7","ink",0),
   ("Pepper","#5F605B","cream",0),("Bay","#C3CFC1","ink",1),("Khaki","#AEA583","ink",1),
   ("Seafoam","#609A95","ink",1),("Brick","#914A4A","cream",1),("Espresso","#846b5b","cream",1)]),
 ("tee — pastel  (Comfort Colors)", [("Blossom","#F8D1E2","burgundy",0),("Orchid","#CBB3CC","ink",0),
   ("Chalky Mint","#A7DCD4","olive",0),("Island Reef","#A2D8C2","olive",1),("Chambray","#E2F7FF","ink",1)]),
 ("crewneck — stitched  (Comfort Colors)", [("Crimson","#B65858","cream",0),("Pepper","#5F605B","cream",0),
   ("Butter","#F5E1A4","ink",0),("Chalky Mint","#A7DCD4","ink",1),("Orchid","#CBB3CC","burgundy",1),
   ("Terracotta","#DB8C76","cream",1),("Blue Spruce","#536758","cream",1)]),
 ("cuff beanie  (AS Colour)", [("Army","#6f7543","cream",0),("Black","#0d0d0d","cream",0),("Bone","#ded8cc","ink",0),
   ("Orchid","#e3dde3","ink",0),("Ecru","#e7ded0","ink",1),("Pistachio","#bcbf9e","ink",1),("Pink","#FED9DF","burgundy",1),
   ("Cardinal","#7c121c","cream",1),("Camel","#c18b49","cream",1)]),
 ("mug — accent  (white body, coloured inside and handle)", [("Maroon","#99232A","burgundy",0),("Black","#000000","ink",1),
   ("Pink","#daa2a6","burgundy",1),("Light Blue","#AADCF2","ink",1)]),
 ("mug — almond", [("Almond","#e3cfb4","burgundy",0),("Light Yellow","#f9e38a","burgundy",1)]),
]
S, GAP, LEFT, TOP, RH = 150, 18, 40, 90, 290
W = LEFT * 2 + 9 * (S + GAP)
H = TOP + RH * len(ROWS) + 30
im = Image.new("RGB", (W, H), "#F7F3EC")
d = ImageDraw.Draw(im)
f1, f2, f3 = (ImageFont.truetype(FONT, n) for n in (30, 22, 18))
d.text((LEFT, 30), "made you look.  colourways: current, and proposed (NEW). Second line: print colour.", font=f1, fill="#2B2A28")
for r, (name, cols) in enumerate(ROWS):
    y = TOP + r * RH
    d.text((LEFT, y), name, font=f2, fill="#2B2A28")
    for k, (cn, hx, ink, new) in enumerate(cols):
        x = LEFT + k * (S + GAP); yy = y + 40
        if name.startswith("mug — accent"):
            # White body; the colour is the inside and handle.
            d.rounded_rectangle((x, yy, x + S, yy + S), 10, fill="#ffffff", outline="#cfc8bc")
            d.rounded_rectangle((x, yy, x + S, yy + 26), 10, fill=hx)
            d.rounded_rectangle((x + S - 22, yy + 40, x + S, yy + S - 30), 6, fill=hx)
        else:
            d.rounded_rectangle((x, yy, x + S, yy + S), 10, fill=hx, outline="#cfc8bc")
        e = eyes.resize((int(S * .6), int(S * .6 * eyes.height / eyes.width)))
        layer = Image.new("RGB", e.size, INK[ink])
        im.paste(layer, (x + (S - e.width) // 2, yy + (S - e.height) // 2), e)
        d.text((x, yy + S + 8), cn, font=f3, fill="#2B2A28")
        d.text((x, yy + S + 32), ("NEW · " if new else "") + ink, font=f3,
               fill="#8B2E3C" if new else "#5d5a55")
im.save(os.path.join(ROOT, "merch", "system-v2", "colourways.png"))

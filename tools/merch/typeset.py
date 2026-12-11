#!/usr/bin/env python3
"""Outline brand type into single-colour vector SVGs for the merch line.

Shapes text with HarfBuzz (real kerning and ligatures), converts every glyph
to a path, and writes an SVG sized in inches so the artwork carries its own
physical dimensions. No live text survives: print and embroidery providers
get pure vector shapes.

Usage:
  python3 typeset.py FONT.ttf "made you look." OUT.svg --height-in 0.6 \
      --fill "#2E2A27" [--tracking 0]

Fonts are Newsreader and Manrope (SIL OFL), fetched from Google Fonts at
build time; they are not committed. See merch/README.md.
"""
import argparse

import uharfbuzz as hb
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont


def shape(font_path, text, tracking_em):
    blob = hb.Blob.from_file_path(font_path)
    face = hb.Face(blob)
    font = hb.Font(face)
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(font, buf, {"kern": True, "liga": True})
    upem = face.upem
    track = tracking_em * upem
    return buf.glyph_infos, buf.glyph_positions, track


def outline(font_path, text, tracking_em=0.0):
    tt = TTFont(font_path)
    gs = tt.getGlyphSet()
    order = tt.getGlyphOrder()
    infos, positions, track = shape(font_path, text, tracking_em)
    pen = SVGPathPen(gs)
    bounds = BoundsPen(gs)
    x = 0
    for info, pos in zip(infos, positions):
        name = order[info.codepoint]
        # font units are y-up; SVG is y-down, so flip on the way out
        t = (1, 0, 0, -1, x + pos.x_offset, -pos.y_offset)
        gs[name].draw(TransformPen(pen, t))
        gs[name].draw(TransformPen(bounds, t))
        x += pos.x_advance + track
    return pen.getCommands(), bounds.bounds


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("font")
    ap.add_argument("text")
    ap.add_argument("out")
    ap.add_argument("--height-in", type=float, required=True,
                    help="physical height of the ink bounding box, inches")
    ap.add_argument("--fill", default="#2E2A27")
    ap.add_argument("--tracking", type=float, default=0.0,
                    help="extra letter spacing, in em")
    ap.add_argument("--pad", type=float, default=0.0,
                    help="padding around the ink, as a fraction of height")
    a = ap.parse_args()

    d, (x0, y0, x1, y1) = outline(a.font, a.text, a.tracking)
    w, h = x1 - x0, y1 - y0
    p = h * a.pad
    vb = (x0 - p, y0 - p, w + 2 * p, h + 2 * p)
    scale = a.height_in / h  # inches per font unit
    win, hin = vb[2] * scale, vb[3] * scale
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" '
        f'width="{win:.4f}in" height="{hin:.4f}in" '
        f'viewBox="{vb[0]:.1f} {vb[1]:.1f} {vb[2]:.1f} {vb[3]:.1f}">'
        f'<title>{a.text}</title>'
        f'<path fill="{a.fill}" d="{d}"/></svg>\n'
    )
    with open(a.out, "w") as f:
        f.write(svg)
    print(f"{a.out}: {win:.3f} x {hin:.3f} in")


if __name__ == "__main__":
    main()

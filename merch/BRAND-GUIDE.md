# af. merchandise: brand guide

Draft for Amber's approval, 2026-12-11. Lead design: Stitch wordmark (2026-12-12).

## Architecture

- **af.** is the brand. It signs everything, quietly.
- **made you look.** is the first design, one of a series. Later designs
  bring new lines and graphics under the same signature.
- The shop lives at amberfugedi.com. The site's identity is the
  foundation; the merch has its own, more fashion-led look.
- Audience: people who like good clothes and a dry joke. Marketers get
  the extra layer; nobody needs it to like the piece.
- Out of bounds: conference swag, influencer drops, motivational slogans,
  logo-on-chest corporate layouts.

## Palette

Garment and ink colours. Each design uses two of them: one ground, one
ink. These are targets; the blank's real dye decides the final match.

| Name | Hex | Use |
|---|---|---|
| Washed black | `#2B2A28` | ground, ink on light |
| Charcoal | `#3A3836` | ground, softer ink |
| Warm cream | `#F2E6CF` | ground, ink on dark |
| Oatmeal | `#D9CBB3` | ground |
| Deep burgundy | `#5C1A24` | ground, ink on cream |
| Muted olive | `#6B6B47` | ground |
| Butter yellow | `#E6D48A` | ground, thread on olive |
| Heather grey | `#A7A5A1` | ground |

Pairings that work: burgundy and cream, olive and butter, washed black
and cream, cream and burgundy, heather and charcoal, butter and charcoal.
No pairing uses more than one accent.

## Type

- **Retro soft serif** (concept 1). Amber's Recraft wordmark with eye o's.
  It exists as artwork only (`merch/recraft/myl-redraw-1.svg`), never
  as a font. Do not retype it.
- **Newsreader italic** (concept 2). Editorial, lowercase, set from the
  font file and outlined to vector by `tools/merch/typeset.py`.
- **Manrope 600, tracked caps** (concept 3). Support lines only: small
  caps under a graphic, labels, hang tags, the shop.
- Lines are lowercase with a full stop, apart from Manrope support caps.

## The af. signature

- The bold ligature af. (chosen 2026-12-12): a high-contrast serif in
  which the a and f share a stem, with a round full stop. Drawn in
  Recraft, master at `merch/af/af-signature.svg` (single ink, true
  holes). One drawing, used everywhere; it never changes between
  products.
- The site logo is still the Newsreader "af" on the aura tile. Moving
  the site to this mark is flagged in TODO.md, not approved.
- The f's crossbar is a hairline. On print it holds from 0.3 in tall;
  for embroidery, 0.6 in or more, or the bar drops out.
- Always secondary: smaller than the design, never beside it at equal
  weight.
- Where it goes, in order of preference:
  1. Custom inside neck label (printed). Primary home on apparel.
  2. A small print where the garment allows it: back neck, 0.6–0.8 in tall.
  3. Embroidery only at 0.5 in tall or more. Below that, the counters in
     a and the full stop fill in. Leave it off rather than shrink it.
- Exterior woven labels are the goal, if a provider offers them (see the
  shortlist).
- Position varies by product. The beanie carries no af. at all (decided
  2026-12-12).
- Mugs (decided 2026-12-12): the almond mug carries the af. small and
  centred near the base, under the wordmark (about 0.35 in tall, 0.4 in
  above the base). The accent mug, whose stacked wordmark fills the face,
  carries the af. small and centred on the opposite face, so people
  across the table see it.

## Design rules

- One idea per piece. A garment gets one design plus at most one
  signature.
- Fit the design to the object. Compact on headwear, small on the chest,
  large only where the joke needs room (back, mug).
- Eyes are a device: never more than one pair per piece, always glancing
  in the same direction (to the wearer's right, viewer's left).
- Negative space is part of the design. Leave the rest of the garment
  blank.

## Photography

Warm oatmeal plaster wall, stone plinth or slab, soft window light from
the left, one object per frame, no props. Garments hung on a plain wooden
hanger, folded on stone, or laid flat on stone. This holds for every
product and every future design.

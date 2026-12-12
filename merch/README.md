# made you look. — merch collection

Working file for the first af. lifestyle collection. Nothing here is linked
from the site, and nothing is on sale. Products exist as **drafts** in the
Printify store "AF" (shop 30109143, custom integration). Publishing,
ordering and any change to the live site wait for Amber's approval.

Last updated 2026-12-12.

## v2 drafts (approved for production 2026-12-12)

Built from `tools/merch/build_v2.py` (Stitch wordmark, bold ligature af.).
Print files are in `artwork/v2/`, their Printify upload ids in
`artwork/v2/printify-uploads.json`, Printify's mockups in
`system-v2/printify/`. Not published: see "Publishing" below. The first nine were
recreated 2026-12-12 with full-ink artwork after a publish to the API store
locked them; the locked originals were deleted with approval.

| Product | Printify id | Blank / provider | Colours | Cost | Price | Margin |
|---|---|---|---|---|---|---|
| hoodie — look back | 6b1cbe71fe65ec61e60faced | Lane Seven LS19001, Monster Digital | Black, Storm, Navy Blue, Paprika, Mushroom | $28.69 | $40 | 28% |
| hoodie — wordmark | 6b1cbe8bcf8c3ed42d00dd03 | Lane Seven LS19001, Monster Digital | Heather Grey, Mushroom, White, Paprika, Navy Blue | $28.69 | $40 | 28% |
| tee — eyes in the back of your head | 6b1cbf5332f8c4fad2021e58 | Comfort Colors 1717, Printful | Butter, Ivory, Bay, Khaki, Seafoam, Pepper, Brick, Espresso | $24.77 | $32 | 23% |
| tee — pastel | 6b1cbf7032f8c4fad2021e6e | Comfort Colors 1717, Printful | Blossom, Orchid, Chambray, Chalky Mint, Island Reef | $24.77 | $32 | 23% |
| crewneck — stitched | 6b1cbf9232f8c4fad2021e9e | Comfort Colors 1566, Monster Digital | Crimson, Pepper, Terracotta, Blue Spruce, Butter, Chalky Mint, Orchid | $41.97 | $54 | 22% |
| wool beanie | 6b1cbfa32f6c15917a061abb | AS Colour 1115 (50% wool), Fulfill Engine | Asphalt, Athletic heather | $25.00 | $32 | 22% |
| cuff beanie | 6b1cbfa5b0f79b8c1a0a2c49 | AS Colour 1107, Printify Choice | Army, Black, Camel, Bone, Orchid, Ecru, Pink | $22.95 | $30 | 24% |
| mug — almond | 6b1cbfa87771576db509a194 | Traditional 11 oz, Printify Choice | Almond | $8.44 | $16 | 47% |
| mug — accent | 6b1cbfac32f8c4fad2021ece | Accent 11 oz, Printify Choice | Maroon, Pink, Black, Light Blue | $7.84 | $16 | 51% |
| dad cap — eyes | 6b1cb6f932f8c4fad2021411 | Yupoong 6245CM, Printful (embroidered) | Stone, Khaki, Pink, Light Blue, White, Black, Navy, Spruce, Cranberry | $21.36 | $28 | 24% |
| tote — eyes | 6b1cb6fcb0f79b8c1a0a2266 | Liberty Bags OAD113 12 oz canvas, Monster Digital | Natural | $9.97 | $18 | 45% |
| pocket mirror | 6b1cb6fe51a291182e00e5af | Compact square mirror, M.i.A Merchandise (UV) | Silver, burgundy lid | $18.09 | $24 | 25% |

Hoodies moved from Comfort Colors 1567 ($46.22) to Lane Seven LS19001 on
2026-12-12 to sell at $70 with both prints: 10 oz heavyweight fleece, not
garment-dyed. Black has no 2XL or 3XL; Butter tee has no S. Repriced near cost on 2026-12-12 (Amber: not out to make much money):
hoodie 2XL/3XL $42, tee 2XL $34, crewneck 2XL/3XL $60/$66.
Same day, one print per garment: the look-back hoodie lost its chest af.,
the wordmark hoodie and the crewneck lost the back af., and the tees' af.
moved from sleeve embroidery to a printed sleeve (`sleeve-print-af-*`).
The Lane Seven hoodie and the 1566 crewneck have no sleeve position. Shipping is charged
to the customer. Cap, tote and mirror added 2026-12-12; a stitched af. on the cap's
back strap would add $12.88, so the cap is front only. Printify has no
printable sleep mask. Colourways added 2026-12-12 (`system-v2/colourways.png`);
Pistachio and Cardinal cuff beanies and a Light Yellow almond mug are not
stocked at these providers. Margins are before Stripe fees (about 3%).

Where the af. goes, given what the catalog offers:
- **Stitched:** the crewneck's wordmark, the cap's eyes and both beanies
  (clean, no af.).
- **Printed:** the tees' left sleeve, the tote, the mug faces.
- **None:** the hoodies and the crewneck carry no af. since 2026-12-12; their
  blanks have no sleeve position and the second print cost $7–8.
- **Labels:** no Comfort Colors blank on Printify takes a custom neck label,
  and no Printify provider sews in woven labels at all. A sewn-in af. label
  needs a different supplier (see "Decisions waiting on Amber").

### Publishing

The AF store is a custom integration with no storefront behind it yet.
Publishing a product there locks it in Printify until the storefront
confirms the listing, and nothing can confirm it until the Stripe
storefront exists. Publish when the storefront is ready to receive the
products.

The 2026-12-11 drafts described below (af. beanie, tee, crewneck, mug),
the earlier "Knit Beanie" draft and a leftover cost-probe draft were
deleted from Printify on 2026-12-12 with Amber's approval. The sections
below describe the 2026-12-11 line and are kept as history.

## Creative direction

Quiet, editorial, one ink per piece. The collection borrows the site's type
and palette and none of its UI devices: no paper tabs, no aura gradients on
the product itself.

- **Wordmark:** "made you look." in Newsreader italic 500, lowercase, with
  the full stop. Set with real kerning and outlined to vector
  (`signature/newsreader-made-you-look.svg`).
- **Signature:** "af." in Newsreader roman 600, the same letterforms as the
  site's brand mark. Heavier than the web weight so the f's crossbar holds
  up in embroidery (`signature/newsreader-af.svg`).
- **Recraft signature concepts:** four ligatured "af." marks in
  `signature/recraft-af-concept-*.svg`. Concepts 1 and 3 read cleanly. Their
  hairline crossbars are too thin to embroider below about 2 in wide, so they
  suit print (mug, label, packaging) better than stitch. **Pick one, or keep
  the Newsreader mark everywhere.**
- **Inks:** `#2E2A27` (the site's `--ink`) on light blanks, `#FDF9F5`
  (`--bg` cream) on dark ones.
- **Photography:** cream linen, pale oak, morning window light, a faint blush
  glow at the edge of frame. No people. Still life only, so every shot can
  sit beside every other.

## The lineup

| Piece | Blank | Printer | Decoration | Colours | Printify draft |
|---|---|---|---|---|---|
| af. beanie | AS Colour 1107 cuff beanie, 100% acrylic (blueprint 5385) | Printify Choice | Embroidered af., 0.9 in tall, centred on the cuff | Ecru, Bone, Mushroom, Black | `6b1c79f5222ab051c50ecc49` |
| made you look. tee | Stanley/Stella Creator 2.0, 180 gsm organic cotton (3169) | Monster Digital, Columbus OH | DTG wordmark 4.5 in on the left chest, af. under the back collar | White, Desert Dust, Black, French Navy · S–3XL | `6b1c7a40729e95fa3103050d` |
| made you look. crewneck | Stanley/Stella Changer 2.0, 350 g/m², 80% organic / 20% recycled (2674) | Printify Choice | DTG wordmark 8.5 in across the chest, **printed inside-neck brand label** | Heather Grey, White, Black, French Navy · S–2XL | `6b1c7a7a8a9fe1aedb061a0d` |
| made you look. mug | White ceramic, glossy, 11 oz and 15 oz (478) | Monster Digital, Columbus OH | Sublimation: wordmark on one face, af. on the other | White | `6b1c7a7c222ab051c50eccf8` |

Artwork for every placement is in `artwork/`, built at the provider's real
canvas size by `tools/merch/build_artwork.py`. Mockups from the drafts are in
`mockups/`.

### What the brief asked for that the catalog cannot give yet

- **Custom brand labels.** Only the crewneck takes one (a printed neck label,
  2 × 2 in). The tee and beanie ship with the blank maker's tear-away label;
  Printify offers no relabelling on them. The af. under the tee's back
  collar does the job a label would from the outside.
- **Independently tested materials.** The Changer 2.0 listing names GOTS,
  OCS and GRS certification. The Creator 2.0 listing says "100% organic
  combed ring-spun cotton" and names no certificate. **No shortlisted blank
  states OEKO-TEX on Printify.** Stanley/Stella publishes its own
  certificates; check them before the site claims anything beyond what
  Printify states.
- **Organic beanie.** None exists with embroidery. The only wool blend
  (AS Colour 1115) is in stock in two heathers.
- **Matte black mug.** None at 11/15 oz in the catalog.
- **Embroidered tee or crew.** Possible: Comfort Colors 1717 tee (Printful)
  and Comfort Colors 1566 crew (Monster Digital) take left-chest
  embroidery. Neither is organic, and the 1566 has no black or ivory at that
  printer. Say the word and I will draft them as alternates.

## Costs, prices and margins

Production cost comes from the Printify drafts (standard plan, no Premium
discount). Shipping is Printify's US first-item rate. The Stripe fee is
2.9% + $0.30 on the item price. "Customer pays shipping" assumes you charge
shipping at cost; "free shipping" assumes you absorb it.

| Piece | Size | Price | Cost | US ship | Stripe | Margin, customer pays shipping | Margin, free shipping |
|---|---|---|---|---|---|---|---|
| Beanie | one size | $48 | $22.95 | $4.69 | $1.69 | $23.36 (49%) | $18.67 (39%) |
| Tee, white | S–2XL | $48 | $23.65 | $4.49 | $1.69 | $22.66 (47%) | $18.17 (38%) |
| Tee, colour | S–2XL | $48 | $24.67 | $4.49 | $1.69 | $21.64 (45%) | $17.15 (36%) |
| Tee, white | 3XL | $52 | $27.14 | $4.49 | $1.81 | $23.05 (44%) | $18.56 (36%) |
| Tee, colour | 3XL | $52 | $28.13 | $4.49 | $1.81 | $22.06 (42%) | $17.57 (34%) |
| Crewneck | S–XL | $98 | $41.13 | $7.39 | $3.14 | $53.73 (55%) | $46.34 (47%) |
| Crewneck | 2XL | $102 | $43.40 | $7.39 | $3.26 | $55.34 (54%) | $47.95 (47%) |
| Mug | 11 oz | $28 | $6.08 | $6.69 | $1.11 | $20.81 (74%) | $14.12 (50%) |
| Mug | 15 oz | $32 | $6.73 | $8.69 | $1.23 | $24.04 (75%) | $15.35 (48%) |

Notes on the numbers:

- The beanie and tee are the thin ones. AS Colour embroidery at $22.95 is
  expensive for a beanie; $48 keeps it near 50% only if the customer pays
  shipping.
- Printify Premium ($29/month) takes up to 20% off production. At roughly
  30 apparel orders a month it pays for itself. Not worth it before launch.
- Sales tax is not in the table. Stripe Tax adds 0.5% per transaction where
  you register to collect.
- Additional items ship at $2.09 (apparel) and $2.99 (mugs), so bundles
  carry better margin than single pieces.

## Draft listings

Copy for the site and for Printify. Titles stay lowercase to match the
wordmark.

**af. beanie** · $48
A cuffed rib-knit beanie with af. stitched small on the cuff. Ecru, bone,
mushroom or black, one size. 100% acrylic, soft and warm, with a deep cuff
you can turn once or twice.

**made you look. tee** · $48
Organic cotton, 180 gsm, cut a little relaxed. The wordmark sits small on
the left chest; af. sits under the back collar where a label would. White,
desert dust, black or French navy, S–3XL.

**made you look. crewneck** · $98
A heavyweight crew in brushed organic and recycled cotton, GOTS certified.
The wordmark runs across the chest, and the af. label is printed inside the
neck, so nothing scratches. Heather grey, white, black or French navy, S–2XL.

**made you look. mug** · $28 / $32
Glossy white ceramic, 11 or 15 oz. The wordmark faces you on one side and
af. on the other. Lead- and BPA-free, dishwasher and microwave safe.

Each claim above comes from the Printify catalog listing for that blank
(the mug's care and safety lines were checked 2026-12-11). Before launch,
match "GOTS certified" against Stanley/Stella's own certificate.

## Photography

`lifestyle/` holds four shots made with Recraft from the real Printify
mockups:

- `crewneck-linen.jpg`, `tee-hanger.jpg`, `mug-morning.jpg`: on brand, but
  the model redraws the lettering slightly. Use them as mood images. Keep the
  Printify mockup as the first product photo so the print a buyer sees is
  the print they get.
- `beanie-eucalyptus-DRAFT-wrong-letterform.jpg`: the embroidery came back
  in a slab serif. **Do not use.** Regenerate or shoot a real sample.

The honest fix for all four is one sample order per piece (about $90 plus
shipping for one of each) and a real photo session. That needs Amber's
approval because it is a charge.

## Decisions waiting on Amber

1. Approve the lineup above, or swap in the embroidered Comfort Colors
   alternates.
2. Pick the af. signature: Newsreader (current) or Recraft concept 1 or 3.
3. Approve prices, and whether shipping is charged or free.
4. Approve a sample order before anything is published.
5. Phase 3: how the site sells these. See the integration plan (next step).

# Studio icon review, 2026-12-22

Studio needed dedicated symbols for zoom, appearance, instrument groups
and module layout. These ten glyphs have no previous versions. The existing
Aa glyph at U+E190 remains available through the FONT_FAMILY alias.

| Code | Name | Distinguishing feature |
|---|---|---|
| E198 | zoom_actual_size | 1:1 between the two zoom controls |
| E199 | theme_light | Sun with eight rays |
| E19A | theme_dark | Crescent moon |
| E19B | density_compact | Three rows spaced 4 units apart |
| E19C | density_standard | Three rows spaced 6 units apart |
| E19D | density_comfortable | Three rows spaced 8 units apart |
| E19E | instrument_bass | Bass clef with two dots |
| E19F | instrument_lead | Three rising notes |
| E1A0 | instrument_drums | Drum with an elliptical rim |
| E1A1 | auto_arrange | Connected modules in two staggered columns |

Chrome on Linux displayed SVG and TTF pairs alongside labels at 16, 20,
24, 32 and 48 CSS pixels at 1×, 1.5× and 2× on light and dark backgrounds.
The comparison used selected buttons at 24 px and inactive buttons at 32 px.
At 16 px the colon remains visible between the digits and the three row
spacings remain distinct. The drum body contrasts with the crossed sticks
of drum_roll. The branching connection distinguishes auto_arrange from
layout_grid. See the [catalogue](../catalogue.html) for both formats.

The initial standard rows showed a 7.77% SVG/TTF difference at 20 px.
Using an exact 88 font units for the shared row stroke resolved the
discrepancy. The final clean build matched all 422 files. All 26 geometry
tests and 3,344 raster comparisons passed. No new glyph triggered the
similarity warning. The ten icons are ready.

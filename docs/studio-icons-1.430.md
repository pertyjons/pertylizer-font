# Studio icon review, 2026-12-26

Studio's panel menu had icons on every row except Move and Overlay. These two
glyphs have no previous versions.

| Code | Name | Distinguishing feature |
|---|---|---|
| E1AC | move_panel | Pane centered in a closed frame with arrows towards all four edges |
| E1AD | overlay_panel | Tall pane in front of a frame that continues on both sides |

Codex and agy reviewed both icons. Agy found the arrow tips in move_panel too
close to the frame, at 1.0 unit. The tips now have 1.5 units of clearance and
the pane is 4 × 4 units, which also separates it from the arrows at 16 px.
Both reviewers approved the final shapes. overlay_panel was unchanged.

Chrome on Linux displayed SVG and TTF pairs at 16, 20, 24 and 32 CSS pixels
at 1×, 1.5× and 2× on light and dark backgrounds, with selected and inactive
icons at 20 px and a mock panel menu at 16 and 20 px. All 30 geometry tests and
3,440 raster comparisons passed. Neither glyph triggers the similarity warning.
The icons have not yet been reviewed inside Studio.

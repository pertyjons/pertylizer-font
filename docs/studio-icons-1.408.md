# Studio icon review, 2026-12-22

Studio needed separate glyphs for two search modes, a timer, a single
file, two note views and two inspector modes. The previous catalogue
ended at U+E18F. Copy and duplicate share the existing file_copy glyph
and DUPLICATE alias. The new symbols have no earlier images.

| Code | Name | Distinguishing feature |
|---|---|---|
| E190 | match_case | Uppercase and lowercase letters |
| E191 | whole_word | Two letters over a bracket with end stops |
| E192 | timer | Stopwatch crown and angled hand |
| E193 | file | Folded corner and two text lines |
| E194 | note_list | Note beside three horizontal rows |
| E195 | note_history | Note inside a backward arrow |
| E196 | follow_selection | Crosshairs with a filled center |
| E197 | auto_open | Arrow entering an open panel |

The [catalogue](../catalogue.html) contains the SVG and TTF versions.
Chrome on Linux displayed both formats side by side at 16, 20, 24,
32 and 48 CSS pixels at 1× and 2× density. The light and dark comparisons
included adjacent labels and normal, selected and inactive states.
The bracket, note silhouettes, arrow directions and central target
remained distinct at 16 px. The file fold is small there, so the two
interior lines also identify the page.

A clean rebuild matched. Font verification passed for all 408 glyphs
and 3,264 raster comparisons. All 26 geometry tests passed. No new
glyph appeared in the high-overlap pairs. The existing flagged pairs
retain distinct arrows, marks or silhouettes in the 16 and 24 px
comparisons. Their outlines and codepoints are unchanged.

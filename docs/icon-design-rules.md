# DAW icon design guidelines

DAW icons should be easy to recognize at small sizes and look consistent together in a toolbar.
An icon is ready when you have checked its meaning, visual balance and exported files.

## How to apply these rules

- **Required** means a release check. Follow instructions marked **must**, the compatibility
  requirements in section 2 and the review steps in sections 7–9. A missing review leaves the icon partially reviewed.
- **Recommended** means a starting point for optical adjustments. This includes **should**,
  typical sizes, stroke widths, corner radii and suggested gap sizes. Document departures with a
  comparison image and a reason. Essential features must still be legible at the target size.

![Examples of aligned and offset arrows, visible and lost ring openings, and uniform and distorted logo scaling](design-examples.svg)

The examples illustrate geometry at an enlarged scale. Check the actual icon at display size as well.

## 1. Meaning and naming

- Distinct DAW functions must have their own icons and codepoints. Examples include `RECORD` and `EUCLIDEAN`,
  `CHORUS` and `ENSEMBLE_CHORUS`, and `LFO` and `WAVESHAPER`.
- Names must describe the function, as in `SIGNAL_SOURCE`, `MOD_GRAPH` and `EFFECT_BYPASS`.
  General controls can use names such as `HOME`, `ZOOM_IN` and `CLOSE`.
- Reuse the same icon wherever a general function appears. For example, every window can use the same close icon.
- Aliases must refer to the same icon. Preserve existing compatibility aliases and choose new symbols based on their function.
- The description must explain what the symbol depicts and which function it represents.
  For specialized DSP symbols, you can add a label or tooltip in the interface.

## 2. Canvas and compatibility

| Property | Rule |
|---|---|
| Canvas | 24 × 24 units. All design measurements below use these units unless otherwise specified. |
| Bounds | All filled geometry, including expanded strokes, must stay within x=1–23 and y=1–23. |
| Typical size (recommended) | Start with 18–20 units along the longest side. Adjust wide, narrow and round shapes for visual balance. |
| Proportions | Preserve the aspect ratio when scaling. Avoid stretching a razor blade vertically to fill a square. |
| Font metrics | Icon changes must preserve 1024 units per em, an advance width of 1024, ascent 853, descent −171 and lineGap 0. |
| Existing icons | Preserve the name, aliases and codepoint when refining a shape. |
| New icons | Assign an unused codepoint in the BMP Private Use Area (`U+E000`–`U+F8FF`) in the [codepoint registry](../assets/icons/codepoints.json). Never renumber or reuse codepoints. |

The typical size is a starting point. For example, `DOT` must remain a small marker.
Adjust the individual icon’s geometry to balance it while keeping the font metrics and advance width fixed.

## 3. Stroke widths, holes and gaps

| Element | Starting point |
|---|---|
| Main outlines, curves and arrows | Start at 2.0 units. Optical adjustments typically fall within 1.8–2.2 units. |
| Secondary interior strokes | Start at 1.5–1.8 units. Simplify the shape if fitting the strokes would require thinner lines. |
| Essential holes and gaps | Start at a minimum of 1.5 units, preferably 2.0. They must remain visible in the rasterized image. |
| Decorative details | Thinner strokes are acceptable if the details carry no essential meaning and losing them at small sizes leaves the symbol recognizable. |

The automated checks do not currently enforce these design measurements. At 16 px and 1× scale,
1.5 canvas units nominally equal one physical pixel. Pixel alignment and the angle of a diagonal
affect actual coverage. A one-unit stroke or opening can disappear.

Equivalent parts must have comparable widths. Check fingers, fader tracks, node outlines and parallel
lines for uneven thickness caused by incorrectly joined paths. Width can vary intentionally when it
conveys information, as in an amplitude curve.

## 4. Corners, curves and direction

- Use rounded caps on exposed stroke ends and rounded joins on curves. Use flat ends for cutting edges,
  distinct blocks and other shapes where they aid recognition.
- Start with a corner radius of 1–2 units for frames. Treat the same type of frame consistently within a family.
- Arrowheads and shafts must share an axis. To draw a tilted arrow, build a straight arrow and rotate it as a unit.
- Left/right and up/down variants must have matching proportions unless their function or visual balance warrants a difference.
- Keep curves smooth where the shape calls for it. Avoid small notches, unintended bends and local bulges.
- Arrows must show the correct signal direction. A return or destination icon must not suggest that the signal
  travels away from the receiver.

## 5. Visual weight and centering

Compare icons at the same button size, color and font size. Start within each family, then review the
icons alongside other families in the toolbar where they will appear.

- An icon should dominate the row only when its function warrants emphasis. A solid hand may need a smaller
  footprint than a thin outline.
- Start at the geometric center. If the shape looks too high, too low or off to one side, adjust its position
  while preserving the required margins.
- Use filled area and bounding boxes to identify outliers. Avoid automatically scaling every icon to the same area.
- Adjust one property at a time, such as size, position, stroke width or hole size. Compare before and after
  using the same rendering settings.
- Solid transport icons and outlined editing tools can share a toolbar. Aim for comparable visual weight
  across different drawing styles.

## 6. Recognition and states

The silhouette must convey as much of the meaning as possible. Make the basic shape recognizable
before adding details to reinforce it.

| Subject | Required visual cues |
|---|---|
| Hand | An open hand with separate, well-proportioned fingers. No finger should stand out unintentionally. |
| Pointer | A distinct tip and a continuous, straight shaft along the arrow’s axis. |
| Eraser | A continuous outline that includes the eraser’s own bottom edge. A line beneath the eraser cannot replace that edge. |
| Razor blade | A wide silhouette, characteristic side cutouts and a central pattern of holes. Thin lines along the cutting edges are secondary. |
| Filters and dynamics | The direction and slope of the curve must represent the correct process. |
| Routing and modulation | The source, destination and signal path must be distinguishable. |

Separate icons for active and inactive states must remain distinguishable in the same color.
Keep a common base shape so the relationship is clear. Change the fill, signal path or a prominent
status marker. Avoid relying on a subtle change in opacity or color alone to convey an important distinction.

### Brand marks

- **Required.** Compare against an identified reference and record its source and credits in
  [NOTICE.md](../NOTICE.md). Preserve the silhouette, aspect ratio, angles and relative placement
  of the parts. Scale both axes equally and center the mark within the standard margins.
- **Required.** Check the monochrome rendering at 16, 20, 24 and 32 px. Preserve identifying
  features such as the two overlapping strokes in the Amiga checkmark and the alignment of the
  Commodore bars with the opening of the C.
- **Recommended.** Where the reference uses color to separate overlapping parts, try a narrow gap.
  Record any optical adjustment alongside the reference and the final single-color rendering.

## 7. Required visual review

| Check | Procedure |
|---|---|
| Sizes | Review at 16, 20, 24 and 32 CSS px in the catalogue or equivalent sizes in the target application. Use 48 or 72 px to inspect the shape in detail. |
| SVG and TTF | Show both side by side at the same size and alignment. |
| Background | Review on both light and dark backgrounds. |
| Pixel density | Review at 1× and 2×. Check 1.5× when the target environment uses it or the issue involves pixel alignment. |
| Context | Show family members side by side in equally sized buttons. Also check them alongside text. |
| States | Show normal, selected and inactive states. Compare distinct state icons in the same color as well. |

Record whether sizes refer to CSS pixels or physical pixels and specify the pixel density.
Check legibility at actual size before using an enlarged screenshot to inspect details.

Answer these questions during the review.

- Can you recognize the subject without zooming in?
- Do essential holes, strokes and gaps remain clear?
- Can you easily distinguish the icon from related functions?
- Do its size, weight and centering look balanced alongside the other icons in its family?
- Do the shape and signal direction match the name and description?

If essential information disappears, simplify the shape, widen gaps or emphasize the relevant feature.
The font currently uses the same geometry at every size. Adding a dedicated small-size variant
would require a separate design decision.

## 8. Construction and technical checks

Edit the [icon definitions](../scripts/icon_definitions.py). Generate the SVGs, TTF and HTML catalogue
from the same source. Use `union()` to combine parts and `subtract()` to create holes.
Avoid overlapping subpaths that unintentionally cancel each other out.

The [compatibility list](../scripts/icon-compatibility.txt) records one icon per line as
`HEX name ALIAS ...`. Append new icons and add new aliases to the corresponding line.
Never replace or delete existing entries. Both generation and verification compare the live
registry against this list. Review any change to the list independently.

Run the [build and test steps in the README](../README.md#build-and-test) whenever icons change.
Add a focused regression test when it protects a property that must remain stable or catches a recurring defect.
Minor visual refinements do not always need a new test.

| Check | Current coverage |
|---|---|
| `build_font.py --check` | Verifies that a clean rebuild reproduces the generated files exactly. |
| `verify_font.py` | Checks codepoints, aliases, margins, contours, font metrics and agreement between SVG and TTF. |
| Raster tolerance | Sum the absolute per-pixel coverage differences and divide by total SVG coverage. The result must stay below 6% at 16, 20, 24 and 32 px and below 2% at 48, 64, 96 and 192 px. |
| Similarity screening | At 16 and 24 px, compare every pair of font glyphs using pixels with coverage ≥128/255. Flag a Dice score of at least 90% for visual review. |
| `test_geometry.py` | Checks selected geometric and semantic properties, including whether every canonical icon has a distinct raster image at 24 px. |

The Dice score is twice the number of shared ink pixels divided by the combined ink pixel counts.
The threshold is advisory. Inspect flagged pairs involving a changed icon in the [catalogue](../catalogue.html).
For example, the shared magnifier can dominate the score for zoom controls. Confirm that the plus and
minus signs remain distinct and record the reason for keeping or revising the pair.

Icons can pass every technical check and still be hard to understand or visually unbalanced.
Even distinct raster images can look too similar to tell apart. Record the visual review separately.
Investigate the cause of a failing test before considering any change to its threshold.

## 9. Workflow and review record

1. Choose an icon family or a specific defect. Save a before image and record the affected icon identifiers.
2. Describe what you want to improve and which features already work well.
3. Edit the source geometry, rebuild and compare the before and after images.
4. Complete the visual review and technical checks above.
5. Record the results and any remaining issues. Check that the changes stay within the intended scope.

Use this template for review notes.

```text
Icon or family:
Date:
Problem and intended improvement:
Before and after images:
Renderer, sizes and pixel density:
Light and dark backgrounds:
Family comparison, icons alongside text and states:
Name, meaning and codepoint verified:
Technical checks and results:
Optical adjustments and rationale:
Remaining issues or checks skipped:
Conclusion: ready / needs adjustment / partially reviewed
```

Mark an icon as ready only after completing the relevant checks. For example, if you have yet to review
the icon in a browser, record that omission and mark it as partially reviewed. These guidelines describe
the existing automated checks and the manual review that complements them.

## Additional checks for shared components and small details

Recurring navigation arrows, chevrons, magnifiers, patch nodes, sockets and status markers should use
[shared components](../scripts/icon_components.py). Related states must share the same base shape and
anchor points. On and off states must be distinguishable without color. Solid transport arrows and
physical tools each form their own design family.

At 16 px, a ring that conveys meaning should have an inner diameter of at least two units on the
24-unit canvas. If several such details cannot fit, reduce the number of illustrative elements or use
a clearer difference in size or shape. The number of register cells or preset rows can be illustrative.
A connector must retain its actual pin count.

Use measurements of similarity, fill, centroid and connected pixel regions to select candidates for review.
Diagonals, antialiasing and shared frames can produce false positives. Always review the icons in their
intended family and at the target size, regardless of image distance or centering scores.
Document why you keep any flagged icons unchanged.

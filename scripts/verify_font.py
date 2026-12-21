#!/usr/bin/env python3
"""Verify metrics, bounds, topology and rendered SVG/TTF equivalence.

Cairo renders both representations with identical transforms; comparison allows
small differences from TrueType's integer coordinates and quadratic curves.
Browser previews complement these geometry checks with real UI rendering.
"""

import xml.etree.ElementTree as ET
from itertools import combinations
from pathlib import Path

import cairo
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.cairoPen import CairoPen
from fontTools.pens.recordingPen import RecordingPen
from fontTools.svgLib.path import parse_path
from fontTools.ttLib import TTFont
from icon_definitions import ICONS

ROOT = Path(__file__).resolve().parent.parent
TTF_PATH = ROOT / "assets/fonts/pertylizer-font.ttf"


def render(draw, size, font=False, evenodd=False):
    surface = cairo.ImageSurface(cairo.FORMAT_A8, size, size)
    context = cairo.Context(surface)
    context.set_tolerance(0.001)
    context.scale(size / 24, size / 24)
    if font:
        context.translate(0, 853 * 24 / 1024)
        context.scale(24 / 1024, -24 / 1024)
    draw(CairoPen(None, context))
    context.set_fill_rule(
        cairo.FILL_RULE_EVEN_ODD if evenodd else cairo.FILL_RULE_WINDING
    )
    context.set_source_rgba(1, 1, 1, 1)
    context.fill()
    surface.flush()
    data = bytes(surface.get_data())
    stride = surface.get_stride()
    return b"".join(data[y * stride : y * stride + size] for y in range(size))


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def similar_pairs(rasters):
    """Screen for high Dice overlap of the visible ink at a fixed size."""
    masks = {}
    for name, pixels in rasters.items():
        mask = int("".join("1" if value >= 128 else "0" for value in pixels), 2)
        require(mask, f"{name}: no visible pixels")
        masks[name] = mask
    for (left, a), (right, b) in combinations(masks.items(), 2):
        score = 2 * (a & b).bit_count() / (a.bit_count() + b.bit_count())
        if score >= 0.90:
            yield left, right, score


def verify():
    with TTFont(TTF_PATH) as font:
        for name in [
            "cmap",
            "glyf",
            "head",
            "hhea",
            "hmtx",
            "maxp",
            "name",
            "OS/2",
            "post",
        ]:
            require(name in font, f"Missing {name} table")
        require(font["head"].unitsPerEm == 1024, "Unexpected EM size")
        hhea, os2 = font["hhea"], font["OS/2"]
        require(
            (hhea.ascent, hhea.descent, hhea.lineGap) == (853, -171, 0),
            "Incorrect hhea metrics",
        )
        require(
            (os2.sTypoAscender, os2.sTypoDescender, os2.sTypoLineGap) == (853, -171, 0),
            "Incorrect typo metrics",
        )
        require(
            (os2.usWinAscent, os2.usWinDescent) == (853, 171),
            "Incorrect Windows metrics",
        )
        require(os2.fsSelection & 0x80, "USE_TYPO_METRICS is not set")
        require(
            font["name"].getDebugName(1) == "Pertylizer Font", "Unexpected family name"
        )
        cmap, glyphs = font.getBestCmap(), font.getGlyphSet()
        require(
            set(cmap) == {32, *(i["codepoint"] for i in ICONS)},
            "Incorrect codepoint mapping",
        )
        expected_names = {i["name"] for i in ICONS}
        require(
            {p.stem for p in (ROOT / "assets/icons/src").glob("*.svg")}
            == expected_names,
            "Stale or missing SVGs",
        )
        seen = {}
        for icon in ICONS:
            for name in [icon["name"], *icon["aliases"]]:
                key = name.lower()
                require(
                    key not in seen or seen[key] == icon["name"],
                    f"Ambiguous lookup name: {name}",
                )
                seen[key] = icon["name"]

        screens = {16: {}, 24: {}}
        worst = (0, "", 0)
        comparisons = 0
        for icon in ICONS:
            name = icon["name"]
            root = ET.parse(ROOT / f"assets/icons/src/{name}.svg").getroot()
            require(root.attrib["viewBox"] == "0 0 24 24", f"{name}: invalid viewBox")
            path = root.find("{http://www.w3.org/2000/svg}path")
            require(
                path.attrib.get("fill-rule") == "nonzero",
                f"{name}: incorrect fill rule",
            )
            require(path.attrib["d"] == icon["svg_path"], f"{name}: stale SVG geometry")
            recording = RecordingPen()
            parse_path(path.attrib["d"], recording)
            require(
                all(op != "endPath" for op, _ in recording.value),
                f"{name}: open contour",
            )
            bounds = BoundsPen(None)
            recording.replay(bounds)
            xmin, ymin, xmax, ymax = bounds.bounds
            require(
                1 - 1e-4 <= xmin < xmax <= 23 + 1e-4
                and 1 - 1e-4 <= ymin < ymax <= 23 + 1e-4,
                f"{name}: inadequate canvas margins: {bounds.bounds}",
            )
            glyph_name = cmap[icon["codepoint"]]
            require(glyph_name == f"daw_{name}", f"{name}: wrong glyph name")
            glyph = font["glyf"][glyph_name]
            require(glyph.numberOfContours > 0, f"{name}: empty glyph")
            require(
                0 <= glyph.xMin < glyph.xMax <= 1024
                and -171 <= glyph.yMin < glyph.yMax <= 853,
                f"{name}: glyph extends beyond EM",
            )
            require(
                font["hmtx"][glyph_name] == (1024, glyph.xMin),
                f"{name}: incorrect advance or bearing",
            )
            # Nonzero and even-odd must agree for the normalized contour set.
            require(
                render(recording.replay, 96)
                == render(recording.replay, 96, evenodd=True),
                f"{name}: overlapping or misdirected SVG contours",
            )
            for size in [16, 20, 24, 32, 48, 64, 96, 192]:
                svg = render(recording.replay, size)
                ttf = render(glyphs[glyph_name].draw, size, font=True)
                if size in screens:
                    screens[size][name] = ttf
                error = sum(abs(a - b) for a, b in zip(svg, ttf)) / max(1, sum(svg))
                # Fractional small-size coverage can differ at the pixel grid;
                # larger rasters impose a tighter geometric error budget.
                tolerance = 0.06 if size <= 32 else 0.02
                require(
                    error < tolerance,
                    f"{name} at {size}px: SVG/TTF ink difference {error:.2%}",
                )
                worst = max(worst, (error, name, size))
                comparisons += 1
        for size, rasters in screens.items():
            for left, right, score in similar_pairs(rasters):
                print(f"Review at {size}px: {left} / {right} ({score:.1%} ink overlap)")
        print(
            f"PASS: {len(ICONS)} icons; codepoints, aliases, margins, contours and fixed font metrics"
        )
        print(f"PASS: {comparisons} SVG/TTF raster comparisons, 16–192 px")
        print(
            f"Largest normalized ink difference: {worst[0]:.3%} ({worst[1]}, {worst[2]} px)"
        )


if __name__ == "__main__":
    verify()

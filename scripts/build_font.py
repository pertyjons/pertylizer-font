#!/usr/bin/env python3
"""Build the Pertylizer Font TTF, SVG icons and offline catalog."""

import argparse
import base64
import json
import shutil
import tempfile
from pathlib import Path

from icon_definitions import ICONS

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parent
VERSION = (PROJECT_ROOT / "VERSION").read_text().strip()


def generate_svg_sources(directory):
    """Generates standalone 24x24 SVG files in assets/icons/src/."""
    directory.mkdir(parents=True, exist_ok=True)
    print(f"Generating {len(ICONS)} SVG source files in {directory}...")

    for icon in ICONS:
        svg_file = directory / f"{icon['name']}.svg"
        svg_content = (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24">\n'
            "  <style>@media (prefers-color-scheme:dark){svg:root{color:#e6edf3}}</style>\n"
            f'  <path fill="currentColor" fill-rule="nonzero" d="{icon["svg_path"]}"/>\n'
            f"</svg>\n"
        )
        with open(svg_file, "w", encoding="utf-8") as f:
            f.write(svg_content)

    print("SVG sources generated successfully.")


def compile_ttf(font_path):
    """Compile the same normalized SVG contours with fixed, explicit metrics."""
    import pathops
    from fontTools.fontBuilder import FontBuilder
    from fontTools.pens.cu2quPen import Cu2QuPen
    from fontTools.pens.ttGlyphPen import TTGlyphPen
    from fontTools.svgLib.path import parse_path

    em, ascent, descent = 1024, 853, 171
    names = [".notdef", "space"] + [f"daw_{i['name']}" for i in ICONS]
    fb = FontBuilder(em, isTTF=True)
    fb.setupGlyphOrder(names)
    fb.setupCharacterMap(
        {32: "space", **{i["codepoint"]: f"daw_{i['name']}" for i in ICONS}}
    )
    glyphs = {name: TTGlyphPen(None).glyph() for name in names[:2]}
    metrics = {".notdef": (em, 0), "space": (em // 2, 0)}

    for icon in ICONS:
        # Parse the serialized geometry too, so both outputs use exactly the
        # same rounded coordinates, not different versions of an in-memory path.
        path = pathops.Path()
        parse_path(icon["svg_path"], path.getPen())
        xmin, ymin, xmax, ymax = path.bounds
        if not (0 <= xmin < xmax <= 24 and 0 <= ymin < ymax <= 24):
            raise ValueError(f"{icon['name']}: outside the 24x24 canvas: {path.bounds}")
        path = path.transform(em / 24, 0, 0, -em / 24, 0, ascent)
        path = pathops.simplify(path, clockwise=True)
        pen = TTGlyphPen(None)
        path.draw(Cu2QuPen(pen, max_err=0.25))
        glyph = pen.glyph()
        glyph.recalcBounds(None)
        name = f"daw_{icon['name']}"
        glyphs[name] = glyph
        metrics[name] = (em, glyph.xMin)

    fb.setupGlyf(glyphs)
    fb.setupHorizontalMetrics(metrics)
    fb.setupHorizontalHeader(ascent=ascent, descent=-descent, lineGap=0)
    fb.setupNameTable(
        {
            "familyName": "Pertylizer Font",
            "licenseDescription": (
                "Original work: MIT OR Apache-2.0. Brand marks excluded. "
                "U+E175 adapted from Commodore C= logo.svg by Alien426 "
                "(Wikimedia Commons), redrawn in monochrome with adjusted spacing, "
                "CC BY-SA 4.0 https://creativecommons.org/licenses/by-sa/4.0/ "
                "See NOTICE.md."
            ),
            "styleName": "Regular",
            "uniqueFontIdentifier": f"PertylizerFont-Regular-{VERSION}",
            "fullName": "Pertylizer Font Regular",
            "psName": "PertylizerFont",
            "version": f"Version {VERSION}",
        }
    )
    fb.setupOS2(
        version=4,
        sTypoAscender=ascent,
        sTypoDescender=-descent,
        sTypoLineGap=0,
        usWinAscent=ascent,
        usWinDescent=descent,
        fsSelection=0x40 | 0x80,
        sxHeight=0,
        sCapHeight=ascent,
    )
    fb.setupPost()
    fb.font["head"].fontRevision = float(VERSION)
    # A fixed OpenType epoch timestamp makes identical builds byte-for-byte
    # reproducible. Update the version intentionally when releasing new designs.
    fb.font["head"].created = fb.font["head"].modified = 3871670400
    fb.font.recalcTimestamp = False
    font_path.parent.mkdir(parents=True, exist_ok=True)
    fb.save(font_path)
    print(
        f"Compiled {len(ICONS)} glyphs: {font_path} ({font_path.stat().st_size:,} bytes)"
    )


def generate_html_preview(font_path, output):
    """Build a portable side-by-side SVG/TTF gallery with the current font embedded."""

    template = (SCRIPT_DIR / "preview_template.html").read_text(encoding="utf-8")
    data = [
        {key: value for key, value in icon.items() if key != "shape"} for icon in ICONS
    ]
    html = template.replace(
        "__FONT_BASE64__", base64.b64encode(font_path.read_bytes()).decode("ascii")
    )
    html = html.replace(
        "__ICONS_JSON__", json.dumps(data, ensure_ascii=True).replace("<", "\\u003c")
    )
    output.write_text(html, encoding="utf-8")
    print(f"Generated SVG/TTF comparison gallery: {output}")


def generate_sample(output):
    """Render a small selection directly in the repository README."""
    groups = [
        ("#76eed2", "play record repeat metronome"),
        ("#d5faff", "amiga"),
        ("#97c7ff", "wave_sine wave_saw envelope filter_lowpass"),
        ("#ffc796", "mixer headphones piano midi_din"),
        ("#f0e2ff", "commodore"),
        ("#deb3ff", "compressor eq reverb delay"),
    ]
    paths = {i["name"]: i["svg_path"] for i in ICONS}
    lines = [
        """<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="132" viewBox="0 0 1080 132">
  <title>Pertylizer Font · Audio icons with Amiga and Commodore</title>
  <defs>
    <linearGradient id="background" x2="100%" y2="15%">
      <stop stop-color="#103338"/>
      <stop offset=".46" stop-color="#101c31"/>
      <stop offset="1" stop-color="#2c1c40"/>
    </linearGradient>
    <pattern id="grid" width="24" height="24" y="6" patternUnits="userSpaceOnUse">
      <path d="M0 24V0H24" stroke="#bfdcff" stroke-opacity=".12" fill="none"/>
    </pattern>
    <clipPath id="frame"><rect width="1080" height="132" rx="16"/></clipPath>
  </defs>
  <g clip-path="url(#frame)">
    <rect width="1080" height="132" fill="url(#background)"/>
    <rect width="1080" height="132" fill="url(#grid)"/>
    <g fill="none" stroke="#a8d7ff" stroke-width="1.5">
      <path id="wave" opacity=".21" d="M0 66Q30 65 54 54T108 66T162 66T216 66
        C250 106 258 106 288 66S326 -5 360 66S412 142 444 66S478 29 504 66
        S548 86 576 66S625 53 660 66S710 106 744 66S784 -9 816 66S859 125 888 66
        S926 38 954 66S997 82 1026 66S1060 65 1080 66"/>
      <use href="#wave" transform="translate(0 26.4) scale(1 .6)" opacity=".7"/>
      <use href="#wave" transform="translate(0 46.2) scale(1 .3)" opacity=".5"/>
    </g>
  </g>"""
    ]
    x = 56
    for color, names in groups:
        for name in names.split():
            size = 40 if name in {"amiga", "commodore"} else 36
            lines.append(
                f'  <path transform="translate({x - size // 2} {66 - size // 2}) scale({size / 24:.6f})" '
                f'fill="{color}" d="{paths[name]}"/>'
            )
            x += 54
        x += 10
    output.write_text("\n".join([*lines, "</svg>", ""]), encoding="utf-8")


def generate_readme(output):
    """Update the icon count and tables, preserving hand-written instructions."""
    source = (PROJECT_ROOT / "README.md").read_text(encoding="utf-8")
    intro, rest = source.split("<!-- icons -->")
    header, rest_badges = intro.split("<!-- badges -->")
    _, intro = rest_badges.split("<!-- end badges -->")
    repo = "https://github.com/pertyjons/pertylizer-font"
    workflow = f"{repo}/actions/workflows/check.yml"
    badges = [
        "<!-- badges -->",
        f"[![Build status]({workflow}/badge.svg?branch=main)]({workflow})",
        f"[![Font version {VERSION}](https://img.shields.io/badge/version-{VERSION}-90baff)]({repo}/releases/latest)",
        f"[![{len(ICONS)} icons](https://img.shields.io/badge/icons-{len(ICONS)}-62cfa8)](https://pertyjons.github.io/pertylizer-font/)",
        "<!-- end badges -->",
    ]
    intro = header + "\n".join(badges) + intro
    before, count = intro.split("<!-- count -->")
    _, after = count.split("<!-- end count -->")
    intro = f"{before}<!-- count -->{len(ICONS)}<!-- end count -->{after}"
    _, usage = rest.split("<!-- end icons -->")
    groups = {}
    for icon in ICONS:
        groups.setdefault(icon["category"], []).append(icon)
    lines = ["<!-- icons -->", ""]
    for category, icons in groups.items():
        lines.extend(
            [
                f"## {category}",
                "",
                "| Icon | Name | Codepoint | Aliases |",
                "|:---:|---|---|---|",
            ]
        )
        for icon in sorted(icons, key=lambda item: item["name"]):
            name = icon["name"]
            aliases = ", ".join(f"`{alias}`" for alias in icon["aliases"]) or "—"
            lines.append(
                f"| ![{name.replace('_', ' ')}](assets/icons/src/{name}.svg) "
                f"| `{name}` | `U+{icon['unicode_hex']}` | {aliases} |"
            )
        lines.append("")
    lines.append("<!-- end icons -->")
    output.write_text(intro + "\n".join(lines) + usage, encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Compare without writing")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(prefix="pertylizer-font-") as temp:
        output = Path(temp)
        assets = output / "assets"
        font = assets / "fonts/pertylizer-font.ttf"
        generate_svg_sources(assets / "icons/src")
        compile_ttf(font)
        generate_html_preview(font, output / "catalogue.html")
        generate_readme(output / "README.md")
        generate_sample(assets / "sample.svg")
        files = sorted(p.relative_to(output) for p in output.rglob("*") if p.is_file())
        if args.check:
            stale = [
                str(path)
                for path in files
                if not (PROJECT_ROOT / path).is_file()
                or (output / path).read_bytes() != (PROJECT_ROOT / path).read_bytes()
            ]
            if stale:
                parser.exit(1, "Stale assets:\n" + "\n".join(stale) + "\n")
            print(f"PASS: {len(files)} generated files match a clean rebuild")
            return
        for path in files:
            (PROJECT_ROOT / path).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(output / path, PROJECT_ROOT / path)
        print(f"Built {len(ICONS)} icons and {len(files)} generated files")


if __name__ == "__main__":
    main()

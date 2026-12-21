"""Package the verified SVGs, codepoints and license notices for GitHub Releases."""

import argparse
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tag", help="Require a tag matching the font version")
    args = parser.parse_args()
    version = (ROOT / "VERSION").read_text().strip()
    if args.tag and args.tag != f"v{version}":
        parser.error(f"Expected tag v{version}, got {args.tag}")

    icons = ROOT / "assets/icons"
    registry = icons / "codepoints.json"
    codes = json.loads(registry.read_text())
    files = [ROOT / name for name in ("LICENSE-APACHE", "LICENSE-MIT", "NOTICE.md")]
    files.append(registry)
    files.extend(icons / "src" / f"{name}.svg" for name in sorted(codes))
    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    with ZipFile(dist / "pertylizer-font-svg.zip", "w") as archive:
        for path in files:
            name = f"svg/{path.name}" if path.suffix == ".svg" else path.name
            archive.writestr(
                ZipInfo(name), path.read_bytes(), compress_type=ZIP_DEFLATED
            )

    (dist / "release.md").write_text(
        f"**{len(codes)} audio icons** for [Pertylizer](https://github.com/pertyjons/pertylizer) "
        "and other music applications.\n\n"
        "[Browse the live catalogue](https://pertyjons.github.io/pertylizer-font/) "
        "or download `catalogue.html` to explore this release offline.\n\n"
        "- `pertylizer-font.ttf` contains the complete font.\n"
        "- `pertylizer-font-svg.zip` includes standalone SVGs, codepoints and license notices.\n"
        "- `codepoints.json` maps icon names to hexadecimal Unicode values.\n\n"
        "See the attached license files and NOTICE.md for terms and third-party credits.\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()

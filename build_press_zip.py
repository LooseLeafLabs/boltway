#!/usr/bin/env python3
"""Build press/boltway-press-kit.zip for the Boltway press kit.

Run from anywhere:  python3 build_press_zip.py

What goes in the zip:
  logo/          logo.png (transparent), logo-on-dark.png, app icons, feature graphic
  nutty/         Nutty poses on transparent backgrounds, expressions and hats sheets
  screenshots/   screenshot-1.png .. screenshot-8.png from assets/, if present
  boltway-fact-sheet.md and .txt   copied from ../text/press-fact-sheet.md if that
                 file exists next to this site folder, otherwise from the copy kept
                 in press/ (press/boltway-fact-sheet.md)
  README.txt     what is in the kit

README / notes for whoever re-runs this:
  * The 8 store screenshots are not made yet. When they are added as
    assets/screenshot-1.png .. screenshot-8.png, simply re-run this script and
    they are picked up automatically. Missing ones are reported, not fatal.
  * The trailer (assets/trailer.mp4) is left out on purpose to keep the zip
    small; the press page links to it directly. Add it to EXTRA below if wanted.
  * Re-run after editing the fact sheet so the zip copy stays in sync.
Only the Python standard library is used.
"""
import shutil
import zipfile
from pathlib import Path

SITE = Path(__file__).resolve().parent
PRESS = SITE / "press"
ASSETS = SITE / "assets"
OUT = PRESS / "boltway-press-kit.zip"
FACT_SRC = SITE.parent / "text" / "press-fact-sheet.md"
FACT_COPY = PRESS / "boltway-fact-sheet.md"

FILES = {
    "logo/boltway-logo.png": PRESS / "boltway-logo.png",
    "logo/boltway-logo-on-dark.png": PRESS / "boltway-logo-on-dark.png",
    "logo/boltway-logo.svg": PRESS / "boltway-logo.svg",
    "logo/boltway-logo-wide.png": PRESS / "boltway-logo-wide.png",
    "logo/boltway-icon-1024.png": PRESS / "boltway-icon-1024.png",
    "logo/boltway-icon-512.png": PRESS / "boltway-icon-512.png",
    "logo/boltway-feature-graphic.png": PRESS / "boltway-feature-graphic.png",
    "logo/boltway-palette.png": PRESS / "boltway-palette.png",
    "nutty/nutty-expressions.png": PRESS / "nutty-expressions.png",
    "nutty/nutty-hats.png": PRESS / "nutty-hats.png",
}
EXTRA = {}  # e.g. {"trailer/boltway-trailer.mp4": ASSETS / "trailer.mp4"}

README = """Boltway press kit
=================

Boltway is a real-time deckbuilding runner for Android by Loose Leaf Labs.

logo/          Logo (transparent and on dark), app icon, feature graphic, palette
nutty/         Nutty the robot on transparent backgrounds, plus sheets
screenshots/   Store screenshots, 1080x1920 portrait
boltway-fact-sheet.md / .txt   Fact sheet, descriptions and features

Press contact: see the fact sheet.
"""


def main():
    # Keep a copy of the fact sheet inside the site so the script also works
    # when the site folder is published on its own.
    if FACT_SRC.exists():
        shutil.copyfile(FACT_SRC, FACT_COPY)
    if not FACT_COPY.exists():
        raise SystemExit(f"Fact sheet not found: {FACT_SRC} or {FACT_COPY}")

    files = dict(FILES)
    for p in sorted((PRESS / "nutty").glob("*.png")):
        files[f"nutty/{p.name}"] = p
    missing = []
    for i in range(1, 9):
        p = ASSETS / f"screenshot-{i}.png"
        if p.exists():
            files[f"screenshots/boltway-{p.name}"] = p
        else:
            missing.append(p.name)
    files.update(EXTRA)

    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("README.txt", README)
        fact = FACT_COPY.read_text(encoding="utf-8")
        z.writestr("boltway-fact-sheet.md", fact)
        z.writestr("boltway-fact-sheet.txt", fact)
        for arc, src in files.items():
            if not src.exists():
                raise SystemExit(f"Missing file: {src}")
            z.write(src, arc)

    print(f"Wrote {OUT.relative_to(SITE)} ({OUT.stat().st_size // 1024} KB, {len(files) + 3} files)")
    if missing:
        print("Screenshots not added yet (re-run once they exist): " + ", ".join(missing))


if __name__ == "__main__":
    main()

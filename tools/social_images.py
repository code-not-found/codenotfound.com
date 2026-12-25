"""Make the images that show when a page is shared, in assets/img/social/: the drawing on its dark background.

Social networks don't accept SVG, so these are JPEG files, in the 1200 x 630 they ask for. Only their crawlers
load them, never a reader. Needs Chrome or Edge.
Usage: python tools/social_images.py            the images that don't exist yet
       python tools/social_images.py <name> ... these again, after a change to the drawing
"""
import sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from browser import ROOT, bands, browse

IMG = ROOT / "assets" / "img"
OUT = IMG / "social"
SOURCES = {path.stem: path for path in (IMG / "tutorials").glob("*.svg")}
SOURCES["codenotfound"] = IMG / "icon.svg"  # for the pages without a drawing, such as the home page


def make(name):
    svg = SOURCES[name].read_text(encoding="utf-8")
    height = 630
    if name == "codenotfound":  # white, as its violet hardly shows on this background
        svg, height = svg.replace("#6D4AFF", "#fff"), 360
    page = f"""<!DOCTYPE html><meta charset="utf-8"><style>{bands()}
body {{ margin: 0; width: 1200px; height: 630px; display: grid; place-items: center; overflow: hidden;
  background: var(--glow), linear-gradient(to bottom right, var(--band)); }}
svg {{ display: block; overflow: visible; width: auto; height: {height}px; }}</style><body class="dark">{svg}"""
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        file = Path(tmp) / "page.html"
        file.write_text(page, encoding="utf-8")
        browse(f"{tmp}/profile", 1200, 630, "--hide-scrollbars", "--force-device-scale-factor=1",
               f"--screenshot={OUT / name}.jpg", file.as_uri())
    print(f"{name}: {(OUT / f'{name}.jpg').stat().st_size // 1024} KB")


names = sys.argv[1:] or sorted(name for name in SOURCES if not (OUT / f"{name}.jpg").exists())
if unknown := [name for name in names if name not in SOURCES]:
    sys.exit(f"No such image, run card_images.py first: {', '.join(unknown)}")
OUT.mkdir(exist_ok=True)
with ThreadPoolExecutor(4) as pool:
    list(pool.map(make, names))

"""Show card images on their light and dark backgrounds, and measure how far each drawing is off centre.

Writes .cache/images.png: per image a card in light and dark mode, and below it the size at the top of a page.
Needs Chrome or Edge. Usage: python tools/check_images.py <name> [<name> ...]    names without .svg
"""
import html, re, sys, tempfile
from pathlib import Path

from browser import ROOT, bands, browse

IMAGES = ROOT / "assets" / "img" / "tutorials"
SHEET = ROOT / ".cache" / "images.png"

# The box around everything but the shadows, in the 1200 x 800 of the drawing.
MEASURE = """<script>
for (const card of document.querySelectorAll("[data-name]")) {
  const svg = card.querySelector("svg"), frame = svg.getBoundingClientRect(), k = 1200 / frame.width;
  const x = [], y = [];
  for (const e of svg.querySelectorAll("path, circle, rect, ellipse")) {
    if (e.closest("defs, [clip-path]") || e.getAttribute("fill") === "#120D24") continue;
    const at = e.getScreenCTM(), style = getComputedStyle(e), length = e.getTotalLength();
    const half = style.stroke === "none" ? 0 : (parseFloat(style.strokeWidth) / 2) * Math.hypot(at.a, at.b);
    for (let i = 0; i <= 400; i++) {
      const point = e.getPointAtLength((length * i) / 400).matrixTransform(at);
      x.push(point.x - half, point.x + half);
      y.push(point.y - half, point.y + half);
    }
  }
  const [l, r] = [Math.min(...x), Math.max(...x)].map((v) => Math.round((v - frame.left) * k));
  const [t, b] = [Math.min(...y), Math.max(...y)].map((v) => Math.round((v - frame.top) * k));
  card.title = `RESULT ${card.dataset.name} ${600 - (l + r) / 2} ${400 - (t + b) / 2} ${l} ${1200 - r} ${t} ${800 - b}`;
}
</script>"""


def main(names):
    missing = [name for name in names if not (IMAGES / f"{name}.svg").exists()]
    if missing:
        sys.exit(f"No such image, run card_images.py first: {', '.join(missing)}")
    cards = ""
    for name in names:
        svg = (IMAGES / f"{name}.svg").read_text(encoding="utf-8")
        both = "".join(f'<div class="{mode} card">{svg}</div>' for mode in ("light", "dark"))
        small = "".join(f'<div class="{mode} top">{svg}</div>' for mode in ("light", "dark"))
        cards += f'<div class="row" data-name="{html.escape(name)}">{both}{small}</div>'
    page = f"""<!DOCTYPE html><meta charset="utf-8"><style>{bands()}
body {{ margin: 0; background: #888; }} .row {{ display: flex; gap: 10px; padding: 5px; height: 240px; }} svg {{ display: block; width: 100%; height: auto; }}
.card, .top {{ width: 360px; height: 240px; background: var(--glow), linear-gradient(to bottom right, var(--band)); }}
.top {{ height: 120px; width: 180px; }}</style>{cards}{MEASURE}"""
    SHEET.parent.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        file = Path(tmp) / "sheet.html"
        file.write_text(page, encoding="utf-8")
        size = (1130, 250 * len(names) + 100)
        browse(f"{tmp}/profile", *size, f"--screenshot={SHEET}", file.as_uri())
        dom = browse(f"{tmp}/profile", *size, "--dump-dom", file.as_uri())
    for name, x, y, *margins in re.findall(r'title="RESULT (\S+) (\S+) (\S+) (\S+) (\S+) (\S+) (\S+)"', dom):
        print(f"{name}: move {float(x):+.0f}, {float(y):+.0f} to centre it; margins left {margins[0]}, right {margins[1]}, top {margins[2]}, bottom {margins[3]}")
    print(f"Look at {SHEET}")


main(sys.argv[1:] or sys.exit(__doc__))

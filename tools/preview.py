"""Show the site at http://localhost:1313, refreshed on every change.

Fetches the theme, and downloads the Hugo version of .hugo-version into .cache/ (Windows), so nothing
needs installing.
Usage: python tools/preview.py [--local]    --local reads the READMEs from ../<repo>
"""
import hashlib, io, subprocess, sys, urllib.request, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERSION = (ROOT / ".hugo-version").read_text().strip()
HUGO = ROOT / ".cache" / f"hugo-{VERSION}" / "hugo.exe"
RELEASE = f"https://github.com/gohugoio/hugo/releases/download/v{VERSION}"

THEME = ROOT / "themes" / "blowfish"


def git(*args):
    subprocess.run(["git", *args], cwd=ROOT, check=True)


if not (THEME / "theme.toml").exists():
    # Blowfish doesn't build with Windows line endings, so check it out again with LF.
    git("submodule", "update", "--init", "--depth", "1")
    git("-C", str(THEME), "config", "core.autocrlf", "false")
    git("-C", str(THEME), "rm", "-r", "-q", "--cached", ".")
    git("-C", str(THEME), "reset", "-q", "--hard")

if not HUGO.exists():
    name = f"hugo_extended_{VERSION}_windows-amd64.zip"
    data = urllib.request.urlopen(f"{RELEASE}/{name}").read()
    sums = urllib.request.urlopen(f"{RELEASE}/hugo_{VERSION}_checksums.txt").read().decode()
    if f"{hashlib.sha256(data).hexdigest()}  {name}" not in sums:
        sys.exit("Hugo download: checksum mismatch")
    HUGO.parent.mkdir(parents=True, exist_ok=True)
    zipfile.ZipFile(io.BytesIO(data)).extract("hugo.exe", HUGO.parent)

subprocess.run([sys.executable, "-X", "utf8", str(ROOT / "tools" / "sync_tutorials.py"), *sys.argv[1:]], check=True)
subprocess.run([str(HUGO), "server", "--disableFastRender", "--renderToMemory"], cwd=ROOT)

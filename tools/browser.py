"""What check_images.py and social_images.py share: a headless Chrome or Edge, and the background of the drawings."""
import re, shutil, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BROWSERS = ["chrome", "google-chrome", "chromium", "msedge", r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"]


def browse(profile, width, height, *args):
    browser = next((found for b in BROWSERS if (found := shutil.which(b))), None) or sys.exit("Chrome or Edge not found")
    run = [browser, "--headless=new", "--disable-gpu", f"--user-data-dir={profile}", f"--window-size={width},{height}", *args]
    return subprocess.run(run, check=True, capture_output=True, text=True, encoding="utf-8").stdout


def bands():
    css = (ROOT / "assets/css/custom.css").read_text(encoding="utf-8")
    return "\n".join(re.findall(r"^(?::root|\.dark) \{ --band.*$", css, re.M)) or sys.exit("custom.css: no --band")

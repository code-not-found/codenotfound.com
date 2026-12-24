"""Turn the READMEs of the tutorial repos into pages under content/tutorials/.

The README stays the only source: the generated pages are git-ignored.
Usage: python tools/sync_tutorials.py            READMEs from GitHub, default branch
       python tools/sync_tutorials.py --local    READMEs from ../<repo>, to preview unpushed work
"""
import json, re, shutil, subprocess, sys
from pathlib import Path

REPOS = ["spring-security"]  # each one becomes a series
OWNER = "https://github.com/code-not-found"
ROOT = Path(__file__).resolve().parent.parent
FENCE = re.compile(r"(^```.*?^```[ \t]*$)", re.S | re.M)


def git(repo, *args):
    done = subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True, text=True, encoding="utf-8")
    return done.stdout.strip()


def fetch(name):
    if "--local" in sys.argv:
        return ROOT.parent / name
    repo = ROOT / ".cache" / name
    if repo.exists():
        git(repo, "fetch", "-q", "origin", "HEAD")
        git(repo, "reset", "-q", "--hard", "FETCH_HEAD")
    else:
        repo.parent.mkdir(exist_ok=True)
        subprocess.run(["git", "clone", "-q", f"{OWNER}/{name}.git", str(repo)], check=True)
    return repo


def split_title(text, path):
    match = re.match(r"# (.+)\n", text)
    if not match:
        sys.exit(f"{path}: the first line must be a '# title'")
    return match[1].strip(), text[match.end():].strip() + "\n"


def plain(text):
    return re.sub(r"\[([^]]*)\]\([^)]*\)", r"\1", text).replace("`", "").replace("**", "").strip()


def page(path, meta, body):
    path.parent.mkdir(parents=True, exist_ok=True)
    front = "".join(f"{key}: {json.dumps(value, ensure_ascii=False)}\n" for key, value in meta.items() if value)
    path.write_text(f"---\n{front}---\n\n{body}", encoding="utf-8", newline="\n")


def convert(body, readme, repo, name, modules, out):
    """Point relative links at the site or GitHub, copy images, and mark Mermaid diagrams."""
    def link(match):
        bang, label, target = match[1], match[2], match[3]
        if re.match(r"[a-z]+:|#|/", target):
            return match[0]
        file, _, anchor = target.partition("#")
        anchor = f"#{anchor}" if anchor else ""
        source = (readme.parent / file).resolve()
        if not source.exists():
            sys.exit(f"{readme}: broken link {target}")
        rel = source.relative_to(repo.resolve()).as_posix()
        if bang:
            out.mkdir(parents=True, exist_ok=True)
            shutil.copy(source, out / source.name)
            return f"![{label}]({source.name})"
        module = rel.removesuffix("/README.md")
        if rel == "README.md":
            return f"[{label}](/tutorials/{name}/{anchor})"
        if module in modules:
            return f"[{label}](/tutorials/{name}/{module}/{anchor})"
        kind = "tree" if source.is_dir() else "blob"
        return f"[{label}]({OWNER}/{name}/{kind}/HEAD/{rel}{anchor})"

    parts = FENCE.split(body)
    for i, part in enumerate(parts):
        if i % 2 == 0:
            parts[i] = re.sub(r"(!?)\[((?:[^][]|\[[^]]*\])*)\]\(([^)\s]+)\)", link, part)
        elif part.startswith("```mermaid"):
            parts[i] = "{{< mermaid >}}" + part[len("```mermaid"):].rstrip("`\n ") + "\n{{< /mermaid >}}"
    return "".join(parts)


def sync(name):
    repo = fetch(name)
    out = ROOT / "content" / "tutorials" / name
    shutil.rmtree(out, ignore_errors=True)
    root_readme = repo / "README.md"
    title, body = split_title(root_readme.read_text(encoding="utf-8"), root_readme)

    # The tutorials table in the root README gives the order and the descriptions.
    rows = re.findall(r"^\| \[[^]]+\]\(([^)/]+)/README\.md\) \| (.+?) \|$", body, re.M)
    modules = [module for module, _ in rows]
    missing = {p.parent.name for p in repo.glob("*/README.md")} - set(modules)
    if missing:
        sys.exit(f"{name}: not in the root README's table: {', '.join(sorted(missing))}")

    intro = re.sub(r"^\[!\[.*\n", "", body.split("\n## Tutorials")[0], flags=re.M).strip() + "\n"
    page(out / "_index.md", {"title": title, "weight": REPOS.index(name) + 1},
         convert(intro, root_readme, repo, name, modules, out))

    for weight, (module, description) in enumerate(rows, 1):
        readme = repo / module / "README.md"
        title, body = split_title(readme.read_text(encoding="utf-8"), readme)
        dates = git(repo, "log", "--format=%cs", "--", module).splitlines() or [""]
        source = f"The complete source code is [on GitHub]({OWNER}/{name}/tree/HEAD/{module}).\n\n"
        target = out / module
        page(target / "index.md",
             {"title": title, "description": plain(description), "summary": plain(description),
              "date": dates[-1], "lastmod": dates[0], "weight": weight},
             source + convert(body, readme, repo, name, modules, target))
    print(f"{name}: {len(rows)} tutorials")


for repo_name in REPOS:
    sync(repo_name)

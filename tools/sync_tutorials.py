"""Turn the READMEs of the tutorial repos into pages.

The root README of a repo becomes content/topics/<repo>/, and the README of each module a blog article in
content/blog/generated/<module>/. The READMEs stay the only source: the generated pages are git-ignored.
Usage: python tools/sync_tutorials.py            READMEs from GitHub, default branch
       python tools/sync_tutorials.py --local    READMEs from ../<repo>, to preview unpushed work
"""
import json, re, shutil, subprocess, sys
from pathlib import Path

from published import PUBLISHED

REPOS = {  # in this order, with these tags; the first is the main tag
    "spring-security": ["Spring Security", "Spring", "Java"],
    "spring-kafka": ["Spring Kafka", "Spring", "Java"],
    "spring-ws": ["Spring WS", "Spring", "Java"],
    "spring-jms": ["Spring JMS", "Spring", "Java"],
    "spring-batch": ["Spring Batch", "Spring", "Java"],
    "spring-graphql": ["Spring GraphQL", "Spring", "Java"],
    "jms": ["JMS", "Java"],
    "cxf-jaxws": ["Apache CXF", "Java"],
    "jaxb": ["JAXB", "Java"],
    "jsf-primefaces": ["PrimeFaces", "Java"],
    "grpc-java": ["gRPC", "Java"],
    "service-mesh-istio": ["Istio"],
}
OWNER = "https://github.com/code-not-found"
ROOT = Path(__file__).resolve().parent.parent
TOPICS = ROOT / "content" / "topics"
ARTICLES = ROOT / "content" / "blog" / "generated"
ASK = re.compile(r"\[open an issue or start a discussion[^]]*\]\([^)]*\)")  # on the site, readers can comment instead
ALSO = re.compile(r"^_.* also on \[codenotfound\.com\]\([^)]*\)\._\n+", re.M)  # the READMEs link to the site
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
    return match[1].strip(), ALSO.sub("", text[match.end():], count=1).strip() + "\n"


def plain(text):
    return re.sub(r"\[([^]]*)\]\([^)]*\)", r"\1", text).replace("`", "").replace("**", "").strip()


def page(path, meta, body):
    path.parent.mkdir(parents=True, exist_ok=True)
    front = "".join(f"{key}: {json.dumps(value, ensure_ascii=False)}\n" for key, value in meta.items() if value not in (None, ""))
    path.write_text(f"---\n{front}---\n\n{body}", encoding="utf-8", newline="\n")


def image(*names):
    """The card image: the first of these that exists in assets/img/tutorials/."""
    return next((f"img/tutorials/{n}.svg" for n in names if (ROOT / f"assets/img/tutorials/{n}.svg").exists()), None)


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
            return f"[{label}](/topics/{name}/{anchor})"
        if module in modules:
            return f"[{label}](/blog/{module}/{anchor})"
        kind = "tree" if source.is_dir() else "blob"
        return f"[{label}]({OWNER}/{name}/{kind}/HEAD/{rel}{anchor})"

    parts = FENCE.split(body)
    for i, part in enumerate(parts):
        if i % 2 == 0:
            parts[i] = re.sub(r"(!?)\[((?:[^][]|\[[^]]*\])*)\]\(([^)\s]+)\)", link, part)
        elif part.startswith("```mermaid"):
            parts[i] = "{{< diagram >}}" + part[len("```mermaid"):].rstrip("`\n ") + "\n{{< /diagram >}}"
    return "".join(parts)


def sync(name):
    repo = fetch(name)
    out = TOPICS / name
    root_readme = repo / "README.md"
    topic, intro = split_title(root_readme.read_text(encoding="utf-8"), root_readme)

    # The tutorials table in the root README gives the order and the descriptions.
    rows = re.findall(r"^\| \[[^]]+\]\(([^)/]+)/README\.md\) \| (.+?) \|$", intro, re.M)
    modules = [module for module, _ in rows]
    missing = {p.parent.name for p in repo.glob("*/README.md")} - set(modules)
    if missing:
        sys.exit(f"{name}: not in the root README's table: {', '.join(sorted(missing))}")

    dates = []  # of each tutorial: published, updated
    for place, (module, description) in enumerate(rows):
        readme = repo / module / "README.md"
        title, body = split_title(readme.read_text(encoding="utf-8"), readme)
        commits = [line.split(" ", 1) for line in git(repo, "log", "--format=%cs %an", "--", module).splitlines()] or [["", ""]]
        updated = next((date for date, author in commits if not author.endswith("[bot]")), commits[0][0])  # not by Dependabot
        published = PUBLISHED.get(module) or commits[-1][0]
        dates.append((published, updated))
        if published:  # on the same day, the order of the table decides
            published += f"T00:{place:02}:00Z"
        source = f"The complete source code is [on GitHub]({OWNER}/{name}/tree/HEAD/{module}).\n\n"
        target = ARTICLES / module
        read = re.search(r"^[*-] About (\d+) minutes? to read$", body, re.M)
        page(target / "index.md",
             {"title": title, "url": f"/blog/{module}/", "description": plain(description), "summary": plain(description),
              "date": published, "lastmod": updated, "minutes": read and int(read[1]),
              "tags": REPOS[name], "topic": REPOS[name][0], "featureimage": image(module, name)},
             source + convert(ASK.sub("leave a comment below", body), readme, repo, name, modules, target))
    # The topic: as old as its first tutorial, and updated with the last one.
    intro = re.sub(r"^\[!\[.*\n", "", intro, flags=re.M).strip() + "\n"  # without the badges
    description = plain(intro.split("\n\n")[0])
    page(out / "index.md",
         {"title": topic.removesuffix(" Tutorials"), "description": description, "summary": description, "showSummary": True,
          "showReadingTime": False, "tags": REPOS[name], "topic": REPOS[name][0], "featureimage": image(name),
          "weight": list(REPOS).index(name) + 1,
          "date": min((published for published, _ in dates), default=None), "lastmod": max((updated for _, updated in dates), default=None)},
         convert(intro, root_readme, repo, name, modules, out))
    print(f"{name}: {len(rows)} articles")


for old in [ARTICLES, *(path for path in TOPICS.iterdir() if path.is_dir())]:
    shutil.rmtree(old, ignore_errors=True)
for repo_name in REPOS:
    sync(repo_name)
unknown = [module for module in PUBLISHED if not (ARTICLES / module).exists()]
if unknown:
    sys.exit(f"published.py: no such article: {', '.join(unknown)}")

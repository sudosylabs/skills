"""Check the tracked catalog without running skill or exercise code."""
from collections import Counter
from pathlib import Path
import re
import subprocess
import sys
import unicodedata
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
ROUTE = re.compile(r"^- \*\*`([a-z0-9-]+)`\*\* — .+\?$", re.M)
LINK = re.compile(r"\]\(([^)\s]+)\)")
errors = []


def issue(path, message):
    errors.append(f"{path}: {message}")


def prose(path, text):
    fence = None
    for line in text.splitlines():
        if fence:
            if re.fullmatch(r" {0,3}" + fence[0] + "{%d,}" % len(fence) + r"\s*", line):
                fence = None
        elif match := FENCE.match(line):
            fence = match[1]
        else:
            yield line
    if fence:
        issue(path, "unclosed code fence")


def slug(title):
    title = re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", title.strip().lower())
    return "".join(c for c in title if c in " _-" or
                   unicodedata.category(c)[0] in "LMN").replace(" ", "-")


def package(path, text):
    # The catalog uses a deliberately small, single-line subset of YAML.
    match = re.match(r"\A---\nname: ([a-z0-9]+(?:-[a-z0-9]+)*)\n"
                     r"description: ([^\n]+)\n---\n", text)
    if not match:
        issue(path, "expected name and single-line description in frontmatter")
        return
    name, description = match.groups()
    if name != path.parent.name or len(name) > 64:
        issue(path, "name must match its folder and fit 64 characters")
    if (len(description) > 1024 or not description[0].isalpha()
            or re.search(r":\s| #|[<>]|\bTODO\b", description)
            or description.lower() in {"true", "false", "null", "yes", "no", "on", "off"}):
        issue(path, "use a short plain-text description suitable for discovery")
    if not text[match.end():].strip():
        issue(path, "empty skill")


def check_catalog():
    files = {Path(p) for p in subprocess.check_output(
        ["git", "ls-files", "-z"], cwd=ROOT, text=True).split("\0") if p}
    docs = {}
    anchors = {}
    for path in sorted(files):
        src = ROOT / path
        if src.is_symlink() or not src.is_file() or not src.resolve().is_relative_to(ROOT):
            issue(path, "expected a regular file inside the repository")
            continue
        if path.suffix != ".md":
            continue
        text = src.read_text(encoding="utf-8")
        docs[path] = "\n".join(prose(path, text))
        anchors[path] = {slug(h) for h in re.findall(r"^#{1,6}\s+(.+)$", docs[path], re.M)}
        if path.name == "SKILL.md":
            package(path, text)
    catalog = Path("README.md")
    foundation = Path("foundation.md")
    for required in (catalog, foundation, Path("LICENSE"), Path("CONTRIBUTING.md")):
        if required not in files:
            issue(required, "required file missing")
    names = {p.parts[1] for p in files if len(p.parts) >= 2 and p.parts[0] == "skills"}
    if not names:
        issue("skills", "empty catalog")
    for name in sorted(names):
        primary = Path("skills") / name / "SKILL.md"
        if primary not in docs:
            issue(primary, "missing skill")
        if f"]({primary.as_posix()})" not in docs.get(catalog, ""):
            issue(primary, "missing README catalog entry")
        examples = primary.parent / "references/examples.md"
        if examples in docs:
            cases = [slug(h) for h in re.findall(r"^## (.+)$", docs[examples], re.M)]
            for case, count in Counter(cases).items():
                if count > 1 or f"](references/examples.md#{case})" not in docs.get(primary, ""):
                    issue(examples, f"duplicate or unreachable case #{case}")
    routes = Counter(ROUTE.findall(docs.get(foundation, "")))
    # Other collections can have their own catalog sections and routing.
    _, separator, engineering = docs.get(catalog, "").partition("## Engineering collection\n")
    engineering = engineering.split("\n## ", 1)[0]
    listed = Counter(re.findall(r"\]\(skills/([a-z0-9-]+)/SKILL\.md\)", engineering))
    if not separator or listed != routes:
        issue(catalog, "engineering catalog and foundation routes differ")
    if not routes:
        issue(foundation, "no engineering routes found")
    for name, count in routes.items():
        if count != 1 or name not in names:
            issue(foundation, f"unknown or duplicate skill {name}")
    links = 0
    for path, body in docs.items():
        for href in LINK.findall(body):
            if href.startswith(("https://", "http://", "mailto:")):
                continue
            links += 1
            rel, _, anchor = unquote(href).partition("#")
            target = (ROOT / path.parent / rel if rel else ROOT / path).resolve()
            boundary = ROOT / path.parts[0] / path.parts[1] if path.parts[0] == "skills" else ROOT
            if not target.is_relative_to(boundary):
                issue(path, f"link escapes its boundary: {href}")
                continue
            dest = target.relative_to(ROOT)
            if dest not in files and (not target.is_dir() or not any(p.is_relative_to(dest) for p in files)):
                issue(path, f"missing link target: {href}")
            elif anchor and anchor not in anchors.get(dest, set()):
                issue(path, f"missing heading: {href}")
    if errors:
        sys.exit("\n".join(errors))
    print(f"Checked {len(names)} packages, {len(routes)} engineering routes and {links} local links.")


if __name__ == "__main__":
    check_catalog()

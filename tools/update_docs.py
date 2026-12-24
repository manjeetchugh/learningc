#!/usr/bin/env python3
"""Rebuilds the Previous/Next navigation on every doc and checks local links.

To add a topic: create the .md file, add one line to PATH in learning order,
then run `python3 tools/update_docs.py` from the repository root.
Also add it to the Table of Contents in c/README.md.
"""
import re
import sys
from pathlib import Path
from urllib.parse import quote, unquote

ROOT = Path(__file__).resolve().parent.parent / "c"
DOCS = ROOT / "Documentation"
COND = "Conditonal Statements"

# Learning order: basics first. (file inside c/Documentation, title)
PATH = [
    ("Basics/syntax.md", "Basic Rules & Syntax"),
    ("Basics/data_types.md", "Data Types"),
    ("Variables/variables.md", "Variables"),
    ("Variables/constants.md", "Constants"),
    ("Basics/operators.md", "Operators"),
    (f"{COND}/statements.md", "Conditional Statements"),
    (f"{COND}/loops.md", "Loops"),
    ("Functions/functions.md", "Functions"),
    ("Functions/parameters.md", "Parameter Passing"),
    ("Functions/recursion.md", "Recursion"),
    ("Functions/inline_functions.md", "Inline Functions"),
    ("Functions/nested_functions.md", "Nested Functions (GCC)"),
    ("cheatsheet.md", "Cheatsheet"),
]
START, END = "<!-- nav:start -->", "<!-- nav:end -->"


def rel(src, dst):
    import os
    return quote(os.path.relpath(dst, src.parent))


def with_nav(i):
    page = DOCS / PATH[i][0]
    text = page.read_text(encoding="utf-8")
    text = re.sub(rf"\n*{START}.*?{END}\n*", "\n", text, flags=re.S).rstrip()
    links = []
    if i > 0:
        links.append(f"⬅️ [{PATH[i-1][1]}]({rel(page, DOCS / PATH[i-1][0])})")
    links.append(f"🏠 [All topics]({rel(page, ROOT / 'README.md')})")
    if i < len(PATH) - 1:
        links.append(f"[Next: {PATH[i+1][1]}]({rel(page, DOCS / PATH[i+1][0])}) ➡️")
    step = f"**Step {i+1} of {len(PATH)}**"
    nav = f"{START}\n\n---\n\n{step} · {' · '.join(links)}\n\n{END}"
    page.write_text(f"{text}\n\n{nav}\n", encoding="utf-8")


def anchors(md):
    """Heading anchors the way GitHub builds them."""
    found, seen, code = set(), {}, False
    for line in md.read_text(encoding="utf-8").splitlines():
        if line.lstrip().startswith("```"):
            code = not code
        m = None if code else re.match(r"#{1,6}\s+(.*)", line)
        if m:
            title = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", m.group(1)).strip()
            slug = re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-")
            n = seen.get(slug, 0)
            seen[slug] = n + 1
            found.add(f"{slug}-{n}" if n else slug)
    return found


def check():
    bad, total = [], 0
    for md in ROOT.rglob("*.md"):
        body = re.sub(r"```.*?```", "", md.read_text(encoding="utf-8"), flags=re.S)
        for url in re.findall(r"\]\(([^)\s]+)\)", body):
            if re.match(r"[a-z]+:", url):
                continue
            total += 1
            path, _, frag = url.partition("#")
            if path.startswith("/"):
                target = ROOT.parent / unquote(path).lstrip("/")
            else:
                target = md.parent / unquote(path) if path else md
            if not target.exists() or (frag and unquote(frag) not in anchors(target)):
                bad.append(f"{md.relative_to(ROOT.parent)}: {url}")
    print(f"{total} local links checked, {len(bad)} broken")
    print("\n".join(bad))
    return bad


if __name__ == "__main__":
    missing = {p.relative_to(DOCS).as_posix() for p in DOCS.rglob("*.md")} - {p for p, _ in PATH}
    if missing:
        print("Not in PATH yet:", ", ".join(sorted(missing)))
    if "--check" not in sys.argv:
        for i in range(len(PATH)):
            with_nav(i)
    sys.exit(1 if check() else 0)

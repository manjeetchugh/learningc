#!/usr/bin/env python3
"""Rebuild documentation navigation and check local links.

Add new steps to PATH and README.md, then run:
    python3 tools/update_docs.py
Use --check to skip navigation updates.
"""
import os
import re
import sys
from pathlib import Path
from urllib.parse import quote, unquote

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "Documentation"
CHEATSHEET = DOCS / "cheatsheet.md"
START, END = "<!-- nav:start -->", "<!-- nav:end -->"

# (Path relative to Documentation, title), in learning order.
PATH = [
    ("Introduction/README.md", "Introduction to C"),
    ("Basics/syntax.md", "Basic rules and syntax"),
    ("Basics/data_types.md", "Data types"),
    ("Variables/variables.md", "Variables"),
    ("Variables/constants.md", "Constants"),
    ("Basics/operators.md", "Operators"),
    ("Conditonal Statements/statements.md", "Conditionals"),
    ("Conditonal Statements/loops.md", "Loops"),
    ("Functions/functions.md", "Functions"),
    ("Functions/parameters.md", "Parameter passing"),
    ("Functions/recursion.md", "Recursion"),
    ("Functions/inline_functions.md", "Inline functions"),
    ("Functions/nested_functions.md", "Nested functions (GCC)"),
    ("Arrays and Strings/arrays.md", "Arrays"),
    ("Arrays and Strings/multidimensional_arrays.md", "Multidimensional arrays"),
    ("Arrays and Strings/strings.md", "Strings"),
    ("Arrays and Strings/string_functions.md", "String functions"),
    ("Pointers/pointers.md", "Pointers"),
    ("Pointers/pointer_arithmetic.md", "Pointer arithmetic"),
    ("Pointers/double_pointer.md", "Double pointers"),
    ("Pointers/function_pointer.md", "Function pointers"),
    ("Structures/structures.md", "Structures"),
    ("Structures/unions.md", "Unions"),
    ("Structures/enums.md", "Enums"),
    ("Miscellaneous/Memory Management/memory_layout.md", "Memory layout"),
    ("Miscellaneous/Memory Management/dynamic_memory_allocation.md", "Dynamic allocation"),
    ("Miscellaneous/File Handling/file_handling.md", "File handling"),
    ("Miscellaneous/File Handling/reading_content_of_file.md", "Reading files"),
    ("Miscellaneous/File Handling/read_write_structures_file.md", "Binary records"),
    ("Miscellaneous/File Handling/eof_and_file_deletion.md", "EOF and file deletion"),
    ("Miscellaneous/Header Files/header_files.md", "Header files"),
    ("Miscellaneous/Header Files/time_h.md", "Time library"),
    ("Miscellaneous/Preprocessor/c_preprocessors.md", "Preprocessor"),
    ("Miscellaneous/Preprocessor/macros.md", "Macros"),
    ("Miscellaneous/Storage Classes/storage_classes.md", "Storage classes"),
    ("Miscellaneous/Linkage/internal_and_external_linkage.md", "Linkage"),
    ("Miscellaneous/Error Handling/error_handling.md", "Error handling"),
    ("Miscellaneous/Error Handling/goto_exception_handling.md", "Cleanup with goto"),
    ("Miscellaneous/Error Handling/divide_by_zero.md", "Division by zero"),
    ("Advanched Concepts/variadic_functions.md", "Variadic functions"),
    ("Advanched Concepts/generic_keyword.md", "Generic selection"),
    ("Advanched Concepts/multithreading.md", "Multithreading"),
    ("Advanched Concepts/signals.md", "Signals"),
    ("Advanched Concepts/input_output_system_calls.md", "POSIX file I/O"),
    ("Advanched Concepts/socket_programming.md", "Socket programming"),
]


def rel(src, dst):
    return quote(os.path.relpath(dst, src.parent).replace(os.sep, "/"))


def write_nav(page, links, step=None):
    text = page.read_text(encoding="utf-8")
    text = re.sub(rf"\n*{START}.*?{END}\n*", "\n", text, flags=re.S).rstrip()
    label = f"**Step {step} of {len(PATH)}** · " if step else ""
    nav = f"{START}\n\n---\n\n{label}{' · '.join(links)}\n\n{END}"
    page.write_text(f"{text}\n\n{nav}\n", encoding="utf-8")


def with_nav(i):
    page = DOCS / PATH[i][0]
    links = []
    if i > 0:
        links.append(f"⬅️ [{PATH[i-1][1]}]({rel(page, DOCS / PATH[i-1][0])})")
    links.append(f"🏠 [All topics]({rel(page, ROOT / 'README.md')})")
    links.append(f"🗒️ [Cheatsheet]({rel(page, CHEATSHEET)})")
    if i < len(PATH) - 1:
        links.append(f"[Next: {PATH[i+1][1]}]({rel(page, DOCS / PATH[i+1][0])}) ➡️")
    write_nav(page, links, i + 1)


def cheatsheet_nav():
    links = [f"🏠 [All topics]({rel(CHEATSHEET, ROOT / 'README.md')})", "🗒️ **Cheatsheet**"]
    write_nav(CHEATSHEET, links)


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
    for md in [ROOT / "README.md", *DOCS.rglob("*.md")]:
        body = re.sub(r"```.*?```", "", md.read_text(encoding="utf-8"), flags=re.S)
        for url in re.findall(r"\]\(([^)\s]+)\)", body):
            if re.match(r"[a-z]+:", url):
                continue
            total += 1
            path, _, frag = url.partition("#")
            if path.startswith("/"):
                target = ROOT / unquote(path).lstrip("/")
            else:
                target = md.parent / unquote(path) if path else md
            if not target.exists() or (frag and unquote(frag) not in anchors(target)):
                bad.append(f"{md.relative_to(ROOT)}: {url}")
    print(f"{total} local links checked, {len(bad)} broken")
    print("\n".join(bad))
    return bad




if __name__ == "__main__":
    missing = {p.relative_to(DOCS).as_posix() for p in DOCS.rglob("*.md")} - {p for p, _ in PATH} - {"cheatsheet.md"}
    if missing:
        print("Not in PATH yet:", ", ".join(sorted(missing)))
    if "--check" not in sys.argv:
        for i in range(len(PATH)):
            with_nav(i)
        cheatsheet_nav()
    sys.exit(1 if check() else 0)

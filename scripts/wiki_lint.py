"""Lint the research wiki (Karpathy Wiki Skill, lint operation).

Checks every Markdown page under wiki/ for:
- broken Obsidian wikilinks ([[target]] with no matching page),
- orphan pages (no other page links to them; index pages are exempt),
- missing source line (no DOI, "Source" or file path reference).

Exit code 0 when clean, 1 when problems are found. Reads only; never edits.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WIKI = ROOT / "wiki"
LINK = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|[^\]]*)?\]\]")
SOURCE = re.compile(r"(doi|10\.\d{4,}/|source|runs/|results/|references/)", re.IGNORECASE)
EXEMPT_SOURCE = {"index", "WIKI-RULES", "future-research"}
# Backlinks reserved by WIKI-RULES.md for future pristine-graphene pages.
RESERVED = {"graphene", "dirac-point", "band-structure", "density-of-states", "qe-runs"}


def main():
    pages = {p.stem: p for p in WIKI.rglob("*.md")}
    incoming = {name: 0 for name in pages}
    problems = []

    for name, path in sorted(pages.items()):
        text = path.read_text(encoding="utf-8")
        for target in LINK.findall(text):
            target = target.strip()
            if target in pages:
                if target != name:
                    incoming[target] += 1
            elif target not in RESERVED:
                problems.append(f"broken link: {path.relative_to(ROOT)} -> [[{target}]]")
        if name not in EXEMPT_SOURCE and not SOURCE.search(text):
            problems.append(f"no source line: {path.relative_to(ROOT)}")

    for name, count in sorted(incoming.items()):
        if count == 0 and name not in {"index", "WIKI-RULES"}:
            problems.append(f"orphan page: {pages[name].relative_to(ROOT)}")

    print(f"Checked {len(pages)} pages.")
    for line in problems:
        print(line)
    print("OK" if not problems else f"{len(problems)} problem(s)")
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())

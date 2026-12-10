"""Check that every figure in the repository can be regenerated.

Run from the repository root:  python scripts/check_figures.py [--files a.md b.md]

A figure is a Markdown image, ![caption](figures/name.svg). Each one must:
  - be a local file in a `figures/` folder beside the Markdown file that shows it;
  - be .svg (preferred) or .png;
  - be named, by its file name, in a Python script in that same `figures/` folder,
    so that a reviewer can run the script and get the figure back.
Images from the web are refused: a figure the repository can't regenerate is a claim nobody can check.

Exits 1 and lists every problem if any figure fails. Standard library only.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IMAGE = re.compile(r"!\[[^\]]*\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
FENCE = re.compile(r"^```.*?^```", re.M | re.S)
INLINE_CODE = re.compile(r"`[^`\n]*`")
KINDS = {".svg", ".png"}
SKIP = {".git", ".lake", "node_modules", ".github"}


def markdown_files() -> list[Path]:
    return sorted(p for p in ROOT.rglob("*.md") if not SKIP & set(p.relative_to(ROOT).parts))


def check(md: Path) -> list[str]:
    text = INLINE_CODE.sub("", FENCE.sub("", md.read_text(encoding="utf-8")))  # images in code are examples, not figures
    problems = []
    for target in IMAGE.findall(text):
        if re.match(r"[a-z]+://", target, re.I):
            problems.append(f"{target}: images from the web aren't allowed; commit the figure and the script that makes it")
            continue
        # "/proposals/x/figures/a.svg" is from the repository root: GitHub and RisingHive both read it so.
        fig = (ROOT / target.lstrip("/")).resolve() if target.startswith("/") else (md.parent / target).resolve()
        if fig.suffix.lower() not in KINDS:
            problems.append(f"{target}: a figure must be .svg or .png")
        if fig.parent.name != "figures" or fig.parent.parent != md.parent.resolve():
            problems.append(f"{target}: put figures in a 'figures/' folder beside this file")
        if not fig.exists():
            problems.append(f"{target}: file not found")
            continue
        scripts = list(fig.parent.glob("*.py"))
        if not any(fig.name in s.read_text(encoding="utf-8", errors="replace") for s in scripts):
            problems.append(f"{target}: no script in {fig.parent.relative_to(ROOT).as_posix()}/ names '{fig.name}'")
    return problems


def main(argv: list[str]) -> int:
    files = [Path(a).resolve() for a in argv[argv.index("--files") + 1:]] if "--files" in argv else markdown_files()
    failures = 0
    for md in files:
        for problem in check(md):
            failures += 1
            print(f"{md.relative_to(ROOT).as_posix()}: {problem}")
    print(f"checked {len(files)} file(s), {failures} problem(s)")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

"""Re-run every computed number in the project.

A file shows a number it computed with a fenced block whose language is `check`:

    ```check
    D = 26 * 3.0857e22          # m, 26 Mpc
    dt = 1.74                   # s
    near(dt / (D / 2.998e8), 6.5e-16, rel=0.05)
    ```

The block is plain Python. It may import only math, cmath, fractions, decimal and statistics,
and states each number the text gives with near(value, stated, rel=...) or assert. This script
runs every block on its own, with a time limit, and fails if any assertion fails.

    python scripts/run_checks.py                  # every file
    python scripts/run_checks.py --files a.md b.md
"""
from __future__ import annotations

import argparse
import ast
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BLOCK = re.compile(r"^```check[ \t]*\n(.*?)^```", re.M | re.S)
ALLOWED_IMPORTS = {"math", "cmath", "fractions", "decimal", "statistics"}
FORBIDDEN_NAMES = {"open", "exec", "eval", "compile", "__import__", "input", "globals", "locals", "vars",
                   "getattr", "setattr", "delattr", "breakpoint", "help", "exit", "quit"}
PRELUDE = '''
import math
def near(value, stated, rel=0.01, abs=0.0):
    """True if value is within rel (fraction) or abs of the stated number; otherwise fail with both."""
    if not (math.isclose(value, stated, rel_tol=rel, abs_tol=abs)):
        raise AssertionError(f"computed {value:.6g}, the text says {stated:.6g} (allowed: rel {rel}, abs {abs})")
    return True
'''


def files_with_checks() -> list[Path]:
    out = []
    for folder in ["constraints", "survey", "synthesis", "proposals", "replications"]:
        out += [p for p in sorted((ROOT / folder).rglob("*.md")) if p.name != "README.md"]
    return out


def unsafe(code: str) -> str | None:
    """A reason the block can't be run, or None. Blocks are arithmetic, not programs."""
    try:
        tree = ast.parse(code)
    except SyntaxError as e:
        return f"not valid Python: {e.msg} (line {e.lineno})"
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            bad = [a.name for a in node.names if a.name.split(".")[0] not in ALLOWED_IMPORTS]
            if bad:
                return f"imports {', '.join(bad)}; only {', '.join(sorted(ALLOWED_IMPORTS))} are allowed"
        elif isinstance(node, ast.ImportFrom):
            if (node.module or "").split(".")[0] not in ALLOWED_IMPORTS:
                return f"imports from {node.module}; only {', '.join(sorted(ALLOWED_IMPORTS))} are allowed"
        elif isinstance(node, ast.Name) and node.id in FORBIDDEN_NAMES:
            return f"uses {node.id}, which a calculation does not need"
        elif isinstance(node, ast.Attribute) and node.attr.startswith("__"):
            return f"uses {node.attr}, which a calculation does not need"
    return None


def run(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    problems = []
    for m in BLOCK.finditer(text):
        line = text[: m.start()].count("\n") + 1
        where = f"{path.relative_to(ROOT).as_posix()}:{line}"
        code = m.group(1)
        reason = unsafe(code)
        if reason:
            problems.append(f"{where}: check block {reason}")
            continue
        try:
            r = subprocess.run([sys.executable, "-I", "-c", PRELUDE + code], capture_output=True, text=True,
                               timeout=30, cwd=ROOT / "scripts")
        except subprocess.TimeoutExpired:
            problems.append(f"{where}: check block took over 30 seconds")
            continue
        if r.returncode != 0:
            err = (r.stderr.strip().splitlines() or ["failed"])[-1]
            problems.append(f"{where}: {err}")
    return problems


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--files", nargs="*", help="check only these files")
    args = ap.parse_args()
    files = files_with_checks()
    if args.files is not None:
        wanted = {(ROOT / f).resolve() for f in args.files}
        files = [f for f in files if f.resolve() in wanted]
    blocks = problems = 0
    for f in files:
        n = len(BLOCK.findall(f.read_text(encoding="utf-8")))
        if not n:
            continue
        blocks += n
        for p in run(f):
            problems += 1
            print("error: " + p)
    print(f"{blocks} check blocks in {len(files)} files: {problems} failed.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())

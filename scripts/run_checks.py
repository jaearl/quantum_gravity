"""Re-run every computed number in the project.

A file shows a number it computed with a fenced block whose language is `check`:

    ```check
    D = 26 * 3.0857e22          # m, 26 Mpc
    dt = 1.74                   # s
    near(dt / (D / 2.998e8), 6.5e-16, rel=0.05)
    ```

The block is plain Python. It may import the standard library's math, cmath, fractions, decimal and
statistics, numpy, scipy, sympy and mpmath at the versions in requirements-checks.txt
(pip install -r requirements-checks.txt), and the project's own package qg. It states each number the text gives with
near(value, stated, rel=...) or assert. This script runs every block on its own, with a time limit,
and fails if any assertion fails. Blocks may not read or write files or turn strings into code.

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
ALLOWED_IMPORTS = {"math", "itertools", "random", "cmath", "fractions", "decimal", "statistics", "numpy", "scipy", "sympy", "mpmath",
                   "qg"}  # qg: the project's own tested functions (qg/README.md), changed only by coordinators
FORBIDDEN_NAMES = {"open", "exec", "eval", "compile", "__import__", "input", "globals", "locals", "vars",
                   "getattr", "setattr", "delattr", "breakpoint", "help", "exit", "quit",
                   "sympify", "parse_expr", "lambdify"}
# Library calls that read or write files, or run a string as code.
FORBIDDEN_ATTRS = {"load", "loads", "save", "savez", "savez_compressed", "savetxt", "loadtxt", "genfromtxt", "fromfile",
                   "tofile", "memmap", "DataSource", "sympify", "parse_expr", "lambdify", "S", "system", "popen",
                   "loadmat", "savemat", "preview", "plot", "ctypeslib", "f2py", "testing", "show_config"}
# Ignore PYTHON* variables and never import from the current folder, but keep user-installed packages.
ISOLATE = ["-E", "-P"] if sys.version_info >= (3, 11) else ["-I"]
NAMING_CALLS = {"Symbol", "symbols", "Dummy", "Function", "IndexedBase", "Idx", "MatrixSymbol", "Wild"}
PRELUDE = f'''
import sys as _sys
_sys.path.insert(0, {str(ROOT)!r})
del _sys
import math
def near(value, stated, rel=0.01, abs=0.0):
    """True if value is within rel (fraction) or abs of the stated number; otherwise fail with both."""
    if not (math.isclose(value, stated, rel_tol=rel, abs_tol=abs)):
        raise AssertionError(f"computed {{value:.6g}}, the text says {{stated:.6g}} (allowed: rel {{rel}}, abs {{abs}})")
    return True
'''


def files_with_checks() -> list[Path]:
    out = []
    for folder in ["constraints", "survey", "synthesis", "proposals", "replications", "sources/notes", "sources/checks", "qg", "problems"]:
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
        elif isinstance(node, ast.Attribute) and (node.attr.startswith("__") or node.attr in FORBIDDEN_ATTRS):
            return f"uses {node.attr}, which a calculation does not need"
        elif isinstance(node, ast.alias) and node.name == "*":
            return "uses import *; import the names you need"
        elif isinstance(node, ast.alias) and node.name in FORBIDDEN_NAMES | FORBIDDEN_ATTRS:
            return f"imports {node.name}, which a calculation does not need"
    # sympy turns a string argument into code; with sympy, strings may only be assert messages.
    uses_sympy = any(isinstance(n, (ast.Import, ast.ImportFrom)) and
                     any((getattr(n, "module", None) or a.name).split(".")[0] == "sympy" for a in n.names)
                     for n in ast.walk(tree))
    if uses_sympy:
        messages = {id(n.msg) for n in ast.walk(tree) if isinstance(n, ast.Assert) and n.msg is not None}
        for n in ast.walk(tree):
            if isinstance(n, ast.Call):
                f = n.func.attr if isinstance(n.func, ast.Attribute) else getattr(n.func, "id", "")
                if f in NAMING_CALLS:  # Symbol("x"), symbols("x y"): a name, not an expression
                    messages |= {id(a) for a in n.args}
                messages |= {id(k.value) for k in n.keywords}  # method="..." and the like are options, not code
        for n in ast.walk(tree):
            if isinstance(n, ast.JoinedStr) and id(n) in messages:
                messages |= {id(v) for v in ast.walk(n)}
        for n in ast.walk(tree):
            if isinstance(n, ast.Constant) and isinstance(n.value, str) and id(n) not in messages:
                return "uses sympy with a string; build expressions from symbols (sympy turns strings into code)"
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
            r = subprocess.run([sys.executable, *ISOLATE, "-c", PRELUDE + code], capture_output=True, text=True,
                               timeout=60, cwd=ROOT / "scripts")
        except subprocess.TimeoutExpired:
            problems.append(f"{where}: check block took over 60 seconds")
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

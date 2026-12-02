"""Pick the accepted file an audit checks, at random but so anyone can repeat the pick.

    python scripts/pick_audit.py <your RisingHive username> <today's date, YYYY-MM-DD>

The same username and date always give the same file on the same commit of main, so a reviewer
can confirm the auditor did not choose what to check. Library entries, survey cells and synthesis
files are all eligible; each is equally likely.
"""
from __future__ import annotations

import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def eligible() -> list[str]:
    files = [p for p in ROOT.glob("constraints/*.md")]
    files += [p for p in ROOT.glob("survey/*/*.md")]
    files += [p for p in ROOT.glob("synthesis/*.md")]
    return sorted(p.relative_to(ROOT).as_posix() for p in files if p.name != "README.md")


def main() -> int:
    if len(sys.argv) != 3 or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", sys.argv[2]):
        print(__doc__)
        return 2
    files = eligible()
    seed = f"{sys.argv[1].strip().lower()}|{sys.argv[2]}"
    n = int(hashlib.sha256(seed.encode()).hexdigest(), 16)
    print(files[n % len(files)])
    print(f"(1 of {len(files)} files; seed {seed!r})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())

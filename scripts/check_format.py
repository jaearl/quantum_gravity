"""Check that library entries and survey cells follow the project's formats, and that nothing
rests on a note or source check labelled "machine-checked, not reviewed" (scripts/spot_check.py).

Run from the repository root:  python scripts/check_format.py
Exits 1 and lists every problem if any file is malformed. Standard library only.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

KINDS = {"theorem", "established-calculation", "observational-bound", "measurement", "widely-held-expectation"}
STATUSES = {"speculative", "reviewed", "replicated", "machine-checked"}
VERDICTS = {"reproduces", "partial", "consistent", "contested", "in-tension", "not-addressed"}

CONSTRAINT_SECTIONS = [
    "Statement",
    "Why it constrains quantum gravity",
    "Sources",
    "Assumptions and scope",
    "How a theory is tested against it",
    "Caveats",
]
SURVEY_SECTIONS = ["Basis", "Sources", "Special cases and limits", "Disputes"]

CONSTRAINT_WORDS = 600
SURVEY_WORDS = 500


def field(text: str, name: str) -> str | None:
    """Value of a '- name: value' line, without any trailing '(comment)'."""
    m = re.search(rf"^- {re.escape(name)}:[ \t]*(.*)$", text, re.MULTILINE)
    if not m:
        return None
    return re.sub(r"\s*\(.*\)\s*$", "", m.group(1)).strip()


def sections(text: str) -> dict[str, str]:
    """Map each '## Heading' to its body."""
    out: dict[str, str] = {}
    parts = re.split(r"^## +(.+?)\s*$", text, flags=re.MULTILINE)
    for i in range(1, len(parts) - 1, 2):
        out[parts[i].strip()] = parts[i + 1]
    return out


def words_outside_sources(text: str, secs: dict[str, str]) -> int:
    """Word count of the file, not counting the Sources section (reference lists run long)."""
    body = text.replace(secs.get("Sources", ""), "", 1) if secs.get("Sources") else text
    # calculations, display equations and diagrams are not prose
    body = re.sub(r"^```(?:check|math|mermaid)[ \t]*\n.*?^```", "", body, flags=re.M | re.S)
    body = re.sub(r"^\$\$.*?\$\$[ \t]*$", "", body, flags=re.M | re.S)
    return len(re.findall(r"\S+", body))


def check_common(path: Path, text: str, wanted: list[str], limit: int) -> list[str]:
    problems = []
    if not text.lstrip().startswith("# "):
        problems.append("must start with a '# Title' line")
    secs = sections(text)
    for name in wanted:
        if name not in secs:
            problems.append(f"missing section '## {name}'")
        elif not secs[name].strip():
            problems.append(f"section '## {name}' is empty")
    count = words_outside_sources(text, secs)
    if count > limit:
        problems.append(f"{count} words outside Sources; the limit is {limit}")
    return problems


def check_constraint(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    problems = check_common(path, text, CONSTRAINT_SECTIONS, CONSTRAINT_WORDS)
    ident = field(text, "id")
    if ident is None:
        problems.append("missing '- id:' line")
    elif ident != path.stem:
        problems.append(f"id '{ident}' must match the file name '{path.stem}'")
    kind = field(text, "kind")
    if kind not in KINDS:
        problems.append(f"kind '{kind}' must be one of: {', '.join(sorted(KINDS))}")
    status = field(text, "status")
    if status not in STATUSES:
        problems.append(f"status '{status}' must be one of: {', '.join(sorted(STATUSES))}")
    return problems


def check_survey(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    problems = check_common(path, text, SURVEY_SECTIONS, SURVEY_WORDS)
    verdict = field(text, "verdict")
    if verdict not in VERDICTS:
        problems.append(f"verdict '{verdict}' must be one of: {', '.join(sorted(VERDICTS))}")
    entry = ROOT / "constraints" / f"{path.stem}.md"
    if not entry.exists():
        problems.append(f"no library entry constraints/{path.stem}.md for this cell")
    return problems


NOT_REVIEWED = "machine-checked, not reviewed"
CONCLUSIONS = ["constraints", "survey", "synthesis", "proposals", "problems", "qg"]


def check_unreviewed() -> list[str]:
    """Bad '- review:' lines, and files that name an unreviewed note or source check."""
    problems = []
    unreviewed = set()
    for path in sorted(p for d in ("notes", "checks") for p in (ROOT / "sources" / d).glob("*.md")):
        rel = path.relative_to(ROOT).as_posix()
        value = field(path.read_text(encoding="utf-8"), "review")
        if value == NOT_REVIEWED:
            unreviewed.add(rel)
        elif value is not None:
            problems.append(f"{rel}: review '{value}' must be '{NOT_REVIEWED}', or the line must go")
    for path in sorted(p for d in CONCLUSIONS for p in (ROOT / d).rglob("*.md")):
        text = path.read_text(encoding="utf-8")
        for rel in sorted(unreviewed):
            if rel.split("/", 1)[1] in text:
                problems.append(f"{path.relative_to(ROOT).as_posix()}: names {rel}, which is not reviewed; "
                                "cite the paper, or have that file reviewed first")
    return problems


def main() -> int:
    failures = 0
    checked = 0
    constraints = sorted(p for p in (ROOT / "constraints").glob("*.md") if p.name != "README.md")
    cells = sorted(p for p in (ROOT / "survey").glob("*/*.md") if p.name != "README.md")
    for path, check in [(p, check_constraint) for p in constraints] + [(p, check_survey) for p in cells]:
        checked += 1
        for problem in check(path):
            failures += 1
            print(f"{path.relative_to(ROOT).as_posix()}: {problem}")
    for problem in check_unreviewed():
        failures += 1
        print(problem)
    print(f"checked {checked} file(s), {failures} problem(s)")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())

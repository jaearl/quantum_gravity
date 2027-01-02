"""Decide whether a reading note or source check needs a full review, and label it if it doesn't.

    python scripts/spot_check.py <first submission id> --path <file> --submission <id> --task <id>
                                 --author <username> [--stamp] [--revised]

Only reading notes (sources/notes/) and source checks (sources/checks/) qualify. The file must pass
run_checks.py and check_citations.py, and every quotation of four words or more must be in an arXiv
paper the file names or in a project file. Then:

- one in five is picked for a full review, by a hash of the FIRST submission id on the task, so
  withdrawing and resubmitting cannot change the answer; when several are filed together, pass
  --batch with all their first ids, and at least one in five of them is picked;
- an author whose last picked work had a serious error gets a full review every time, until two
  picked or full reviews in a row come back clean;
- the rest may go in with the line "- review: machine-checked, not reviewed (...)".

--stamp writes that line and adds the row to sources/spot-checks.csv. For a picked file it adds
only the row, with outcome "waiting"; change that to "clean" or "serious" after the review.
--revised says in the label that an earlier version was reviewed and sent back.

Nothing may rest on a file with that label. check_format.py fails a library entry, survey cell,
synthesis, proposal or problem file that names one. Whoever reviews it later deletes the line.
Exit code: 0 may go in, 1 full review, 2 a check failed. Standard library only.
"""
from __future__ import annotations

import argparse
import csv
import datetime
import functools
import hashlib
import math
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import check_format  # noqa: E402
import check_quotes  # noqa: E402

LOG = ROOT / "sources" / "spot-checks.csv"
COLUMNS = ["first_submission", "submission", "task", "author", "path", "picked", "outcome", "date", "quotes_read"]
LABEL = "machine-checked, not reviewed"
ONE_IN = 5
ARXIV_ID = re.compile(r"(?<![\w./])(?:[a-z-]+(?:\.[A-Z]{2})?/\d{7}|\d{4}\.\d{4,5})(?![\w.]*\d)")
CLEAN_NEEDED = 2


def digest(first_submission: int) -> int:
    return int(hashlib.sha256(f"spot-check|{first_submission}".encode()).hexdigest(), 16)


def picked(first_submission: int, batch: list[int] = ()) -> bool:
    """One in five by hash. In a batch, never fewer than one in five: the lowest hashes fill the gap."""
    chosen = {i for i in {first_submission, *batch} if digest(i) % ONE_IN == 0}
    if batch:
        short = math.ceil(len(set(batch)) / ONE_IN) - len(chosen & set(batch))
        rest = sorted((i for i in set(batch) if i not in chosen), key=digest)
        chosen |= set(rest[:max(0, short)])
    return first_submission in chosen


def on_full_review(author: str, rows: list[dict]) -> bool:
    """True if the author's last serious error is not yet followed by CLEAN_NEEDED clean reviews."""
    clean = CLEAN_NEEDED
    for row in rows:
        if row["author"] == author:
            if row["outcome"] == "serious":
                clean = 0
            elif row["outcome"] == "clean":
                clean += 1
    return clean < CLEAN_NEEDED


def load() -> list[dict]:
    if not LOG.exists():
        return []
    with LOG.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def save(rows: list[dict]) -> None:
    with LOG.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, COLUMNS, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def run(script: str, path: str) -> tuple[bool, str]:
    r = subprocess.run([sys.executable, f"scripts/{script}", "--files", path], cwd=ROOT,
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    return r.returncode == 0, (r.stdout + r.stderr).strip()


def checks(path: str) -> list[str]:
    """Problems the scripts find."""
    out = []
    for script in ("run_checks.py", "check_citations.py"):
        ok, text = run(script, path)
        if not ok:
            out.append(f"{script} failed: {text[-600:]}")
    return out + missing_quotations(ROOT / path)


def share(quote: list[str], grams: set) -> float:
    """Fraction of the quotation's word runs that are in the text."""
    n = check_quotes.N if len(quote) >= check_quotes.N + 2 else 2
    mine = check_quotes.grams(quote, n)
    return sum(g in grams for g in mine) / len(mine)


def missing_quotations(path: Path) -> list[str]:
    """Quotations that are in no arXiv paper the file names and in no file of the repository.

    Stricter than check_quotes.py on one point: a quotation counts wherever it stands, not only on a
    line with a source number. Wording a source check suggests is not a quotation: lines and sections
    that say "suggest" are skipped.
    """
    text = path.read_text(encoding="utf-8")
    papers = [index(t) for t in map(check_quotes.fetch, sorted(set(ARXIV_ID.findall(text)))) if t]
    header = check_format.field(text, "arxiv")
    if not papers:
        return [f"no TeX for any paper named in {path.name} ({header}): its quotations can't be checked"]
    repo = project_text()
    out, suggesting, table, code = [], False, False, False
    for no, line in enumerate(text.splitlines(), 1):
        if line.startswith("```"):
            code = not code
        if line.startswith("#"):
            suggesting = "uggest" in line
        table = line.startswith("|") and (table or "uggest" in line)          # a table with a "Suggested" column
        if code or suggesting or table or "uggest" in line or line.startswith(("#", "1. ")) and "arXiv:" in line:
            continue
        marks = [m.start() for m in check_quotes.QMARK.finditer(line)]
        for a, b in zip(marks[::2], marks[1::2]):
            for part in re.split(r"\.\.\.|…", line[a + 1:b]):
                quote = check_quotes.quote_words(part)
                if len(quote) >= 4 and max(share(quote, g) for g in [*papers, repo]) < 0.5:
                    out.append(f'line {no}: quotation found in no paper named here and no project file: "{part.strip()[:120]}"')
    return out


@functools.lru_cache(maxsize=1)
def project_text() -> frozenset:
    out: set = set()
    for f in subprocess.run(["git", "ls-files", "*.md"], cwd=ROOT, capture_output=True, text=True,
                            encoding="utf-8").stdout.splitlines():
        if not f.startswith(("sources/", "map/", "project/")) and (ROOT / f).exists():
            out |= runs(check_quotes.words((ROOT / f).read_text(encoding="utf-8")))
    return frozenset(out)


def runs(w: list[str]) -> set:
    return set(check_quotes.grams(w, 2)) | set(check_quotes.grams(w, check_quotes.N))


def index(tex: str) -> set:
    """Word pairs and word runs of a paper's text, as check_quotes.py compares them."""
    return runs(check_quotes.tex_to_words(tex))


def stamp(text: str, line: str) -> str:
    """Put the label after the last '- key: value' line under the title."""
    lines = re.sub(r"^- review:.*\n", "", text, flags=re.M).split("\n")
    at = 1
    for i, row in enumerate(lines):
        if row.startswith("## "):
            break
        if re.match(r"- [a-z]+:", row):
            at = i + 1
    if at == 1:
        lines[1:1] = ["", line]
    else:
        lines.insert(at, line)
    return "\n".join(lines)


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    ap.add_argument("first", type=int, help="id of the first submission on the task")
    ap.add_argument("--path", required=True)
    ap.add_argument("--submission", type=int, required=True)
    ap.add_argument("--task", type=int, required=True)
    ap.add_argument("--author", required=True)
    ap.add_argument("--batch", type=int, nargs="*", default=[],
                    help="first submission ids of everything filed together, this one included")
    ap.add_argument("--quotes-read", metavar="WHERE",
                    help="you looked up every quotation the script could not find; say where each one is")
    ap.add_argument("--stamp", action="store_true")
    ap.add_argument("--revised", action="store_true")
    a = ap.parse_args(argv)

    if not a.path.startswith(("sources/notes/", "sources/checks/")):
        print("full review: only reading notes and source checks can skip it")
        return 1
    problems = checks(a.path)
    if problems and a.quotes_read and all("quotation found in no paper" in p for p in problems):
        print("\n".join(["looked up by hand:"] + problems))
        problems = []
    if problems:
        print("\n".join(["a check failed, so it can't go in:"] + problems))
        return 2
    rows = load()
    full = picked(a.first, a.batch)
    reason = "picked (one in five)" if full else ""
    if not full and on_full_review(a.author, rows):
        full, reason = True, f"{a.author}'s last serious error is not yet followed by {CLEAN_NEEDED} clean reviews"
    print(f"{a.path}: " + (f"full review, {reason}" if full else "may go in, labelled not reviewed"))
    if a.stamp:
        today = datetime.datetime.now(datetime.timezone.utc).date().isoformat()
        if not full:
            extra = "; an earlier version was reviewed and sent back, this revision was not" if a.revised else ""
            target = ROOT / a.path
            line = f"- review: {LABEL} (submission {a.submission}, by {a.author}, {today}{extra})"
            target.write_bytes(stamp(target.read_text(encoding="utf-8"), line).encode("utf-8"))
        rows = [r for r in rows if r["first_submission"] != str(a.first)]
        rows.append(dict(zip(COLUMNS, [a.first, a.submission, a.task, a.author, a.path,
                                       "yes" if full else "no", "waiting" if full else "", today, a.quotes_read or ""])))
        save(rows)
    return 1 if full else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

"""File a content-only submission: write it to its path, run every check, and commit it.

Volunteers who cannot push a branch put the whole file in their submission's content. A coordinator
saves that content to a text file and runs:

    python scripts/file_submission.py <content.txt> [--path <repo path>] [--note "<review note>"]
                                      [--commit "<message>"] [--push]

What it does:
1. Finds the file in the content. A fenced block (```` ```markdown ```` or four backticks) is taken as
   the file; otherwise the whole content is. The path comes from --path, or from a line
   "File: `<path>`" in the content.
2. Optionally appends a numbered item under "## Review notes (coordinator, on filing)", creating
   the section before "## Sources" if it is missing.
3. Writes the file with LF line endings and runs the project checks on it: run_checks.py,
   check_format.py, check_citations.py, and build_map.py --contradictions. It prints the word count
   outside Sources, code blocks and display equations, for files with a word limit.
4. With --commit, commits the file and the rebuilt map; with --push, pulls with rebase and pushes.

It stops at the first failing check and leaves the file in place to fix. Standard library only.
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FENCE = re.compile(r"^(`{3,}|~{3,})[ \t]*(?:markdown|md)?[ \t]*\n(.*?)^\1[ \t]*$", re.MULTILINE | re.DOTALL)
PATH_LINE = re.compile(r"File:\s*`([^`]+)`")
REVIEW_HEAD = "## Review notes (coordinator, on filing)"


def extract(content: str) -> tuple[str, str | None]:
    """(file text, path named in the content or None)."""
    content = content.replace("\r\n", "\n")
    path = PATH_LINE.search(content)
    blocks = [m.group(2) for m in FENCE.finditer(content)]
    # the longest fenced block is the file; check blocks inside it are shorter
    body = max(blocks, key=len) if blocks else content
    if not body.endswith("\n"):
        body += "\n"
    return body, path.group(1) if path else None


def add_review_note(text: str, note: str) -> str:
    if REVIEW_HEAD in text:
        head, rest = text.split(REVIEW_HEAD, 1)
        nums = [int(n) for n in re.findall(r"^(\d+)\. ", rest.split("\n## ", 1)[0], re.MULTILINE)]
        item = f"{(max(nums) if nums else 0) + 1}. {note}\n"
        section, _, after = rest.partition("\n## ")
        section = section.rstrip("\n") + "\n" + item
        return head + REVIEW_HEAD + section + ("\n## " + after if after else "")
    block = f"{REVIEW_HEAD}\n\n1. {note}\n\n"
    if "\n## Sources" in text:
        i = text.index("\n## Sources") + 1
        return text[:i] + block + text[i:]
    return text.rstrip("\n") + "\n\n" + block


def words(text: str) -> int:
    text = text.split("\n## Sources", 1)[0]
    text = re.sub(r"^```.*?^```", "", text, flags=re.MULTILINE | re.DOTALL)
    text = re.sub(r"\$\$.*?\$\$", "", text, flags=re.DOTALL)
    return len(text.split())


def run(cmd: list[str]) -> bool:
    print("$", " ".join(cmd))
    r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace")
    out = (r.stdout + r.stderr).strip().splitlines()
    for line in out[-4:]:
        print("   ", line)
    return r.returncode == 0


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    ap.add_argument("content")
    ap.add_argument("--path")
    ap.add_argument("--note", help="review note to append under the coordinator's section")
    ap.add_argument("--commit", help="commit message (the attribution line is the caller's to add)")
    ap.add_argument("--push", action="store_true")
    a = ap.parse_args(argv)

    body, named = extract(Path(a.content).read_text(encoding="utf-8"))
    path = a.path or named
    if not path:
        print("no path: pass --path or put a line File: `<path>` in the content")
        return 2
    if a.note:
        body = add_review_note(body, a.note)
    target = ROOT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(body.encode("utf-8"))
    print(f"wrote {path}: {words(body)} words outside Sources, code and display equations")

    py = sys.executable
    for cmd in ([py, "scripts/run_checks.py", "--files", path],
                [py, "scripts/check_format.py", "--files", path],
                [py, "scripts/check_citations.py", "--files", path],
                [py, "scripts/build_map.py", "--contradictions"]):
        if not run(cmd):
            print("a check failed: fix the file and run again")
            return 1
    if a.commit:
        if not (run(["git", "add", path, "map/"]) and run(["git", "commit", "-q", "-m", a.commit])):
            return 1
        if a.push and not (run(["git", "pull", "-q", "--rebase", "origin", "main"])
                           and run(["git", "push", "-q", "origin", "HEAD:main"])):
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

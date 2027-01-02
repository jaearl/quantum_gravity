"""Check every arXiv citation against arXiv itself.

For each line of a Sources section that cites an arXiv id, this checks that:
  - the paper exists on arXiv;
  - a title given in quotes matches the arXiv title;
  - the first author named is among the paper's authors.
These are errors and make the check fail. A cited year far from the arXiv year is a warning only,
since journal years often differ from preprint years.

Paper details are cached in sources/arxiv-metadata.json, so a run asks arXiv only about new ids.

    python scripts/check_citations.py                 # every file
    python scripts/check_citations.py --files a.md b.md
    python scripts/check_citations.py --update-cache  # also write new arXiv details to the cache
"""
from __future__ import annotations

import argparse
import difflib
import json
import re
import sys
import time
import unicodedata
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / "sources" / "arxiv-metadata.json"
ARXIV = re.compile(r"arXiv:\s*([a-z-]+(?:\.[A-Z]{2})?/\d{7}|\d{4}\.\d{4,5})", re.IGNORECASE)
QUOTED = re.compile(r"[\"“]([^\"”]{8,})[\"”]")
YEAR = re.compile(r"\b(19[5-9]\d|20[0-3]\d)\b")
ATOM = "{http://www.w3.org/2005/Atom}"
# Words that start a collaboration or group name rather than a surname.
GROUPS = {"ligo", "virgo", "kagra", "planck", "fermi", "lhaaso", "hess", "magic", "veritas", "icecube", "event",
          "the", "atlas", "cms", "bicep", "bicep2", "keck", "act", "spt", "desi", "particle", "eot-wash", "microscope",
          "collaboration", "lisa", "nanograv", "hawc", "integral", "gbm", "pdg"}


FOLD = str.maketrans({"ø": "o", "Ø": "O", "ł": "l", "Ł": "L", "æ": "ae", "đ": "d", "ß": "ss"})
# Words that open a source line without naming an author ("Same authors 2025", "Review of ...").
NOT_NAMES = {"repository", "same", "review", "see", "searched", "also", "ibid", "anonymous", "various"}


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s.translate(FOLD))
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"\$[^$]*\$", " ", s)          # LaTeX in arXiv titles
    return re.sub(r"[^a-z0-9]+", "", s.lower())


def source_files() -> list[Path]:
    pats = ["constraints/*.md", "survey/*/*.md", "proposals/*/proposal.md", "proposals/*/attacks/*.md", "proposals/*/development/*.md", "problems/*/partial/*.md",
            "synthesis/*.md", "replications/**/*.md", "sources/notes/*.md", "sources/checks/*.md"]
    out = []
    for p in pats:
        out += [f for f in sorted(ROOT.glob(p)) if f.name != "README.md"]
    return out


def sources_section(text: str) -> str:
    m = re.search(r"^## Sources\s*$(.*?)(?=^## |\Z)", text, re.M | re.S)
    return m.group(1) if m else ""


def citations(path: Path) -> list[tuple[int, str, str]]:
    """(line number, arXiv id, line) for each cited id."""
    text = path.read_text(encoding="utf-8")
    sec = sources_section(text)
    if not sec:
        return []
    start = text[: text.index(sec)].count("\n") + 1
    out = []
    for i, line in enumerate(sec.split("\n")):
        for ident in ARXIV.findall(line):
            out.append((start + i, ident.lower() if "/" in ident else ident, line))
    return out


def fetch(ids: list[str]) -> dict[str, dict]:
    got: dict[str, dict] = {}
    asked: list[str] = []  # ids in batches arXiv answered; only these can be called missing
    for k in range(0, len(ids), 100):
        batch = ids[k:k + 100]
        url = "https://export.arxiv.org/api/query?max_results=%d&id_list=%s" % (len(batch), ",".join(batch))
        req = urllib.request.Request(url, headers={"User-Agent": "quantum-gravity-citation-check/1.0"})
        for attempt in range(3):
            try:
                with urllib.request.urlopen(req, timeout=60) as r:
                    root = ET.fromstring(r.read())
                break
            except Exception as e:  # network trouble: retry, then give up on this batch
                if attempt == 2:
                    print(f"warning: arXiv did not answer for {len(batch)} ids ({e})", file=sys.stderr)
                    root = None
                time.sleep(5)
        if root is None:
            continue
        if not root.findall(ATOM + "entry"):  # an empty answer is arXiv struggling, not proof of absence
            print(f"warning: arXiv returned nothing for {len(batch)} ids; not calling them missing", file=sys.stderr)
            continue
        asked += batch
        for entry in root.findall(ATOM + "entry"):
            eid = entry.findtext(ATOM + "id", "")
            m = re.search(r"abs/(.+?)(v\d+)?$", eid)
            title = " ".join((entry.findtext(ATOM + "title") or "").split())
            if not m or title == "Error":
                continue
            ident = m.group(1)
            authors = [" ".join((a.findtext(ATOM + "name") or "").split()) for a in entry.findall(ATOM + "author")]
            got[ident] = {"title": title, "authors": authors, "published": (entry.findtext(ATOM + "published") or "")[:10]}
        time.sleep(3)  # arXiv asks for a pause between calls
    for ident in asked:
        got.setdefault(ident, {"missing": True})
    return got


def first_surname(label: str) -> str | None:
    label = re.sub(r"^\s*(?:[-*]|\d+\.)\s*", "", label)
    label = label.split('"')[0].split("“")[0]
    label = re.sub(r"^\s*(?:[A-Z]\.[\s-]*)+", "", label)  # initials: "J. Lewandowski", "J.-P. Luminet"
    m = re.match(r"\s*([^\s,&(]+(?:\s+(?:de|van|der|von|di|da|del|dos|la|le|'t)\s*[^\s,&(]+)*)", label, re.I)
    if not m:
        return None
    name = re.split(r"[–—-]", m.group(1).strip(" .,:;*"))[0]
    if not name or norm(name) in GROUPS or norm(name) in NOT_NAMES or not name[0].isalpha() or YEAR.match(name):
        return None
    return name


def author_matches(surname: str, authors: list[str]) -> bool:
    # "Görlich" may be written "Goerlich" or "Gorlich" on arXiv: compare with umlaut spellings folded too.
    fold = lambda x: x.replace("oe", "o").replace("ue", "u").replace("ae", "a")
    s = norm(surname)
    for a in authors:
        if s and (s in norm(a) or fold(s) in fold(norm(a))):
            return True
    return False


def check(files: list[Path], cache: dict, update: bool) -> tuple[list[str], list[str]]:
    cites = [(f, *c) for f in files for c in citations(f)]
    # an id cached as missing is asked about again: arXiv sometimes answers a busy request with nothing
    need = sorted({c[2] for c in cites if c[2] not in cache or cache[c[2]].get("missing")})
    if need:
        print(f"Asking arXiv about {len(need)} ids not in the cache...", file=sys.stderr)
        new = fetch(need)
        cache.update(new)
        if update:
            real = {k: v for k, v in sorted(cache.items()) if not v.get("missing")}  # never cache "missing"
            CACHE.write_text(json.dumps(real, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    errors, warnings = [], []
    for path, lineno, ident, line in cites:
        where = f"{path.relative_to(ROOT).as_posix()}:{lineno}"
        meta = cache.get(ident)
        if not meta:
            warnings.append(f"{where}: arXiv:{ident} could not be checked (arXiv did not answer)")
            continue
        if meta.get("missing"):
            errors.append(f"{where}: arXiv:{ident} does not exist on arXiv")
            continue
        if len(ARXIV.findall(line)) > 1:
            continue  # several papers on one line: can't tell which title or author goes with which
        if not re.match(r"\s*(?:\d+\.|[-*])\s", line):
            continue  # prose that mentions a paper, not a source entry
        label = line.split("arXiv")[0]
        q = QUOTED.search(label)
        if q:
            a, b = norm(q.group(1)), norm(meta["title"])
            if a and b and a not in b and b not in a and difflib.SequenceMatcher(None, a, b).ratio() < 0.75:
                errors.append(f"{where}: arXiv:{ident} title is \"{meta['title']}\", cited as \"{q.group(1)}\"")
        surname = first_surname(label)
        if surname and meta["authors"] and len(meta["authors"]) < 50 and not author_matches(surname, meta["authors"]):
            errors.append(f"{where}: arXiv:{ident} is by {', '.join(meta['authors'][:4])}"
                          f"{' et al.' if len(meta['authors']) > 4 else ''}; cited as by {surname}")
        y = YEAR.search(label)
        if y and meta.get("published"):
            cited, pub = int(y.group(1)), int(meta["published"][:4])
            if not (pub - 1 <= cited <= pub + 3):
                warnings.append(f"{where}: arXiv:{ident} first appeared in {pub}; cited as {cited}")
    return errors, warnings


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--files", nargs="*", help="check only these files")
    ap.add_argument("--update-cache", action="store_true", help="write new arXiv details to the cache")
    ap.add_argument("--warn-only", action="store_true", help="report errors but exit 0")
    args = ap.parse_args()
    cache = json.loads(CACHE.read_text(encoding="utf-8")) if CACHE.exists() else {}
    if args.files is not None:
        files = [ROOT / f for f in args.files if f.endswith(".md") and (ROOT / f).exists()]
        files = [f for f in files if f in set(source_files())]
    else:
        files = source_files()
    errors, warnings = check(files, cache, args.update_cache)
    for w in warnings:
        print("warning: " + w)
    for e in errors:
        print("error: " + e)
    n = sum(len(citations(f)) for f in files)
    print(f"{n} arXiv citations in {len(files)} files: {len(errors)} errors, {len(warnings)} warnings.")
    return 0 if args.warn_only or not errors else 1


if __name__ == "__main__":
    sys.exit(main())

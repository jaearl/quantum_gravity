"""Check that quoted passages are really in the arXiv papers they are attributed to.

A quotation is text in double quotes ("..." or “...”), at least four words long, on a line that
cites a source by number ([2], [2, Sec. 3], [2–4]). The number is looked up in the file's Sources
list, and if that source has an arXiv id, the paper's TeX source is downloaded and searched.

    python scripts/check_quotes.py --files survey/causal-sets/gr-limit.md
    python scripts/check_quotes.py --files a.md b.md --strict     # exit 1 if any quotation is missing
    python scripts/check_quotes.py --paper 0908.0333 --files check.md   # every quotation, from one paper

--paper is for source checks and reviews saved to a scratch file: every quotation of four words or
more is looked up in that one paper, whether or not the line cites it. Quotations of the project's
own files will then show as MISSING; read those against the file instead.

Each quotation is reported as
    found    almost every run of its words is in the paper's text;
    partial  most are (usually math written differently in TeX, or an ellipsis);
    MISSING  few are: the paper does not say it in those words, or it is quoted from another source;
    ELSEWHERE  the words are in the paper, but not in any section the line cites: check its context;
    no-text  the source has no arXiv id, or arXiv has no TeX for it (a PDF-only submission).
Found and partial quotations are labelled with the section where most of their words occur
("Sec. 2.4 (title)", numbered from the TeX's section commands, which may differ from the PDF's numbering).
Compare it with the section the file cites: a quotation can be in the paper but about another case.
Math is dropped on both sides before comparing, so a quotation that is mostly formula can come out
partial while correct; read it. A MISSING quotation is worth opening the paper for.

Downloaded TeX is cached in .quote-cache/ (not committed). Standard library only.
"""
from __future__ import annotations

import argparse
import gzip
import io
import re
import sys
import tarfile
import time
import unicodedata
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / ".quote-cache"
CACHE_MARK = "%% assembled-v3\n"
ARXIV = re.compile(r"arXiv:\s*([a-z-]+(?:\.[A-Z]{2})?/\d{7}|\d{4}\.\d{4,5})", re.IGNORECASE)
QMARK = re.compile(r"[\"“”]")
REPO = re.compile(r"`[^`]+\.(md|py|lean|json)`[^\"“”\[]{0,60}$")
MARK = re.compile(r"\[(\d+(?:\s*[,–-]\s*\d+)*)(?:[,;][^\]]*)?\]")
SOURCE_LINE = re.compile(r"^\s*(?:-\s*)?\[?(\d+)[.\]]\s")
N = 4                                           # word n-grams compared


def words(text: str) -> list[str]:
    text = unicodedata.normalize("NFKD", text)
    text = "".join(c for c in text if not unicodedata.combining(c)).lower()
    return re.findall(r"[a-z]+|\d+", text)


def tex_to_words(tex: str) -> list[str]:
    tex = re.sub(r"(?m)(?<!\\)%.*$", " ", tex)                           # comments
    tex = re.sub(r"\\begin\{(equation|eqnarray|align|gather|multline)\*?\}.*?\\end\{\1\*?\}", " ", tex, flags=re.S)
    tex = re.sub(r"\\(bea|be|beq|ba)\b.*?\\(eea|ee|eeq|ea)\b", " ", tex, flags=re.S)      # common equation macros
    tex = tex.replace(r"\$", " ")
    # Math, one paragraph at a time and at most 400 characters, so that one stray $ (in a macro
    # definition, say) cannot flip text and math for the rest of the paper.
    tex = "\n\n".join(
        re.sub(r"\$\$.{0,400}?\$\$|\\\[.{0,400}?\\\]|\$[^$]{0,400}\$|\\\(.{0,400}?\\\)", " ", par, flags=re.S)
        for par in re.split(r"\n\s*\n", tex))
    tex = re.sub(r"\\(cite[a-z]*|ref|eqref|label|bibitem|url|href)\*?(\[[^\]]*\])?\{[^}]*\}", " ", tex)
    tex = re.sub(r"\\[a-zA-Z@]+\*?", " ", tex)                           # commands, keep their arguments
    tex = tex.replace("~", " ").replace("``", " ").replace("''", " ")
    return words(tex)


def quote_words(q: str) -> list[str]:
    q = re.sub(r"\$[^$]*\$", " ", q)
    q = re.sub(r"[^\sA-Za-z0-9\u00C0-\u024F'’\-.,;:()!?]+", " ", q)     # unicode math symbols out
    return words(q)


def fetch(ident: str) -> str | None:
    """the paper's TeX as one string, or None"""
    CACHE.mkdir(exist_ok=True)
    f = CACHE / (ident.replace("/", "_") + ".txt")
    if f.exists():
        t = f.read_text(encoding="utf-8")
        if t.startswith(CACHE_MARK):                                     # older caches joined files unordered
            return t[len(CACHE_MARK):] or None
    req = urllib.request.Request(f"https://arxiv.org/e-print/{ident}", headers={"User-Agent": "quote-check/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            data = r.read()
    except Exception as exc:                                             # network or 404
        print(f"  (could not fetch {ident}: {exc})", file=sys.stderr)
        return None
    time.sleep(1)                                                        # be polite to arXiv
    if data[:2] == b"\x1f\x8b":
        try:
            data = gzip.decompress(data)
        except OSError:
            pass
    texts = []
    try:
        with tarfile.open(fileobj=io.BytesIO(data)) as tar:              # read members, never extract
            for m in tar.getmembers():
                if m.isfile() and m.name.lower().endswith((".tex", ".ltx")) and m.size < 5_000_000:
                    texts.append((m.name, tar.extractfile(m).read().decode("latin-1")))
    except tarfile.TarError:
        if data[:4] != b"%PDF":
            texts.append(("main.tex", data.decode("latin-1")))
    t = assemble(texts)
    f.write_text(CACHE_MARK + t, encoding="utf-8")
    return t or None


def assemble(files: list[tuple[str, str]]) -> str:
    """one TeX text in reading order: the main file with its \\input and \\include files put in place
    (archive order alone puts a split paper's sections before its preamble or after its bibliography)"""
    by_name = {}
    for name, text in files:
        stem = name.rsplit(".", 1)[0]
        by_name[stem] = by_name[stem.split("/")[-1]] = text
    main = next((n for n, t in files if "\\begin{document}" in t), None)
    if main is None:
        return "\n".join(t for _, t in files)
    used = set()

    def inline(text: str, depth: int) -> str:
        def put(m):
            key = (m.group(2) or m.group(3)).strip().removesuffix(".tex").removeprefix("./")
            if depth > 5 or key in used or key not in by_name:
                return m.group(0)
            used.add(key)
            return "\n" + inline(by_name[key], depth + 1) + "\n"
        # both \input{name} and the brace-less \input name.tex
        return re.sub(r"(?<!%)\\(input|include)(?:\s*\{([^}]*)\}|\s+([\w./-]+))", put, text)

    body = inline(dict(files)[main], 0)
    # never drop text: files the main file did not pull in go at the end
    rest = [t for n, t in files if n != main and n.rsplit(".", 1)[0] not in used
            and n.rsplit(".", 1)[0].split("/")[-1] not in used]
    return "\n".join([body] + rest)


def sources(lines: list[str]) -> dict[int, str]:
    """source number -> arXiv id, from the Sources section"""
    out, inside = {}, False
    for line in lines:
        if line.startswith("#"):
            inside = "source" in line.lower()
            continue
        if inside:
            m, a = SOURCE_LINE.match(line), ARXIV.search(line)
            if m and a:
                ident = a.group(1)
                out[int(m.group(1))] = ident.lower() if "/" in ident else ident
    return out


def numbers(mark: str) -> set[int]:
    out = set()
    for part in re.split(r"\s*,\s*", mark):
        r = re.split(r"\s*[–-]\s*", part)
        if len(r) == 2 and r[0].isdigit() and r[1].isdigit():
            out.update(range(int(r[0]), int(r[1]) + 1))
        elif part.strip().isdigit():
            out.add(int(part))
    return out


def grams(w: list[str], n: int) -> set[tuple]:
    return {tuple(w[i:i + n]) for i in range(len(w) - n + 1)}


SECTION = re.compile(r"\\(section|subsection|subsubsection|appendix)\*?(?:\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\})?")


def expand_section_macros(t: str) -> str:
    """\\sect{Title} -> \\section{Title} when the paper defines \\sect as a wrapper round \\section{#1}
    (1207.3123 does); without this those sections are missed and the rest are misnumbered"""
    for name, kind in re.findall(r"\\(?:re)?newcommand\*?\{?\\(\w+)\}?\[1\]\{[^\n]*?\\((?:sub){0,2}section)\*?\{#1\}", t):
        if name != kind:
            t = re.sub(r"\\" + name + r"(?=\{)", lambda _: "\\" + kind, t)
    return t


def index(t: str):
    """word runs of the whole paper, and of each section, labelled like 'Sec. 2.4 (title)'"""
    def runs(text):
        # two readings: math dropped, and math kept as words (so "flows to z=1" matches "$z=1$")
        kept = words(re.sub(r"\\[a-zA-Z@]+\*?", " ", re.sub(r"(?m)(?<!\\)%.*$", " ", text)))
        return set().union(*(grams(w, n) for w in (tex_to_words(text), kept) for n in (2, N)))
    body = expand_section_macros(t).split("\\begin{document}", 1)[-1]
    body = re.sub(r"(?m)(?<!\\)%.*$", " ", body)     # a commented-out \section must not shift the numbering
    cuts = list(SECTION.finditer(body))
    starred = lambda m: re.match(r"\\[a-z]+\*", m.group(0)) is not None
    numbered = any(m.group(1) == "section" and not starred(m) for m in cuts)   # else a letter: count them all
    secs, num, appendix = [("front matter", runs(body[:cuts[0].start()] if cuts else body))], [0, 0, 0], False
    for i, m in enumerate(cuts):
        kind, title = m.group(1), (m.group(2) or "").strip()
        if kind == "appendix":
            appendix, num = True, [0, 0, 0]
            continue
        level = ("section", "subsection", "subsubsection").index(kind)
        if numbered and starred(m):                  # \section*{Notation} has no number and must not shift the others
            label = "unnumbered"
        else:
            num[level] += 1
            num[level + 1:] = [0] * (2 - level)
            first = chr(64 + num[0]) if appendix else str(num[0])
            label = ".".join([first] + [str(x) for x in num[1:level + 1]])
        end = cuts[i + 1].start() if i + 1 < len(cuts) else len(body)
        title = re.sub(r"\\[a-zA-Z@]+\*?|[{}$]", "", title)[:40]
        secs.append((f"{'App.' if appendix else 'Sec.'} {label} ({title})", runs(body[m.end():end])))
    return runs(t), secs


ROMAN = {"i": 1, "ii": 2, "iii": 3, "iv": 4, "v": 5, "vi": 6, "vii": 7, "viii": 8, "ix": 9, "x": 10,
         "xi": 11, "xii": 12}
CITED_SEC = re.compile(r"(?:Secs?|Sections?|§)\.?\s*((?:[0-9]+|[IVX]+|[A-Z])(?:[.–-][0-9A-Za-z.]+)?(?:\s*(?:,|and|–)\s*(?:[0-9]+|[IVX]+|[A-Z])(?:\.[0-9A-Za-z.]+)?)*)")


def norm(label: str) -> str:
    """a section label as dotted numbers: '2.4' -> '2.4', 'IV.A' -> '4.1', 'B.1' -> 'B.1'"""
    parts = [x for x in re.split(r"[.]", label.strip()) if x]
    out = []
    for i, x in enumerate(parts):
        if x.isupper() and x.lower() in ROMAN and i == 0:
            out.append(str(ROMAN[x.lower()]))
        elif len(x) == 1 and x.isalpha() and i > 0:
            out.append(str(ord(x.upper()) - 64))
        else:
            out.append(x)
    return ".".join(out)


def elsewhere(status: str, line: str, paper, qg) -> str:
    """'ELSEWHERE' when the line names sections of the paper and the quotation is in none of them"""
    cited = set()
    for m in MARK.finditer(line):
        for c in CITED_SEC.finditer(m.group(0)):
            for part in re.split(r"\s*(?:,|and)\s*", c.group(1)):
                ends = [norm(e) for e in re.split(r"\s*[–-]\s*", part) if e]
                if len(ends) == 2 and ends[0].isdigit() and ends[1].isdigit():
                    cited |= {str(k) for k in range(int(ends[0]), int(ends[1]) + 1)}
                else:
                    cited |= set(ends)
    if not cited:
        return status
    for label, g in paper[1]:
        m = re.match(r"(?:Sec|App)\. ([0-9A-Z.]+)", label)
        here = m.group(1) if m else ""
        near = label == "front matter" or any(here == c or here.startswith(c + ".") or c.startswith(here + ".") for c in cited)
        if near and sum(x in g for x in qg) >= 0.5 * len(qg):
            return status
    return "ELSEWHERE"


def check_file(path: Path, papers: dict, paper: str | None = None) -> list[tuple]:
    lines = path.read_text(encoding="utf-8").splitlines()
    src = sources(lines)
    rows = []
    for no, line in enumerate(lines, 1):
        if line.startswith("#") or SOURCE_LINE.match(line) and ARXIV.search(line):
            continue
        cited = set()
        for m in MARK.finditer(line):
            cited |= numbers(m.group(1))
        ids = [paper] if paper else sorted({src[c] for c in cited if c in src})
        marks = [m.start() for m in QMARK.finditer(line)]
        for a, b in zip(marks[::2], marks[1::2]):                      # pair quote marks in order
            q = line[a + 1:b]
            if REPO.search(line[:a]):                                    # quoting a file of the repository
                continue
            qw = quote_words(q)
            if len(qw) < 4:
                continue
            if not ids:
                if cited:
                    rows.append((no, "no-text", "", q))
                continue
            best, where = -1.0, ""
            for ident in ids:
                if ident not in papers:
                    t = fetch(ident)
                    papers[ident] = index(t) if t else None
                if papers[ident] is None:
                    continue
                n = N if len(qw) >= N + 2 else 2
                qg = grams(qw, n)
                frac = sum(x in papers[ident][0] for x in qg) / len(qg)
                if frac > best:
                    # the section where most of the quotation's word runs occur
                    sec = max(papers[ident][1], key=lambda x: sum(g in x[1] for g in qg))[0]
                    best, where = frac, f"{ident} {sec}"
            status = "no-text" if best < 0 else "found" if best >= 0.9 else "partial" if best >= 0.5 else "MISSING"
            if status in ("found", "partial") and len(ids) == 1:
                status = elsewhere(status, line, papers[ids[0]], qg) if papers[ids[0]] else status
            if status == "MISSING":
                where = where.split(" ")[0]
            rows.append((no, status, where or ",".join(ids), q))
    return rows


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--files", nargs="+", required=True)
    ap.add_argument("--paper", help="arXiv id: check every quotation against this paper")
    ap.add_argument("--strict", action="store_true", help="exit 1 if any quotation is MISSING")
    args = ap.parse_args(argv)
    papers: dict = {}
    missing = 0
    for f in args.files:
        p = Path(f)
        for no, status, ident, q in check_file(p, papers, args.paper):
            short = q if len(q) < 90 else q[:87] + "..."
            print(f"{f}:{no}  {status:8} {ident:18} \"{short}\"")
            missing += status == "MISSING"
    print(f"{missing} quotation(s) missing from the cited paper's text")
    return 1 if (missing and args.strict) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

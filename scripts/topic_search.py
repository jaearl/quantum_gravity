"""Find what a cited paper says about the citing file's own test, including what the file leaves out.

check_quotes.py checks what a file quotes. This script looks the other way: it searches the cited
paper's TeX for the test the citing file is about (its file name: `bh-entropy`, `gw-speed`, ...) and
lists the paragraphs that discuss it, strongest first, with their section and TeX line. Each is marked
`cited` when the citing file already points at that section, and `NOT CITED` when it does not.
NOT CITED paragraphs are where a source check most often finds what a citer missed: on 6 December
2026 three checks confirmed every quotation and still missed the paper's own passage on the entry's
quantity (Kobakhidze 2007 on the Newton correction, a √3/10 entropy coefficient, a trans-Planckian
paragraph on Hawking radiation).

    python scripts/topic_search.py --file survey/causal-sets/bh-entropy.md            # every arXiv source it cites
    python scripts/topic_search.py --file survey/causal-sets/bh-entropy.md --paper 1702.05470
    python scripts/topic_search.py --paper 0709.0372 --topic newton-quantum-correction
    python scripts/topic_search.py --paper 0709.0372 --topic bh-entropy --terms "Wald" "conical"

--topic defaults to the citing file's name (survey/<approach>/<test>.md, constraints/<test>.md,
proposals/<id>/scorecard/<test>.md). --terms adds words or phrases of your own (case ignored).
--all lists every matching paragraph, not only the strongest twelve per paper.

A hit is a pointer, not a finding: read the paragraph in the TeX before you report it. TeX line
numbers count lines of the paper's TeX as check_quotes.fetch assembles it, main file with its \\input files in place (the
same cache check_quotes.py uses). Section labels follow check_quotes.py: numbered from the TeX's
section commands, which can differ from the PDF's numbering. Standard library only.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_quotes import ARXIV, CITED_SEC, MARK, SECTION, expand_section_macros, fetch, norm, numbers, sources  # noqa: E402

# Words and phrases that mark a passage about each test. Regular expressions, matched against the
# lower-cased TeX with math kept, so formulae such as \ln A or 41/10 count. Weight 2 for terms
# specific to the test, 1 for broader ones.
TOPICS: dict[str, list[tuple[str, int]]] = {
    "bh-entropy": [(r"bekenstein", 2), (r"area law", 2), (r"a\s*/\s*4", 2), (r"\\frac\{a\}\{4", 2), (r"entropy", 1),
                   (r"microstate", 2), (r"logarithmic correction", 2), (r"\\ln\s*\(?\s*a\b|\\log\s*\(?\s*a\b|log(arithm)?\s+of\s+the\s+area", 2),
                   (r"horizon", 1), (r"state count|counting", 1), (r"immirzi|barbero", 2), (r"coefficient", 1),
                   (r"per unit (horizon )?area", 2)],
    "bh-unitarity": [(r"page curve|page time", 2), (r"information (loss|paradox)", 2), (r"unitar", 2), (r"pure state|mixed state", 2),
                     (r"evaporat", 1), (r"island", 2), (r"remnant", 2), (r"firewall", 2), (r"entanglement entropy", 1), (r"hawking radiation", 1)],
    "cosmological-constant": [(r"cosmological constant", 2), (r"\\lambda", 1), (r"vacuum energy", 2), (r"dark energy", 2),
                              (r"fine.?tun", 2), (r"de sitter", 1), (r"10\^\{?-?12[0-3]", 2), (r"everpresent|ever-present", 2)],
    "entropy-bounds": [(r"bousso|covariant (entropy )?bound", 2), (r"holograph", 2), (r"light.?sheet", 2), (r"entropy bound", 2),
                       (r"area", 1), (r"bekenstein bound", 2), (r"generalized second law|generalised second law", 2), (r"entropy", 1)],
    "equivalence-principle": [(r"equivalence principle", 2), (r"eötvös|eotvos|e\\\"?otv", 2), (r"universality of free fall|free fall", 2),
                              (r"microscope", 2), (r"composition.?dependen", 2), (r"fifth force", 2), (r"dilaton", 1), (r"violation", 1)],
    "gr-limit": [(r"general relativity", 1), (r"einstein[ -]hilbert", 2), (r"classical limit", 2), (r"semiclassical", 1),
                 (r"low[- ]energy (limit|effective)", 2), (r"newtonian limit|post-newtonian|ppn", 2), (r"recover", 1), (r"continuum limit", 2), (r"de sitter", 1)],
    "graviton-mass": [(r"graviton mass|massive graviton|m_g\b|m_\{g\}", 2), (r"fierz|pauli", 2), (r"vdvz|van dam|zakharov|vainshtein", 2),
                      (r"yukawa", 1), (r"dispersion", 1), (r"10\^\{?-?2[0-3]\}? ?ev", 2), (r"mass", 1)],
    "graviton-spin2": [(r"spin[- ]?2|spin two|helicity", 2), (r"graviton", 2), (r"propagator", 1), (r"massless", 1), (r"transverse.?traceless|\btt\b", 2),
                       (r"two[- ]point function", 1), (r"polari[sz]ation", 1), (r"linearized|linearised", 1)],
    "gw-speed": [(r"speed of (gravitational waves|gravity)|c_g|c_\{?t\}?|propagation speed", 2), (r"gw\s*170817|170817", 2),
                 (r"gravitational waves?", 1), (r"10\^\{?-1[56]", 2), (r"dispersion", 1), (r"tensor modes?", 1), (r"luminal|superluminal|subluminal", 2)],
    "hawking-temperature": [(r"hawking temperature|hawking radiation", 2), (r"temperature", 1), (r"surface gravity|\\kappa\s*/\s*2\\pi|\\kappa/\(2\\pi", 2),
                            (r"trans.?planck", 2), (r"thermal", 1), (r"grey.?body|gray.?body", 2), (r"unruh", 1), (r"evaporat", 1), (r"spectrum", 1)],
    "inverse-square-short-range": [(r"inverse.?square|1/r\^?\{?2|newton'?s law", 2), (r"short (range|distance)|sub[- ]?millimet|sub[- ]?mm\b|micromet|\\mu ?m", 2),
                                   (r"small (length|distance) scales?|laboratory tests? of gravity|tests? of (newton|the inverse)", 2),
                                   (r"yukawa", 2), (r"torsion.?balance|eöt-wash|eot-wash|e\\\"?ot-wash", 2), (r"fifth force", 2), (r"deviation", 1), (r"potential", 1)],
    "kerr-ringdown": [(r"ringdown|ring-down", 2), (r"quasi.?normal|qnm", 2), (r"kerr", 2), (r"no.?hair", 2), (r"echo", 2),
                      (r"merger|remnant", 1), (r"overtone", 2), (r"frequenc", 1), (r"damping", 1)],
    "lorentz-violation-photons": [(r"lorentz (violation|invariance|symmetry)|lorentz.?violat", 2), (r"dispersion relation", 2), (r"time.?of.?flight|time delay", 2),
                                  (r"grb|gamma.?ray burst|crab|fermi", 2), (r"birefringen", 2), (r"e_\{?qg|e_\{?lv|quantum gravity scale", 2),
                                  (r"photon", 1), (r"planck (scale|energy)", 1), (r"deformed|doubly special|dsr|kappa.?minkowski|\\kappa-minkowski", 2)],
    "newton-quantum-correction": [(r"donoghue", 2), (r"41\s*/\s*\(?10|\\frac\{41\}\{10", 2), (r"quantum correction", 2), (r"newton(ian)? potential|newton'?s (law|constant)", 2),
                                  (r"1/r\^\{?3|r\^\{?-?3|\\frac\{1\}\{r\^3", 2), (r"long.?distance", 1), (r"non.?analytic|\\ln\s*\(?\s*-?q\^2|\\log\s*\(?\s*-?q\^2", 2),
                                  (r"bjerrum|holstein|khriplovich|kirilin", 2), (r"effective field theory", 1), (r"running (of )?g|g\(k\)|g\(r\)", 1)],
    "one-loop-gravity": [(r"one[- ]loop", 2), (r"'?t ?hooft", 2), (r"veltman", 2), (r"counterterm|counter-term", 2), (r"divergen", 1),
                         (r"renormali[sz]", 1), (r"gauss.?bonnet|euler (density|term)", 2), (r"on.?shell", 1), (r"matter", 1)],
    "tensor-modes": [(r"tensor.?to.?scalar|\br\s*<|\br\s*=", 2), (r"tensor (modes?|power|spectrum|perturbation)", 2), (r"primordial gravitational", 2),
                     (r"b.?modes?", 2), (r"n_t|n_\{?t\}?|tensor (tilt|index)", 2), (r"inflation", 1), (r"bicep|keck|planck|cmb", 1)],
    "two-loop-divergence": [(r"two[- ]loop", 2), (r"goroff|sagnotti", 2), (r"van de ven", 2), (r"r\^3|r\^\{3\}|riemann.?cubed|cubic in the (riemann|curvature)", 2),
                            (r"209\s*/\s*2880|\\frac\{209\}", 2), (r"counterterm|counter-term", 1), (r"divergen", 1), (r"non.?renormali[sz]", 2), (r"finite", 1)],
    "weinberg-witten": [(r"weinberg.?witten", 2), (r"stress.?(energy )?tensor|energy.?momentum tensor", 2), (r"lorentz.?covariant", 2),
                        (r"conserved current", 1), (r"composite|emergent", 2), (r"no.?go", 2), (r"massless", 1), (r"spin[- ]?2|helicity", 1)],
}


def topic_of(path: Path) -> str | None:
    stem = path.stem
    return stem if stem in TOPICS else None


def paragraphs(tex: str):
    """(first TeX line, section label, paragraph text) for each paragraph of the body"""
    lines = expand_section_macros(tex).splitlines()
    macro = re.compile(r"^\s*\\(def|let|(re)?newcommand|providecommand)\b")          # \def\bd{\begin{document}}, \let\bm=\bibitem
    start = next((i for i, l in enumerate(lines) if "\\begin{document}" in l and not macro.match(l)), 0)
    out, buf, first = [], [], start + 1
    label, num, appendix = "front matter", [0, 0, 0], False
    for i in range(start, len(lines)):
        line = re.sub(r"(?<!\\)%.*$", "", lines[i])
        if re.search(r"\\begin\{thebibliography\}|\\bibitem|\\bibliography\{", line) and not macro.match(line):
            break                                                        # the reference list is not the paper's text
        m = SECTION.search(line)
        if m:
            if buf:
                out.append((first, label, " ".join(buf)))
                buf = []
            kind, title = m.group(1), (m.group(2) or "").strip()
            if kind == "appendix":
                appendix, num = True, [0, 0, 0]
                continue
            level = ("section", "subsection", "subsubsection").index(kind)
            num[level] += 1
            num[level + 1:] = [0] * (2 - level)
            lead = chr(64 + num[0]) if appendix else str(num[0])
            title = re.sub(r"\\[a-zA-Z@]+\*?|[{}$]", "", title)[:40]
            label = f"{'App.' if appendix else 'Sec.'} {'.'.join([lead] + [str(x) for x in num[1:level + 1]])} ({title})"
            continue
        if not line.strip():
            if buf:
                out.append((first, label, " ".join(buf)))
                buf = []
            continue
        if not buf:
            first = i + 1
        buf.append(line.strip())
    if buf:
        out.append((first, label, " ".join(buf)))
    return out


def cited_sections(lines: list[str], src_no: int | None) -> set[str]:
    """sections of source src_no that the citing file points at ([2, Sec. 3.1] and the like)"""
    out: set[str] = set()
    if src_no is None:
        return out
    for line in lines:
        for m in MARK.finditer(line):
            if src_no not in numbers(m.group(1)):
                continue
            for c in CITED_SEC.finditer(m.group(0)):
                for part in re.split(r"\s*(?:,|and)\s*", c.group(1)):
                    ends = [norm(e) for e in re.split(r"\s*[–-]\s*", part) if e]
                    if len(ends) == 2 and ends[0].isdigit() and ends[1].isdigit():
                        out |= {str(k) for k in range(int(ends[0]), int(ends[1]) + 1)}
                    else:
                        out |= set(ends)
    return out


def is_cited(label: str, cited: set[str]) -> bool:
    m = re.match(r"(?:Sec|App)\. ([0-9A-Z.]+)", label)
    here = m.group(1) if m else ""
    return any(here == c or here.startswith(c + ".") or c.startswith(here + ".") for c in cited)


def label_of(term: str) -> str:
    """a readable name for a search pattern: its first alternative, without regex syntax"""
    first = re.split(r"(?<!\\)\|", term)[0]
    first = re.sub(r"\\[sbdw]|\.[?*+]", " ", first)
    return re.sub(r"[\\^$()?*+{}\[\]]", "", first).replace(".", " ").strip()[:24]


def snippet(text: str, pats: list[re.Pattern], width: int = 260) -> str:
    text = re.sub(r"\\(cite[a-z]*|label|ref|eqref)\*?(\[[^\]]*\])?\{[^}]*\}", "", text)
    text = re.sub(r"\s+", " ", text)
    low = text.lower()
    hits = [m.start() for p in pats for m in [p.search(low)] if m]
    at = min(hits) if hits else 0
    a = max(0, at - width // 3)
    s = text[a:a + width]
    return ("..." if a else "") + s + ("..." if a + width < len(text) else "")


def search(ident: str, terms: list[tuple[str, int]], cited: set[str], show_all: bool) -> int:
    tex = fetch(ident)
    if not tex:
        print(f"{ident}: no TeX (no arXiv source, or a PDF-only submission); search the PDF by hand")
        return 0
    pats = [(re.compile(t, re.I), w, t) for t, w in terms]
    rows = []
    paras = paragraphs(tex)
    for line, label, text in paras:
        low = text.lower()
        found = [(w, t) for p, w, t in pats if p.search(low)]
        score = sum(w for w, _ in found)
        if score >= 3 or any(w == 2 for w, _ in found) and score >= 2:
            rows.append((score, line, label, [t for _, t in found], text))
    rows.sort(key=lambda r: (-r[0], r[1]))
    shown = rows if show_all else rows[:12]
    not_cited = sum(1 for r in rows if not cited or not is_cited(r[2], cited))
    print(f"\n== {ident}: {len(rows)} paragraph(s) on the topic"
          + (f"; the citing file points at Sec. {', '.join(sorted(cited))}" if cited else "; the citing file names no section of it")
          + (f" (showing the strongest {len(shown)}; --all for every one)" if len(shown) < len(rows) else ""))
    for score, line, label, found, text in shown:
        mark = "cited    " if cited and is_cited(label, cited) else "NOT CITED" if cited else "         "
        words = ", ".join(sorted({label_of(f) for f in found}))[:90]
        print(f"  {mark} score {score:2}  TeX line {line:5}  {label[:48]}")
        print(f"            terms: {words}")
        print(f"            {snippet(text, [p for p, _, t in pats if t in found])}")
    # Numbers the paper states (x ≈ 0.17, ≃ 1.2): an entry's quantity is often a coefficient in a
    # display equation with no topic word near it, as the √3/10 of Barton et al. was.
    hot = {r[2] for r in rows}
    values = []
    for line, label, text in paras:
        for m in re.finditer(r"([^$=&]{0,60}?)(?:=|\\equiv)?([^$=&]{0,50}?)\\(?:approx|simeq)\s*(-?\d[\d.]*(?:\s*\\times\s*10\^\{?-?\d+\}?)?)", text):
            values.append((label in hot, line, label, re.sub(r"\s+", " ", m.group(0)).strip()[-90:]))
    if values:
        values.sort(key=lambda v: (not v[0], v[1]))
        print(f"  values the paper states with ≈ ({len(values)}; those in sections on the topic first):")
        for _, line, label, s in values[:8]:
            print(f"            TeX line {line:5}  {label[:30]:30}  {s}")
    return not_cited


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--file", help="the citing file; its name gives the topic, its Sources list the papers")
    ap.add_argument("--paper", help="arXiv id; default: every arXiv source the file cites")
    ap.add_argument("--topic", help=f"test id, one of: {', '.join(TOPICS)}")
    ap.add_argument("--terms", nargs="+", default=[], help="extra words or phrases to search for")
    ap.add_argument("--all", action="store_true", help="list every matching paragraph")
    args = ap.parse_args(argv)
    if not args.file and not args.paper:
        ap.error("give --file, --paper, or both")
    lines = Path(args.file).read_text(encoding="utf-8").splitlines() if args.file else []
    topic = args.topic or (topic_of(Path(args.file)) if args.file else None)
    if not topic and not args.terms:
        ap.error("no topic: the file's name is not a test id; give --topic or --terms")
    if topic and topic not in TOPICS:
        ap.error(f"unknown topic {topic!r}; one of: {', '.join(TOPICS)}")
    terms = (TOPICS[topic] if topic else []) + [(re.escape(t.lower()), 2) for t in args.terms]
    src = sources(lines) if lines else {}
    if args.paper:
        papers = [(args.paper, next((n for n, i in src.items() if i == args.paper), None))]
    else:
        papers = [(i, n) for n, i in sorted(src.items())]
        if not papers:
            ap.error("the file lists no arXiv sources; give --paper")
    print(f"topic: {topic or '(terms only)'}" + (f"; extra terms: {', '.join(args.terms)}" if args.terms else ""))
    total = 0
    for ident, n in papers:
        total += search(ident, terms, cited_sections(lines, n), args.all)
    print(f"\n{total} paragraph(s) on the topic outside the sections the file cites (all of them, for a paper it cites"
          " without naming a section). Read each before reporting it, and say in the check what the citer leaves out.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

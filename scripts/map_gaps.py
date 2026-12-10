"""Gaps, for scripts/build_map.py.

Every file in this repository already says what it leaves open: "What was tried and not done",
"Not done", "What would change the verdict", "What would kill it", and the like. This module turns
each item in those sections into a node of kind "question", linked from the file that raises it
("raises") and to the tests, files, frameworks and requirements it names ("on", "refers"). It also
records what a result says it bears on: items under "What it changes" become "bears-on" links from
the file to every test or file they name.

Each gap gets a type: "kill" (under "What would kill it"), "verdict" (under "What would change the
verdict"), "not-done" (the rest), or "caveat": a remark about how the file itself was made (a source
not opened, a number from memory, the checker not run). Caveats stay in the graph but are not counted
as gaps; render_gaps lists them apart, since an unopened source is a source check, not a question.

render_gaps() writes map/gaps.md: the gaps ranked by how much rests on them, the tests no
approach reproduces, and the requirements each framework does not yet meet. It is the list new tasks
and proposals are drawn from.

Standard library only; called from build_map.py, never run on its own.
"""
from __future__ import annotations

import re
from collections import Counter, defaultdict

OPEN_HEADINGS = ("not done", "would change the verdict", "would kill it", "open question", "what is missing",
                 "what remains", "still open")
BEARS_HEADINGS = ("what it changes", "what changes")
ITEM = re.compile(r"^(?:[-*]|\d+\.)\s+(.*)$")
PATH = re.compile(r"`([A-Za-z0-9_./-]+\.(?:md|py))`")
REQ = re.compile(r"\b(?:requirements?|rows?)\s+(\d{1,2})(?:\s*(?:,|and|to|–|-)\s*(\d{1,2}))*", re.IGNORECASE)
PARKED = "below observable reach"  # project/development.md, When development stops
CAVEAT = re.compile(r"(checker (was )?not run|read, not run|were not run|sympy is not installed|not opened|not reopened|not reread|from memory|abstract only|"
                    r"abstracts? opened|runs? in my own|my own (script|runner)|by my counter|^disclosure|"
                    r"^not checked by me|^sources? (not|only))", re.IGNORECASE)
NOISE = re.compile(r"^(none fires|nothing\b|no kill condition fires|done\b)",re.IGNORECASE)


def _clean(s: str) -> str:
    s = re.sub(r"\*\*|__|`", "", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def _items(body: str) -> list[str]:
    """Top-level list items of a section, each with its continuation lines."""
    out: list[str] = []
    fence = False
    for line in body.split("\n"):
        if line.startswith("```"):
            fence = not fence
            continue
        if fence:
            continue
        m = ITEM.match(line)
        if m:
            out.append(m.group(1))
        elif out and line.startswith("  ") and line.strip():
            out[-1] += " " + line.strip()
    return [o for o in out if len(_clean(o)) > 12 and not NOISE.match(_clean(o))]


def _targets(text: str, src: str, nodes: dict, by_path: dict, tests: list[str]) -> list[tuple[str, str]]:
    """(rel, node) pairs for what an item names: tests, files by path, requirements."""
    out: list[tuple[str, str]] = []
    base = nodes[src].get("path", "")
    folder = base.rsplit("/", 1)[0] if "/" in base else ""
    for t in tests:
        if re.search(rf"(?<![\w-]){re.escape(t)}(?![\w-])", text):
            out.append(("on", f"test:{t}"))
    for m in PATH.finditer(text):
        p = m.group(1)
        for cand in (p, f"{folder}/{p}", f"{folder.rsplit('/', 1)[0]}/{p}" if "/" in folder else p):
            if cand in by_path and by_path[cand] != src:
                out.append(("refers", by_path[cand]))
                break
    for m in REQ.finditer(text):
        nums = [int(x) for x in re.findall(r"\d{1,2}", m.group(0))]
        if "to" in m.group(0) or "–" in m.group(0):
            nums = list(range(nums[0], nums[-1] + 1)) if len(nums) == 2 and nums[0] < nums[-1] else nums
        for n in nums:
            if 1 <= n <= 11:
                out.append(("on", f"requirement:{n}"))
    if src.split(":")[0] in ("development", "scorecard", "attack"):
        pid = src.split(":", 1)[1].split("/")[0]
        out.append(("on", f"proposal:{pid}"))
    return sorted(set(out))


def add_questions(nodes: dict, edges: set, texts: dict, by_path: dict, tests: list[str], sections) -> None:
    for nid in sorted(texts):
        kind = nodes[nid]["kind"]
        if kind in ("file", "note", "qg"):
            continue
        n = 0
        for head, body in sections(texts[nid]).items():
            h = head.lower()
            if any(k in h for k in OPEN_HEADINGS):
                for item in _items(body):
                    n += 1
                    qid = f"question:{nid}#{n}"  # the kind stays in: a development file and a cell can share a name
                    label = _clean(item)
                    first = re.split(r"(?<=[.;:])\s", label, maxsplit=1)[0]
                    typ = ("caveat" if CAVEAT.search(first) and not re.match(r"(not done|to [a-z-]+:)", label, re.I) else "kill" if "would kill" in h
                           else "verdict" if "change the verdict" in h else "not-done")
                    nodes[qid] = {"label": label if len(label) <= 160 else label[:157].rstrip() + "...",
                                  "kind": "question", "type": typ, "path": nodes[nid]["path"], "section": head,
                                  "text": label[:600]}
                    edges.add((nid, "raises", qid))
                    for rel, tgt in _targets(item, nid, nodes, by_path, tests):
                        edges.add((qid, rel, tgt))
            elif any(k in h for k in BEARS_HEADINGS):
                for item in _items(body):
                    for rel, tgt in _targets(item, nid, nodes, by_path, tests):
                        if not tgt.startswith("proposal:") or tgt != f"proposal:{nid.split(':', 1)[1].split('/')[0]}":
                            edges.add((nid, "bears-on", tgt))
    for r in range(1, 12):
        nodes.setdefault(f"requirement:{r}", {"label": f"requirement {r}", "kind": "requirement",
                                              "path": "synthesis/requirements.md"})


def _weight(q: str, nodes: dict, into: dict, out: dict) -> int:
    """How much rests on a question: what its file supports, plus what the question itself names."""
    src = next(iter(into[q]), None)
    rests = len(into.get(src, ())) if src else 0
    return rests + 3 * len(out.get(q, ()))


def render_gaps(graph: dict, tests: list[str], note: str) -> str:
    nodes, edges = graph["nodes"], graph["edges"]
    into, out = defaultdict(set), defaultdict(set)
    for e in edges:
        into[e["to"]].add(e["from"])
        out[e["from"]].add(e["to"])
    allq = [k for k, v in nodes.items() if v["kind"] == "question"]
    caveats = sorted(q for q in allq if nodes[q].get("type") == "caveat")
    qs = [q for q in allq if q not in caveats]
    types = Counter(nodes[q].get("type", "not-done") for q in qs)
    parked = sorted(q for q in qs if PARKED in nodes[q].get("text", "").lower())
    ranked = sorted((q for q in qs if q not in parked), key=lambda q: (-_weight(q, nodes, into, out), q))
    L = [note, "", "# Gaps: what the project has left open", "",
         "Generated by `scripts/build_map.py` from the \"Not done\", \"What would change the verdict\" and "
         "\"What would kill it\" sections of every file. Each item is a node of kind `question` in `map/graph.json` "
         "and on the Hive's Knowledge graph view; `python scripts/trace.py <file>` lists the gaps a file raises. "
         "Draw new tasks and proposals from here. To close a gap, do the work and edit the file that raises it. "
         "These are not the `questions` workstream's open-question tasks: a gap becomes a task (development, attack "
         "or source check) only when a coordinator opens one.",
         "", f"{len(qs)} gaps in {len({next(iter(into[q])) for q in qs})} files: {types['not-done']} not done, "
         f"{types['verdict']} that would change a verdict, {types['kill']} that would kill a proposal. "
         f"Another {len(caveats)} items are caveats about sourcing or checking, listed at the end.", ""]
    L += ["## Tests no approach reproduces", "",
          "| Test | Verdicts across the approaches | Frameworks |", "|---|---|---|"]
    for t in tests:
        cells = [v.get("verdict") or "?" for k, v in nodes.items() if v["kind"] == "cell" and k.endswith(f"/{t}")]
        sc = [f"{k.split(':', 1)[1].split('/')[0]}: {v.get('verdict') or '?'}" for k, v in nodes.items()
              if v["kind"] == "scorecard" and k.endswith(f"/{t}")]
        if "reproduces" in cells:
            continue
        cv = ", ".join(f"{v} {k}" for k, v in sorted(Counter(cells).items()))
        L.append(f"| `{t}` | {cv or 'none'} | {', '.join(sorted(sc)) or '-'} |")
    L += ["", "## Requirements no framework meets", "",
          "From each framework's \"Requirements it meets\" table. Each is an opening for a new mechanism.", "",
          "| Requirement | Not met by | Partly met by |", "|---|---|---|"]
    status: dict[int, dict[str, list[str]]] = defaultdict(lambda: defaultdict(list))
    for k, v in nodes.items():
        if v["kind"] == "proposal" and v.get("type") == "framework":
            for r, s in v.get("requirements", {}).items():
                status[int(r)][s].append(k.split(":", 1)[1])
    for r in range(1, 12):
        st = status.get(r, {})
        if st.get("met"):
            continue
        L.append(f"| {r} | {', '.join(st.get('not met', [])) or '-'} | {', '.join(st.get('partly', [])) or '-'} |")
    L += ["", "## Gaps, most relied on first", "",
          "Weight: files that rest on the raising file, plus three for each test, file, requirement or framework "
          "the gap names.", "", "| # | Weight | Type | Gap | Raised in | Names |", "|---|---|---|---|---|---|"]
    for i, q in enumerate(ranked, 1):
        src = next(iter(into[q]))
        names = ", ".join(sorted(x.split(":", 1)[1] if x.startswith(("test:", "requirement:")) else x
                                 for x in out.get(q, ())))
        lab = nodes[q]["label"].replace("|", "\\|")
        L.append(f"| {i} | {_weight(q, nodes, into, out)} | {nodes[q].get('type', 'not-done')} | {lab} | `{nodes[src]['path']}` "
                 f"({nodes[q]['section']}) | {names.replace('|', '/') or '-'} |")
    L += ["", "## Parked: below observable reach", "",
          "Items their files mark \"below observable reach\" (`project/development.md`, When development stops). "
          "They stay open but are not ranked or turned into tasks.", ""]
    L += [f"- {nodes[q]['label']} (`{nodes[next(iter(into[q]))]['path']}`)" for q in parked] or ["None yet."]
    L += ["", "## Caveats about sourcing and checking", "",
          "Remarks a file makes about itself: a source not opened, a number from memory, the checker not run. "
          "Not gaps in the physics; an unopened source is the place for a source-check task.", ""]
    L += [f"- {nodes[q]['label']} (`{nodes[next(iter(into[q]))]['path']}`)" for q in caveats] or ["None."]
    return "\n".join(L) + "\n"


def framework_requirements(text: str) -> dict[str, str]:
    """The 'Requirements it meets' table of a framework proposal: {number: met | partly | not met}."""
    m = re.search(r"^## Requirements it meets\s*$(.*?)(?=^## |\Z)", text, re.MULTILINE | re.DOTALL)
    out: dict[str, str] = {}
    if not m:
        return out
    for row in re.finditer(r"^\|\s*(\d{1,2})\s*\|\s*([^|]+?)\s*\|", m.group(1), re.MULTILINE):
        s = row.group(2).lower()
        out[row.group(1)] = "not met" if "not" in s else ("partly" if "part" in s else ("met" if "met" in s else s))
    return out

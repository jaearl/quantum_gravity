"""What is this, what does it rest on, and what depends on it?

    python scripts/trace.py newton-quantum-correction        a test id
    python scripts/trace.py 1311.2898                        an arXiv id (or arXiv:hep-th/0211072)
    python scripts/trace.py proposals/zero-action-gravity/proposal.md
    python scripts/trace.py zero-action-gravity              a proposal id
    python scripts/trace.py qg.fields                        a qg module
    python scripts/trace.py number:zag-metric-loop-g         a number in map/numbers.json
    python scripts/trace.py --depth 3 1311.2898              follow dependents further (default 2)
    python scripts/trace.py --find heat kernel               search node names and labels
    python scripts/trace.py --brief <path> [<path> ...]      one Markdown line each: what depends on it

Reads map/graph.json (python scripts/build_map.py rebuilds it). Standard library only.
"""
from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# a link X -rel-> Y means X depends on Y for these relations
DEPENDS = {"cites", "uses", "refers", "on", "of", "attacks", "notes"}


def resolve(q: str, nodes: dict) -> list[str]:
    q = q.strip().removeprefix("arXiv:").removeprefix("arxiv:")
    if q in nodes:
        return [q]
    candidates = [f"test:{q}", f"paper:{q}", f"paper:{q.lower()}", f"proposal:{q}", f"number:{q}",
                  f"qg:{q.removeprefix('qg.').removeprefix('qg/').removesuffix('.py')}", f"synthesis:{q}", f"file:{q}"]
    hits = [c for c in candidates if c in nodes]
    if hits:
        return hits[:1]
    # a number's path is its source file, so the file itself comes first
    return sorted((k for k, n in nodes.items() if n.get("path") == q.replace("\\", "/")), key=lambda k: k.startswith("number:"))


def describe(nid: str, n: dict) -> str:
    extra = [f"{k}: {n[k]}" for k in ("verdict", "outcome", "status", "type", "values", "opened") if n.get(k) not in (None, "", [])]
    where = n.get("path") or n.get("note") or ""
    return f"{nid}  {n.get('label', '')}" + (f"  [{'; '.join(map(str, extra))}]" if extra else "") + (f"  ({where})" if where else "")


def dependents(nid: str, edges: list, nodes: dict, depth: int) -> list[str]:
    """Files that rest on nid within depth links: what needs a second look if it changed."""
    rev = defaultdict(set)
    for e in edges:
        if e["rel"] in DEPENDS:
            rev[e["to"]].add(e["from"])
    seen, frontier = {nid}, [nid]
    for _ in range(depth):
        frontier = sorted({d for f in frontier for d in rev[f]} - seen)
        seen.update(frontier)
    seen.discard(nid)
    own = nodes[nid].get("path")
    return sorted({nodes[s]["path"] for s in seen
                   if nodes[s].get("path") and not nodes[s]["path"].endswith("/") and nodes[s]["path"] != own})


def main(argv: list[str]) -> int:
    graph = json.loads((ROOT / "map" / "graph.json").read_text(encoding="utf-8"))
    nodes, edges = graph["nodes"], graph["edges"]
    depth = 2
    if argv[:1] == ["--depth"]:
        depth, argv = int(argv[1]), argv[2:]
    if argv[:1] == ["--find"]:
        words = [w.lower() for w in argv[1:]]
        for k, n in nodes.items():
            hay = (k + " " + str(n.get("label", ""))).lower()
            if all(w in hay for w in words):
                print(describe(k, n))
        return 0
    if argv[:1] == ["--brief"]:
        for q in argv[1:]:
            hits = resolve(q, nodes)
            if not hits:
                continue
            deps = dependents(hits[0], edges, nodes, depth)
            if deps:
                shown = ", ".join(f"`{d}`" for d in deps[:8]) + (f" and {len(deps) - 8} more" if len(deps) > 8 else "")
                print(f"- `{q}`: {len(deps)} file(s) rest on it within {depth} links: {shown}")
        return 0
    if not argv:
        print(__doc__)
        return 1
    hits = resolve(" ".join(argv), nodes)
    if not hits:
        print(f"nothing in map/graph.json matches {' '.join(argv)!r}; try --find")
        return 1
    nid = hits[0]
    out_, in_ = defaultdict(list), defaultdict(list)
    for e in edges:
        if e["from"] == nid:
            out_[e["rel"]].append(e["to"])
        if e["to"] == nid:
            in_[e["rel"]].append(e["from"])
    print(describe(nid, nodes[nid]))
    print("\nRests on:" if out_ else "\nRests on: nothing recorded")
    for rel in sorted(out_):
        for t in sorted(out_[rel]):
            print(f"  {rel:8} {describe(t, nodes[t])}")
    print("\nPointed at by:" if in_ else "\nPointed at by: nothing recorded")
    for rel in sorted(in_):
        for f in sorted(in_[rel]):
            print(f"  {rel:8} {describe(f, nodes[f])}")
    files = dependents(nid, edges, nodes, depth)
    print(f"\nIf it changed, {len(files)} file(s) within {depth} links would need a second look:")
    for f in files:
        print(f"  {f}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

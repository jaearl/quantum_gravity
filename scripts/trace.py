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
    python scripts/trace.py --open zero-action-gravity      open questions on it and next to it (see map/gaps.md)

Reads map/graph.json (python scripts/build_map.py rebuilds it). Standard library only.
"""
from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# a link X -rel-> Y means X depends on Y for these relations
DEPENDS = {"cites", "mentions", "uses", "refers", "on", "of", "attacks", "notes"}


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


def open_questions(nid: str, edges: list, nodes: dict, limit: int = 12) -> list[tuple[str, str]]:
    """Open questions on nid or one link from it: (how it is near, question id), nearest first."""
    nbrs = {e["to"] for e in edges if e["from"] == nid} | {e["from"] for e in edges if e["to"] == nid}
    nbrs = {n for n in nbrs if nodes[n].get("kind") != "question"}
    found: dict[str, str] = {}
    via: dict[str, str] = {}
    degree: dict[str, int] = defaultdict(int)
    for e in edges:
        degree[e["from"]] += 1
        degree[e["to"]] += 1
    for e in edges:
        q, other = (e["to"], e["from"]) if e["rel"] == "raises" else (e["from"], e["to"])
        if nodes.get(q, {}).get("kind") != "question" or q in found:
            continue
        if other == nid:
            found[q] = "raised here" if e["rel"] == "raises" else "names it"
    for e in edges:
        q, other = (e["to"], e["from"]) if e["rel"] == "raises" else (e["from"], e["to"])
        if nodes.get(q, {}).get("kind") == "question" and q not in found and other in nbrs:
            found[q] = f"{'raised by' if e['rel'] == 'raises' else 'names'} {other}"
            via[q] = other
    order = {"raised here": 0, "names it": 1}
    # nearest first; among neighbours, the most specific (fewest links) first, so a hub doesn't fill the view
    ranked = sorted(((v, k) for k, v in found.items()),
                    key=lambda x: (order.get(x[0], 2), degree[via.get(x[1], "")], x[1]))
    per_file: dict[str, int] = defaultdict(int)
    out = []
    for how, q in ranked:  # at most two from any one file, so one long list doesn't fill the view
        per_file[nodes[q].get("path", "")] += 1
        if per_file[nodes[q].get("path", "")] <= 2 or how in order:
            out.append((how, q))
    return out[:limit]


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
    if argv[:1] == ["--open"]:
        hits = resolve(" ".join(argv[1:]), nodes)
        if not hits:
            print(f"nothing in map/graph.json matches {' '.join(argv[1:])!r}; try --find")
            return 1
        for how, q in open_questions(hits[0], edges, nodes, limit=40):
            print(f"- {nodes[q]['label']} (`{nodes[q]['path']}`, {nodes[q]['section']}; {how})")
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

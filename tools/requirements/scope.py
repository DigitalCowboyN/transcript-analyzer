"""Items, the links between them, and the scopes that decisions and policies apply to.

Every record and requirement is an item. Items are linked upward: a use case to its
capability, a requirement to its use case, a design requirement to the element or interface it
belongs to and to the requirements it satisfies, an element to its parent, an interface to the
elements it connects. "Down" is the reverse.

A scope names a set of items, as one or more terms separated by semicolons:

    domain Intent                        every item of a domain
    REQ-02.5.3, REQ-02.5.4               chosen items
    trace down from CAP-12               the item and everything below it
    trace up from DR-SYS-001             the item and everything above it
    neighborhood of REQ-07.1.1 within 2  every item within so many links, either way
"""

from __future__ import annotations

import re
from collections import deque
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple

DOMAINS = ("Intent", "Design", "Decisions", "Policies")

ID = (
    r"(?:CAP-\d{2}|UC-\d{2}\.\d+|REQ-\d{2}\.\d+\.\d+|DEC-\d{4}|POL-\d{4}"
    r"|EL-[A-Z][A-Z0-9]*|IF-[A-Z][A-Z0-9]*|DR-[A-Z][A-Z0-9]*-\d{3})"
)
ID_RE = re.compile(rf"(?<![\w-]){ID}(?![\w.-]*\d)")
_ONE_ID_RE = re.compile(rf"^{ID}$")
_DOMAIN_RE = re.compile(r"^domain (\w+)$")
_TRACE_RE = re.compile(rf"^trace (up|down) from ({ID})$")
_NEAR_RE = re.compile(rf"^neighborhood of ({ID}) within (\d+)$")


@dataclass
class Graph:
    items: Dict[str, Tuple[str, Path, int]] = field(default_factory=dict)  # id: domain, path, line
    up: Dict[str, Set[str]] = field(default_factory=dict)
    down: Dict[str, Set[str]] = field(default_factory=dict)
    retired: Set[str] = field(default_factory=set)

    def add(self, item_id: str, domain: str, path: Path, line: int) -> None:
        self.items.setdefault(item_id, (domain, path, line))
        self.up.setdefault(item_id, set())
        self.down.setdefault(item_id, set())

    def link(self, child: str, parent: str) -> None:
        """Record that ``child`` sits below ``parent``; ignored unless both exist."""
        if child in self.items and parent in self.items and child != parent:
            self.up[child].add(parent)
            self.down[parent].add(child)

    def files(self, domain: Optional[str] = None) -> List[Path]:
        """Every file that defines an item, or only those of one domain."""
        return sorted({p for d, p, _ in self.items.values() if domain in (None, d)})

    def domain(self, name: str) -> Set[str]:
        return {i for i, (d, _, _) in self.items.items() if d == name}

    def reach(self, start: str, directions: Tuple[str, ...], limit: Optional[int] = None):
        """Every item reachable from ``start`` along the given directions, within ``limit``."""
        seen, queue = {start}, deque([(start, 0)])
        while queue:
            item, depth = queue.popleft()
            if limit is not None and depth >= limit:
                continue
            for direction in directions:
                for nxt in getattr(self, direction)[item]:
                    if nxt not in seen:
                        seen.add(nxt)
                        queue.append((nxt, depth + 1))
        return seen

    def locate(self, path: Path, line: int) -> Optional[str]:
        """The item a line of a file belongs to: the last item that starts at or before it."""
        found = sorted((ln, i) for i, (_, p, ln) in self.items.items() if p == path)
        if not found:
            return None
        before = [i for ln, i in found if ln <= line]
        return before[-1] if before else found[0][1]


def resolve(text: str, graph: Graph) -> Tuple[Set[str], List[str]]:
    """The items a scope names, and the problems reading it."""
    items: Set[str] = set()
    problems: List[str] = []
    terms = [t.strip() for t in text.split(";") if t.strip()]
    if not terms:
        problems.append("empty scope")
    for term in terms:
        if m := _DOMAIN_RE.match(term):
            if m.group(1) not in DOMAINS:
                problems.append(f"unknown domain '{m.group(1)}'; known: {', '.join(DOMAINS)}")
            items |= graph.domain(m.group(1))
        elif m := _TRACE_RE.match(term):
            direction, start = m.groups()
            if start not in graph.items:
                problems.append(f"scope names undefined {start}")
                continue
            items |= graph.reach(start, (direction,))
        elif m := _NEAR_RE.match(term):
            start, limit = m.group(1), int(m.group(2))
            if start not in graph.items:
                problems.append(f"scope names undefined {start}")
                continue
            items |= graph.reach(start, ("up", "down"), limit)
        else:
            for token in (t.strip() for t in term.split(",")):
                if not _ONE_ID_RE.match(token):
                    problems.append(f"cannot read scope term '{term}'")
                    break
                if token not in graph.items:
                    problems.append(f"scope names undefined {token}")
                else:
                    items.add(token)
    return items, problems


def build_graph(req_dir: Path) -> Graph:
    """Every item of every domain next to ``req_dir``, with the links between them."""
    from .core import load
    from .decisions import decisions_dir, load_decisions
    from .design import design_dir, load_design
    from .policies import load_policies, policies_dir

    graph = Graph()
    _, capabilities, _ = load(req_dir)
    for cap in capabilities:
        graph.add(cap.id, "Intent", cap.path, 1)
        for uc in cap.use_cases:
            graph.add(uc.id, "Intent", cap.path, uc.line)
            graph.link(uc.id, cap.id)
            for req in uc.requirements:
                graph.add(req.id, "Intent", cap.path, req.line)
                graph.link(req.id, uc.id)
                if req.retired:
                    graph.retired.add(req.id)
    docs, _ = load_design(design_dir(req_dir))
    for doc in docs:
        graph.add(doc.id, "Design", doc.path, 1)
        for dr in doc.requirements:
            graph.add(dr.id, "Design", doc.path, dr.line)
            if dr.retired:
                graph.retired.add(dr.id)
    for doc in docs:
        if doc.parent:
            graph.link(doc.id, doc.parent)
        for el in doc.between:
            graph.link(doc.id, el)
        for dr in doc.requirements:
            graph.link(dr.id, doc.id)
            for target in dr.ids("Satisfies"):
                graph.link(dr.id, target)
    for record in load_decisions(decisions_dir(req_dir))[0]:
        graph.add(record.id, "Decisions", record.path, 1)
    for record in load_policies(policies_dir(req_dir))[0]:
        graph.add(record.id, "Policies", record.path, 1)
    return graph

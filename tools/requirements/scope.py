"""Items, the links between them, and the scopes that decisions and policies apply to.

Every record and requirement is an item. Items are linked upward: a use case to its
capability, a requirement to its use case, a design requirement to the record it belongs to and
to the requirements it satisfies, an element or deployment node to its parent, an interface to
the parties it joins, a data item to its owner, a state machine to its element, a scenario to
the use cases it realizes. "Down" is the reverse. Some links run sideways, between items that
neither contains the other: an interface and the data it carries, related data items, a node and
the elements it hosts, a scenario and the elements its steps pass between. Traces follow up or
down; a neighborhood follows every link.

A scope names a set of items, as one or more terms separated by semicolons:

    domain Intent                        every item of a domain
    REQ-02.5.3, REQ-02.5.4               chosen items
    trace down from CAP-12               the item and everything below it
    trace up from DR-SYS-001             the item and everything above it
    neighborhood of REQ-07.1.1 within 2  every item within so many links of any kind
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
    r"|(?:EL|EX|IF|DA|SC|SM|ND|CC|VW)-[A-Z][A-Z0-9]*|DR-[A-Z][A-Z0-9]*-\d{3})"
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
    side: Dict[str, Set[str]] = field(default_factory=dict)
    titles: Dict[str, str] = field(default_factory=dict)
    retired: Set[str] = field(default_factory=set)

    def add(self, item_id: str, domain: str, path: Path, line: int, title: str = "") -> None:
        self.items.setdefault(item_id, (domain, path, line))
        self.titles.setdefault(item_id, title)
        self.up.setdefault(item_id, set())
        self.down.setdefault(item_id, set())
        self.side.setdefault(item_id, set())

    def link(self, child: str, parent: str) -> None:
        """Record that ``child`` sits below ``parent``; ignored unless both exist."""
        if child in self.items and parent in self.items and child != parent:
            self.up[child].add(parent)
            self.down[parent].add(child)

    def connect(self, one: str, other: str) -> None:
        """Record that two items sit beside each other; ignored unless both exist."""
        if one in self.items and other in self.items and one != other:
            self.side[one].add(other)
            self.side[other].add(one)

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
            items |= graph.reach(start, ("up", "down", "side"), limit)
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
        graph.add(cap.id, "Intent", cap.path, 1, cap.title)
        for uc in cap.use_cases:
            graph.add(uc.id, "Intent", cap.path, uc.line, uc.title)
            graph.link(uc.id, cap.id)
            for req in uc.requirements:
                graph.add(req.id, "Intent", cap.path, req.line, req.title)
                graph.link(req.id, uc.id)
                if req.retired:
                    graph.retired.add(req.id)
    docs, _ = load_design(design_dir(req_dir))
    for doc in docs:
        graph.add(doc.id, "Design", doc.path, 1, doc.title)
        for dr in doc.requirements:
            graph.add(dr.id, "Design", doc.path, dr.line, dr.title)
            if dr.retired:
                graph.retired.add(dr.id)
    for doc in docs:
        up, side = doc.links()
        for target in up:
            graph.link(doc.id, target)
        for other in side:
            graph.connect(doc.id, other)
        for dr in doc.requirements:
            graph.link(dr.id, doc.id)
            for target in dr.ids("Satisfies"):
                graph.link(dr.id, target)
    for record in load_decisions(decisions_dir(req_dir))[0]:
        graph.add(record.id, "Decisions", record.path, 1, record.title)
    for record in load_policies(policies_dir(req_dir))[0]:
        graph.add(record.id, "Policies", record.path, 1, record.title)
    return graph

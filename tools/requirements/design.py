"""Design records: the chosen solution, broken down by level and by aspect.

The design domain lives in ``docs/design/``, one record per file, ``<PREFIX>-<CODE>-<slug>.md``.
Each kind answers one question about the solution:

- ``EL`` element: a part of the solution at a level (System, Subsystem, Software item,
  Component, Unit). Every element but the System names its parent, so the elements form the
  decomposition.
- ``EX`` external: a person, system, or organization outside the solution that it deals with.
- ``IF`` interface: what one party provides and others use, and the data it carries.
- ``DA`` data item: a piece of information, the element that owns it, and what it relates to.
- ``SC`` scenario: how parts work together, as ordered steps that cross interfaces.
- ``SM`` state machine: how one element behaves over time.
- ``ND`` deployment node: where software runs: an environment, a node in it, a runtime on a node.
- ``CC`` crosscutting concept: a rule or pattern that applies across a scope of the design.
- ``VW`` view: a map of a scope from one viewpoint.

All but externals and views hold design requirements, ``## DR-<CODE>-NNN Title``: one "shall"
statement each, with the requirements it satisfies or the reason it is derived, how it will be
verified, and its acceptance. Each view carries a YAML map that ``python -m tools.requirements
index`` writes from the records, between two markers; a scenario's steps and a state machine's
transitions are already their own map.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Dict, List, Optional, Set, Tuple

from .scope import ID, ID_RE

LEVELS = ("System", "Subsystem", "Software item", "Component", "Unit")
NESTS_IN_ITSELF = ("Subsystem", "Component")
NODE_KINDS = ("Environment", "Node", "Runtime")
# The level of test that pairs with each level of design: the whole against its intent, then
# each part once its own parts are joined.
TEST_LEVELS = {
    "System": "System test",
    "Subsystem": "Item integration test",
    "Software item": "Item test",
    "Component": "Component integration test",
    "Unit": "Unit test",
}
VERIFICATION = ("Inspection", "Analysis", "Demonstration", "Test")
VIEWPOINTS = ("Context", "Structure", "Data", "Deployment", "Traceability")
DR_FIELDS = {
    "Satisfies": False,
    "Derived": False,
    "Rationale": False,
    "Verification": True,
    "Acceptance": True,
    "Status": False,
}
INDEX_FILE = "INDEX.md"
MAP_START = (
    "<!-- map: written from the records by `python -m tools.requirements index`; do not edit -->"
)
MAP_END = "<!-- end map -->"
_RUN_INDEX = "run 'python -m tools.requirements index'"


@dataclass(frozen=True)
class Field:
    name: str
    required: bool = False
    values: Tuple[str, ...] = ()  # the only values allowed
    refs: Tuple[str, ...] = ()  # the kinds of item it names, by prefix
    many: bool = False  # names one item or more
    link: str = ""  # "up" or "side": how the items it names join the graph
    scope: bool = False  # a scope, as decisions and policies state one


@dataclass(frozen=True)
class Kind:
    prefix: str
    name: str
    summary: str  # the field that says what the record is for
    fields: Tuple[Field, ...]
    requirements: bool = True
    map: bool = False  # carries a map written from the records

    def field(self, name: str) -> Optional[Field]:
        return next((f for f in self.fields if f.name == name), None)


KINDS: Dict[str, Kind] = {
    k.prefix: k
    for k in (
        Kind(
            "EL",
            "Element",
            "Responsibility",
            (
                Field("Level", True, values=LEVELS),
                Field("Parent", refs=("EL",), link="up"),
                Field("Technology"),
                Field("Responsibility", True),
            ),
        ),
        Kind(
            "EX",
            "External",
            "Role",
            (Field("Kind", True, values=("Person", "System", "Organization")), Field("Role", True)),
            requirements=False,
        ),
        Kind(
            "IF",
            "Interface",
            "Responsibility",
            (
                Field("Kind", True, values=("Call", "Message", "Stream", "Data", "User")),
                Field("Provided by", True, refs=("EL", "EX"), link="up"),
                Field("Used by", True, refs=("EL", "EX"), many=True, link="up"),
                Field("Carries", refs=("DA",), many=True, link="side"),
                Field("Technology"),
                Field("Responsibility", True),
            ),
        ),
        Kind(
            "DA",
            "Data item",
            "Meaning",
            (
                Field("Kind", True, values=("Entity", "Value", "Message")),
                Field("Owner", True, refs=("EL",), link="up"),
                Field("Relates to", refs=("DA",), many=True, link="side"),
                Field("Meaning", True),
            ),
        ),
        Kind(
            "SC",
            "Scenario",
            "Purpose",
            (Field("Realizes", refs=("UC",), many=True, link="up"), Field("Purpose", True)),
        ),
        Kind(
            "SM",
            "State machine",
            "Purpose",
            (Field("Of", True, refs=("EL",), link="up"), Field("Purpose", True)),
        ),
        Kind(
            "ND",
            "Deployment node",
            "Responsibility",
            (
                Field("Kind", True, values=NODE_KINDS),
                Field("Parent", refs=("ND",), link="up"),
                Field("Hosts", refs=("EL",), many=True, link="side"),
                Field("Technology"),
                Field("Responsibility", True),
            ),
        ),
        Kind(
            "CC",
            "Crosscutting concept",
            "Purpose",
            (Field("Applies to", True, scope=True), Field("Purpose", True)),
        ),
        Kind(
            "VW",
            "View",
            "Concern",
            (
                Field("Viewpoint", True, values=VIEWPOINTS),
                Field("Applies to", True, scope=True),
                Field("Concern", True),
            ),
            requirements=False,
            map=True,
        ),
    )
}
_PREFIXES = "|".join(KINDS)

_H1_RE = re.compile(rf"^# (({_PREFIXES})-([A-Z][A-Z0-9]*)) (.+)$")
_DR_RE = re.compile(r"^## (DR-([A-Z][A-Z0-9]*)-(\d{3})) (.+)$")
_FIELD_RE = re.compile(r"^- \*\*([A-Za-z ]+):\*\* (.+)$")
_FILE_RE = re.compile(rf"^((?:{_PREFIXES})-[A-Z][A-Z0-9]*)-([a-z0-9-]+)\.md$")
_STEP_RE = re.compile(rf"^(\d+)\. ({ID}) (?:→|->) ({ID}): (.+?)(?: \((IF-[A-Z][A-Z0-9]*)\))?$")
_TRANSITION_RE = re.compile(r"^- (\[\*\]|\w[\w ]*?) (?:→|->) (\[\*\]|\w[\w ]*?)(?:: (.+))?$")


@dataclass
class DesignRequirement:
    id: str
    title: str
    line: int
    statement: str = ""
    fields: Dict[str, str] = field(default_factory=dict)

    @property
    def retired(self) -> bool:
        return self.fields.get("Status") == "retired"

    def ids(self, name: str) -> List[str]:
        return ID_RE.findall(self.fields.get(name, ""))


@dataclass
class Step:
    number: int
    line: int
    source: str
    target: str
    text: str
    interface: Optional[str]


@dataclass
class Transition:
    line: int
    source: str
    target: str
    event: str


@dataclass
class DesignDoc:
    id: str
    title: str
    path: Path
    fields: Dict[str, str] = field(default_factory=dict)
    requirements: List[DesignRequirement] = field(default_factory=list)
    steps: List[Step] = field(default_factory=list)
    transitions: List[Transition] = field(default_factory=list)
    map: Optional[str] = None  # what stands between the map markers, if they are there

    @property
    def prefix(self) -> str:
        return self.id.split("-", 1)[0]

    @property
    def kind(self) -> Kind:
        return KINDS[self.prefix]

    @property
    def code(self) -> str:
        return self.id.split("-", 1)[1]

    @property
    def is_element(self) -> bool:
        return self.prefix == "EL"

    def refs(self, name: str) -> List[str]:
        """The items a field names that are of a kind the field takes, in order, once each."""
        spec = self.kind.field(name)
        found = ID_RE.findall(self.fields.get(name, ""))
        if spec is not None and spec.refs:
            found = [i for i in found if i.split("-", 1)[0] in spec.refs]
        return list(dict.fromkeys(found))

    def ref(self, name: str) -> Optional[str]:
        found = self.refs(name)
        return found[0] if found else None

    @property
    def parent(self) -> Optional[str]:
        return self.ref("Parent") if self.prefix in ("EL", "ND") else None

    @property
    def ends(self) -> List[str]:
        """The parties an interface joins: its provider, then its users."""
        return list(dict.fromkeys(self.refs("Provided by") + self.refs("Used by")))

    @property
    def participants(self) -> List[str]:
        """The parties a scenario's steps pass between, in order of first appearance."""
        return list(dict.fromkeys(p for s in self.steps for p in (s.source, s.target)))

    def links(self) -> Tuple[List[str], List[str]]:
        """The items this record sits below, and the items it sits beside."""
        up: List[str] = []
        side: List[str] = list(self.participants)
        for spec in self.kind.fields:
            if spec.link == "up":
                up += self.refs(spec.name)
            elif spec.link == "side":
                side += self.refs(spec.name)
        return up, side


def design_dir(requirements_dir: Path) -> Path:
    """Where design records live, next to the requirements: ``docs/design``."""
    return requirements_dir.parent / "design"


def _article(noun: str) -> str:
    return ("an " if noun[0].lower() in "aeio" else "a ") + noun  # a Unit, an Element


def parse_design(path: Path):
    """The record in ``path`` and the problems found reading it."""
    from .core import Issue

    issues: List[Issue] = []
    doc: Optional[DesignDoc] = None
    dr: Optional[DesignRequirement] = None
    statement: List[str] = []
    section = "fields"
    drawn: Optional[List[str]] = None

    def close() -> None:
        if dr is not None:
            dr.statement = " ".join(statement).strip()

    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if drawn is not None:
            if line.strip() == MAP_END:
                if doc is not None:
                    doc.map = "\n".join(drawn)
                drawn = None
            else:
                drawn.append(line)
            continue
        if line.strip() == MAP_START:
            drawn = []
            continue
        if not line.strip():
            continue
        if doc is None:
            m = _H1_RE.match(line)
            if not m:
                issues.append(
                    Issue(
                        path,
                        number,
                        "the first line must be '# PREFIX-CODE Title', with PREFIX one of "
                        + ", ".join(KINDS),
                    )
                )
                return None, issues
            doc = DesignDoc(m.group(1), m.group(4).strip(), path)
            continue
        if line.startswith("#"):
            close()
            dr, statement = None, []
            if m := _DR_RE.match(line):
                section = "requirement"
                dr = DesignRequirement(m.group(1), m.group(4).strip(), number)
                doc.requirements.append(dr)
                if not doc.kind.requirements:
                    issues.append(
                        Issue(
                            path,
                            number,
                            f"{doc.id}: {_article(doc.kind.name.lower())} holds no design "
                            "requirements; give them to what meets them",
                        )
                    )
                if m.group(2) != doc.code:
                    issues.append(Issue(path, number, f"{dr.id} does not belong to {doc.id}"))
            elif line.startswith("# "):
                issues.append(Issue(path, number, "more than one '# ' heading in the file"))
                section = "free"
            elif line == "## Steps" and doc.prefix == "SC":
                section = "steps"
            elif line == "## Transitions" and doc.prefix == "SM":
                section = "transitions"
            else:
                section = "free"  # overview, allocation, definitions, detail
            continue
        m = _FIELD_RE.match(line)
        if section == "fields":
            if not m:
                issues.append(Issue(path, number, "expected '- **Field:** value' before sections"))
            elif doc.kind.field(m.group(1)) is None:
                issues.append(Issue(path, number, f"{doc.id}: unknown field '{m.group(1)}'"))
            elif m.group(1) in doc.fields:
                issues.append(Issue(path, number, f"{doc.id}: '{m.group(1)}' given twice"))
            else:
                doc.fields[m.group(1)] = m.group(2).strip()
        elif section == "steps":
            if s := _STEP_RE.match(line.strip()):
                doc.steps.append(
                    Step(int(s.group(1)), number, s.group(2), s.group(3), s.group(4), s.group(5))
                )
            else:
                issues.append(
                    Issue(
                        path,
                        number,
                        f"{doc.id}: a step reads 'N. FROM → TO: what passes (IF-CODE)'",
                    )
                )
        elif section == "transitions":
            if t := _TRANSITION_RE.match(line.strip()):
                doc.transitions.append(
                    Transition(number, t.group(1).strip(), t.group(2).strip(), t.group(3) or "")
                )
            else:
                issues.append(
                    Issue(path, number, f"{doc.id}: a transition reads '- STATE → STATE: event'")
                )
        elif section == "requirement" and dr is not None:
            if m:
                if m.group(1) not in DR_FIELDS:
                    issues.append(Issue(path, number, f"{dr.id}: unknown field '{m.group(1)}'"))
                elif m.group(1) in dr.fields:
                    issues.append(Issue(path, number, f"{dr.id}: '{m.group(1)}' given twice"))
                else:
                    dr.fields[m.group(1)] = m.group(2).strip()
            elif dr.fields:
                issues.append(
                    Issue(path, number, f"{dr.id}: text after the fields; put the statement first")
                )
            else:
                statement.append(line.strip())
    close()
    if drawn is not None:
        issues.append(Issue(path, 1, f"the map has no closing '{MAP_END}'"))
    if doc is None:
        issues.append(Issue(path, 1, "empty design record"))
    return doc, issues


def load_design(directory: Path) -> Tuple[List[DesignDoc], List]:
    """Every design record in ``directory``, in order of kind, with file-name problems."""
    from .core import Issue, slugify

    docs: List[DesignDoc] = []
    issues: List[Issue] = []
    if not directory.is_dir():
        return docs, issues
    for path in sorted(directory.glob("*.md")):
        if path.name in ("README.md", INDEX_FILE):
            continue
        if path.name.split("-", 1)[0] not in KINDS:
            issues.append(
                Issue(
                    path,
                    1,
                    "not a design record; name it 'PREFIX-CODE-<slug>.md', with PREFIX one of "
                    + ", ".join(KINDS),
                )
            )
            continue
        doc, found = parse_design(path)
        issues += found
        if doc is None:
            continue
        docs.append(doc)
        m = _FILE_RE.match(path.name)
        if not m:
            issues.append(Issue(path, 1, "file name must be 'PREFIX-CODE-<slug>.md'"))
        else:
            if m.group(1) != doc.id:
                issues.append(Issue(path, 1, f"file name does not match {doc.id}"))
            if m.group(2) != slugify(doc.title):
                issues.append(Issue(path, 1, f"file name should end '{slugify(doc.title)}.md'"))
    order = list(KINDS)
    docs.sort(key=lambda d: (order.index(d.prefix), d.path.name))
    return docs, issues


def ancestors(item: str, by_id: Dict[str, DesignDoc]) -> List[str]:
    """The records above ``item`` along its parents, nearest first, stopping at a cycle."""
    out: List[str] = []
    current = by_id.get(item)
    while current is not None and current.parent and current.parent not in out:
        if current.parent == item:
            break
        out.append(current.parent)
        current = by_id.get(current.parent)
    return out


def _level(item: Optional[str], by_id: Dict[str, DesignDoc]) -> Optional[str]:
    doc = by_id.get(item or "")
    return doc.fields.get("Level") if doc is not None and doc.is_element else None


def anchors(doc: DesignDoc, graph) -> List[str]:
    """The elements a record is about: an element itself, the elements an interface joins, a
    data item's owner, a state machine's element, a scenario's elements, the elements a node
    hosts, or the elements in a crosscutting concept's scope."""
    from .scope import resolve

    if doc.prefix == "EL":
        return [doc.id]
    if doc.prefix == "IF":
        return [e for e in doc.ends if e.startswith("EL-")]
    if doc.prefix == "SC":
        return [e for e in doc.participants if e.startswith("EL-")]
    if doc.prefix == "CC":
        items, _ = resolve(doc.fields.get("Applies to", ""), graph)
        return sorted(i for i in items if i.startswith("EL-"))
    name = {"DA": "Owner", "SM": "Of", "ND": "Hosts"}.get(doc.prefix)
    return doc.refs(name) if name else []


def covers(source: DesignDoc, doc: DesignDoc, by_id: Dict[str, DesignDoc], graph) -> bool:
    """Whether a design requirement of ``doc`` may satisfy one of ``source``: ``source`` is
    about an element that ``doc`` is about or sits inside, or ``doc`` is in its scope."""
    from .scope import resolve

    if source.id == doc.id:
        return False
    if source.prefix == "CC":
        return doc.id in resolve(source.fields.get("Applies to", ""), graph)[0]
    if source.prefix == "ND" and doc.prefix == "ND":
        return source.id in ancestors(doc.id, by_id)
    within: Set[str] = set()
    for item in anchors(doc, graph):
        within |= {item, *ancestors(item, by_id)}
    return bool(set(anchors(source, graph)) & within)


def verification_level(doc: DesignDoc, by_id: Dict[str, DesignDoc]) -> str:
    """The verification that pairs with the level a record sits at."""

    def across(parties: List[str]) -> str:
        if any(p.startswith("EX-") for p in parties):
            return TEST_LEVELS["System"]
        ranks = [LEVELS.index(lv) for lv in (_level(p, by_id) for p in parties) if lv in LEVELS]
        if not ranks:
            return "—"
        if min(ranks) <= LEVELS.index("Software item"):
            return TEST_LEVELS["Subsystem"]
        return TEST_LEVELS["Component"]

    if doc.prefix == "EL":
        return TEST_LEVELS.get(doc.fields.get("Level", ""), "—")
    if doc.prefix == "IF":
        return across(doc.ends)
    if doc.prefix == "SC":
        return across(doc.participants)
    if doc.prefix in ("DA", "SM"):
        level = _level(doc.ref("Owner" if doc.prefix == "DA" else "Of"), by_id)
        return TEST_LEVELS.get(level or "", "—")
    if doc.prefix == "ND":
        return TEST_LEVELS["System"]
    return "Each level in scope"


# ---- checks -----------------------------------------------------------------------------------


def check_design(directory: Path, graph) -> List:
    """Problems with the design records: their format, the links between them, whether they
    contradict one another, and whether their maps and index are up to date."""
    from .core import Issue

    docs, issues = load_design(directory)
    by_id: Dict[str, DesignDoc] = {}
    codes: Dict[str, DesignDoc] = {}
    seen_dr: Dict[str, Path] = {}
    for doc in docs:
        if doc.id in by_id:
            issues.append(
                Issue(doc.path, 1, f"{doc.id} already defined in {by_id[doc.id].path.name}")
            )
        elif doc.code in codes:
            issues.append(
                Issue(
                    doc.path,
                    1,
                    f"code {doc.code} is already used by {codes[doc.code].id}; each record "
                    "needs its own code",
                )
            )
        by_id.setdefault(doc.id, doc)
        codes.setdefault(doc.code, doc)
    systems = [d.id for d in docs if d.is_element and d.fields.get("Level") == "System"]
    if len(systems) > 1:
        for system in systems:
            issues.append(
                Issue(
                    by_id[system].path,
                    1,
                    f"{system}: a design has one System; {', '.join(systems)} are all Systems",
                )
            )
    for doc in docs:

        def issue(message: str, doc: DesignDoc = doc) -> None:
            issues.append(Issue(doc.path, 1, f"{doc.id}: {message}"))

        _check_fields(doc, graph, issue)
        if doc.prefix == "EL":
            _check_element(doc, by_id, issue)
        elif doc.prefix == "ND":
            _check_node(doc, by_id, issue)
        elif doc.prefix == "IF":
            _check_interface(doc, issue)
        elif doc.prefix == "SC":
            issues += _check_scenario(doc, by_id, issue)
        elif doc.prefix == "SM" and not doc.transitions:
            issue("a state machine lists its transitions under '## Transitions'")
        for dr in doc.requirements:
            issues += _check_dr(doc, dr, graph, seen_dr)
        if doc.kind.map:
            if doc.map is None:
                issue(f"map missing; {_RUN_INDEX}")
            elif doc.map != _fence(render_map(doc, docs, graph)):
                issue(f"map out of date; {_RUN_INDEX}")
        elif doc.map is not None:
            issue("only a view carries a map; take this one out and let a view map it")
    if docs:
        index = directory / INDEX_FILE
        if not index.is_file():
            issues.append(Issue(index, 1, f"missing; {_RUN_INDEX}"))
        elif index.read_text(encoding="utf-8") != render_design_index(docs, graph):
            issues.append(Issue(index, 1, f"out of date; {_RUN_INDEX}"))
    return issues


def _check_fields(doc: DesignDoc, graph, issue: Callable[[str], None]) -> None:
    from .scope import resolve

    for spec in doc.kind.fields:
        value = doc.fields.get(spec.name)
        if value is None:
            if spec.required:
                issue(f"missing '{spec.name}'")
            continue
        if spec.values and value not in spec.values:
            issue(f"{spec.name.lower()} must be one of {', '.join(spec.values)}")
        if spec.refs:
            named = ID_RE.findall(value)
            takes = " or ".join(f"{p}-" for p in spec.refs)
            if not named:
                issue(f"'{spec.name}' names no {takes} item")
            elif not spec.many and len(named) > 1:
                issue(f"'{spec.name}' names one item")
            for item in named:
                if item.split("-", 1)[0] not in spec.refs:
                    issue(f"'{spec.name}' names {item}; it takes {takes} items")
                elif item not in graph.items:
                    issue(f"'{spec.name}' names undefined {item}")
        if spec.scope:
            for problem in resolve(value, graph)[1]:
                issue(f"'{spec.name}': {problem}")


def _check_element(doc: DesignDoc, by_id: Dict[str, DesignDoc], issue) -> None:
    level = doc.fields.get("Level")
    if level not in LEVELS:
        return
    if level == "System":
        if "Parent" in doc.fields:
            issue("the System has no parent")
        return
    if "Parent" not in doc.fields:
        issue(f"{_article(level)} names its parent")
        return
    parent = by_id.get(doc.parent or "")
    if parent is None:
        return  # reported with the field
    if doc.parent == doc.id or doc.id in ancestors(doc.id, by_id):
        issue("its parents form a cycle")
        return
    above = parent.fields.get("Level")
    if above in LEVELS:
        rank, above_rank = LEVELS.index(level), LEVELS.index(above)
        if rank < above_rank or (rank == above_rank and level not in NESTS_IN_ITSELF):
            issue(f"{_article(level)} cannot sit inside {_article(above)}")


def _check_node(doc: DesignDoc, by_id: Dict[str, DesignDoc], issue) -> None:
    kind = doc.fields.get("Kind")
    if kind not in NODE_KINDS:
        return
    if kind == "Environment":
        if "Parent" in doc.fields:
            issue("an Environment has no parent")
        if "Hosts" in doc.fields:
            issue("an Environment hosts nothing itself; its nodes host the elements")
        return
    parent = by_id.get(doc.parent or "")
    if parent is None:
        return
    if doc.parent == doc.id or doc.id in ancestors(doc.id, by_id):
        issue("its parents form a cycle")
        return
    above = parent.fields.get("Kind")
    if above in NODE_KINDS and NODE_KINDS.index(kind) < NODE_KINDS.index(above):
        issue(f"{_article(kind)} cannot sit inside {_article(above)}")


def _check_interface(doc: DesignDoc, issue) -> None:
    provider = doc.ref("Provided by")
    if provider and provider in doc.refs("Used by"):
        issue(f"{provider} provides it and cannot also use it")
    if doc.ends and not any(e.startswith("EL-") for e in doc.ends):
        issue("an interface joins at least one element of the design")


def _joins(interface: DesignDoc, one: str, other: str, by_id: Dict[str, DesignDoc]) -> bool:
    """Whether an interface lies between two parties, or between parts that contain them."""

    def at(end: str, party: str) -> bool:
        return end == party or end in ancestors(party, by_id)

    provider, users = interface.ref("Provided by"), interface.refs("Used by")
    for a, b in ((one, other), (other, one)):
        if provider and at(provider, a) and any(at(u, b) for u in users):
            return True
    return False


def _check_scenario(doc: DesignDoc, by_id: Dict[str, DesignDoc], issue) -> List:
    """A scenario's steps pass between elements and externals, across interfaces that join
    them. Undefined items are reported by the general reference check."""
    from .core import Issue

    found = []
    if not doc.steps:
        issue("a scenario lists its steps under '## Steps'")
    for step in doc.steps:
        for party in (step.source, step.target):
            if not party.startswith(("EL-", "EX-")):
                found.append(
                    Issue(
                        doc.path,
                        step.line,
                        f"{doc.id} step {step.number}: {party} is not an element or external",
                    )
                )
        interface = by_id.get(step.interface or "")
        if interface is not None and not _joins(interface, step.source, step.target, by_id):
            found.append(
                Issue(
                    doc.path,
                    step.line,
                    f"{doc.id} step {step.number}: {interface.id} does not join "
                    f"{step.source} and {step.target}",
                )
            )
    return found


def _check_dr(doc: DesignDoc, dr: DesignRequirement, graph, seen: Dict[str, Path]) -> List:
    from .core import Issue

    def issue(message: str):
        return Issue(doc.path, dr.line, f"{dr.id}: {message}")

    issues = []
    if dr.id in seen:
        issues.append(issue(f"already defined in {seen[dr.id].name}"))
    seen.setdefault(dr.id, doc.path)
    for name, required in DR_FIELDS.items():
        if required and name not in dr.fields:
            issues.append(issue(f"missing '{name}'"))
    if not dr.statement:
        issues.append(issue("missing statement"))
    else:
        shalls = len(re.findall(r"\bshall\b", dr.statement, re.I))
        if shalls == 0:
            issues.append(issue("the statement says what shall be true"))
        elif shalls > 1:
            issues.append(issue("one 'shall' per requirement; split it"))
    if "Satisfies" in dr.fields and "Derived" in dr.fields:
        issues.append(issue("either it satisfies a requirement or it is derived, not both"))
    if "Satisfies" in dr.fields:
        targets = dr.ids("Satisfies")
        if not targets:
            issues.append(issue("'Satisfies' names no requirement"))
        for ref in targets:
            if not ref.startswith(("REQ-", "DR-")):
                issues.append(issue(f"satisfies {ref}; name requirements (REQ or DR) only"))
            elif ref == dr.id:
                issues.append(issue("satisfies itself"))
            elif ref not in graph.items:
                issues.append(issue(f"satisfies undefined {ref}"))
    method = dr.fields.get("Verification")
    if method is not None and method not in VERIFICATION:
        issues.append(issue(f"verification must be one of {', '.join(VERIFICATION)}"))
    status = dr.fields.get("Status")
    if status is not None and status != "retired":
        issues.append(issue("status must be 'retired' if given"))
    return issues


# ---- maps -------------------------------------------------------------------------------------

_YAML_WORDS = {"y", "n", "yes", "no", "on", "off", "true", "false", "null"}
_PLAIN_RE = re.compile(r"^[A-Za-z][A-Za-z0-9 ._/()-]*[A-Za-z0-9.)]$|^[A-Za-z]$")


def _scalar(value: str) -> str:
    """A string as YAML: plain when it reads the same that way, quoted when it might not."""
    if ID_RE.fullmatch(value) or (
        _PLAIN_RE.match(value) and value.lower() not in _YAML_WORDS and "  " not in value
    ):
        return value
    return json.dumps(value, ensure_ascii=False)


def _yaml(value: dict, depth: int = 0) -> List[str]:
    """A map as block-style YAML: nested maps indented, lists of names on one line."""
    out: List[str] = []
    pad = "  " * depth
    for key, item in value.items():
        if isinstance(item, dict):
            if item:
                out.append(f"{pad}{_scalar(key)}:")
                out += _yaml(item, depth + 1)
            else:
                out.append(f"{pad}{_scalar(key)}: {{}}")
        elif isinstance(item, list):
            out.append(f"{pad}{_scalar(key)}: [{', '.join(_scalar(i) for i in item)}]")
        else:
            out.append(f"{pad}{_scalar(key)}: {_scalar(item)}")
    return out


def _fence(text: str) -> str:
    return "```yaml\n" + text + "\n```"


def _entry(doc: DesignDoc, **more) -> dict:
    """What a map says of a record: its title, its level or kind, and its technology."""
    out = {"title": doc.title}
    if doc.fields.get("Level"):
        out["level"] = doc.fields["Level"]
    elif doc.fields.get("Kind"):
        out["kind"] = doc.fields["Kind"]
    if doc.fields.get("Technology"):
        out["technology"] = doc.fields["Technology"]
    out.update({k: v for k, v in more.items() if v})
    return out


def render_map(doc: DesignDoc, docs: List[DesignDoc], graph) -> str:
    """The map a view carries: what its scope holds from its viewpoint, read from the records."""
    from .scope import resolve

    by_id = {d.id: d for d in docs}
    items, _ = resolve(doc.fields.get("Applies to", ""), graph)
    build = {
        "Context": _context,
        "Structure": _structure,
        "Data": _data,
        "Deployment": _deployment,
        "Traceability": _traceability,
    }.get(doc.fields.get("Viewpoint", ""))
    return "\n".join(_yaml(build(items, docs, by_id, graph) if build else {}))


def _context(items: Set[str], docs, by_id, graph) -> dict:
    """The chosen elements as black boxes, what lies outside them, and the interfaces that
    cross their boundary, with each inside party shown as the box that holds it."""
    elements = [d for d in docs if d.is_element]
    subjects = [d for d in elements if d.id in items and d.parent not in items]
    inside: Dict[str, str] = {}
    for subject in subjects:
        for d in elements:
            if d.id == subject.id or subject.id in ancestors(d.id, by_id):
                inside.setdefault(d.id, subject.id)
    outside: Dict[str, dict] = {}
    crossings: Dict[str, dict] = {}
    for interface in (d for d in docs if d.prefix == "IF"):
        provider = interface.ref("Provided by")
        users = [
            u
            for u in interface.refs("Used by")
            if provider is not None and (u in inside) != (provider in inside)
        ]
        parties = [p for p in [provider] + users if p is not None]
        if not users or any(p not in inside and p not in by_id for p in parties):
            continue
        for party in (p for p in parties if p not in inside):
            outside.setdefault(party, _entry(by_id[party]))
        crossings[interface.id] = {
            "title": interface.title,
            "kind": interface.fields.get("Kind", ""),
            "provider": inside.get(provider, provider),
            "users": list(dict.fromkeys(inside.get(u, u) for u in users)),
        }
    return {
        "inside": {s.id: _entry(s) for s in subjects},
        "outside": outside,
        "crossings": crossings,
    }


def _structure(items: Set[str], docs, by_id, graph) -> dict:
    """The chosen elements inside their parents, the externals chosen, and the interfaces
    between them, each end shown as the nearest chosen element that holds it."""
    shown = [d for d in docs if d.prefix in ("EL", "EX") and d.id in items]
    ids = {d.id for d in shown}

    def tree(doc: DesignDoc, seen: Set[str]) -> dict:
        parts = {
            c.id: tree(c, seen | {c.id}) for c in shown if c.parent == doc.id and c.id not in seen
        }
        return _entry(doc, parts=parts)

    def nearest(item: Optional[str]) -> Optional[str]:
        for candidate in [item or ""] + ancestors(item or "", by_id):
            if candidate in ids:
                return candidate
        return None

    interfaces: Dict[str, dict] = {}
    for interface in (d for d in docs if d.prefix == "IF"):
        provider = nearest(interface.ref("Provided by"))
        users = [
            u
            for u in dict.fromkeys(nearest(u) for u in interface.refs("Used by"))
            if provider and u and u != provider
            if provider not in ancestors(u, by_id) and u not in ancestors(provider, by_id)
        ]
        if users:
            interfaces[interface.id] = {
                "title": interface.title,
                "kind": interface.fields.get("Kind", ""),
                "provider": provider,
                "users": users,
            }
    return {
        "elements": {d.id: tree(d, {d.id}) for d in shown if d.is_element and d.parent not in ids},
        "externals": {d.id: _entry(d) for d in shown if d.prefix == "EX"},
        "interfaces": interfaces,
    }


def _data(items: Set[str], docs, by_id, graph) -> dict:
    """The chosen data items under the element that owns each, with what each relates to."""
    data = [d for d in docs if d.prefix == "DA" and d.id in items]
    ids = {d.id for d in data}
    owners: Dict[str, dict] = {}
    for d in data:
        owner = d.ref("Owner") or "unowned"
        group = owners.setdefault(owner, {"title": graph.titles.get(owner, ""), "data": {}})
        relates = [r for r in d.refs("Relates to") if r in ids and r != d.id]
        group["data"][d.id] = _entry(d, relates=relates)
    return {"owners": owners}


def _deployment(items: Set[str], docs, by_id, graph) -> dict:
    """The chosen deployment nodes inside their parents, with the elements each hosts."""
    nodes = [d for d in docs if d.prefix == "ND" and d.id in items]
    ids = {d.id for d in nodes}

    def tree(node: DesignDoc, seen: Set[str]) -> dict:
        inner = {
            c.id: tree(c, seen | {c.id}) for c in nodes if c.parent == node.id and c.id not in seen
        }
        hosts = {e: graph.titles.get(e, "") for e in node.refs("Hosts")}
        return _entry(node, nodes=inner, hosts=hosts)

    return {"nodes": {n.id: tree(n, {n.id}) for n in nodes if n.parent not in ids}}


def _traceability(items: Set[str], docs, by_id, graph) -> dict:
    """The chosen requirements of intent, each with the chosen design requirements that
    satisfy it, and theirs in turn; then the chosen ones that satisfy nothing chosen."""
    reqs = sorted(
        (i for i in items if i.startswith("REQ-") and i not in graph.retired),
        key=lambda r: [int(p) for p in r[4:].split(".")],
    )
    shown = [
        (dr, doc) for doc in docs for dr in doc.requirements if dr.id in items and not dr.retired
    ]
    ends = set(reqs) | {dr.id for dr, _ in shown}

    def below(target: str, seen: Set[str]) -> dict:
        out = {}
        for dr, doc in shown:
            if target in dr.ids("Satisfies") and dr.id not in seen:
                out[dr.id] = {
                    "title": dr.title,
                    "record": doc.id,
                    "satisfied_by": below(dr.id, seen | {dr.id}),
                }
                if not out[dr.id]["satisfied_by"]:
                    del out[dr.id]["satisfied_by"]
        return out

    def requirement(req: str) -> dict:
        out = {"title": graph.titles.get(req, "")}
        met = below(req, {req})
        return {**out, "satisfied_by": met} if met else out

    standalone = {}
    for dr, doc in shown:
        if not any(t in ends and t != dr.id for t in dr.ids("Satisfies")):
            entry = {"title": dr.title, "record": doc.id}
            met = below(dr.id, {dr.id})
            standalone[dr.id] = {**entry, "satisfied_by": met} if met else entry
    return {"intent": {r: requirement(r) for r in reqs}, "standalone": standalone}


def _with_map(text: str, block: str) -> str:
    """``text`` with ``block`` between its map markers, or in a new section at the end."""
    lines = text.split("\n")
    start = next((n for n, line in enumerate(lines) if line.strip() == MAP_START), None)
    if start is not None:
        end = next((n for n in range(start + 1, len(lines)) if lines[n].strip() == MAP_END), None)
        if end is not None:
            return "\n".join(lines[: start + 1] + block.split("\n") + lines[end:])
    return f"{text.rstrip()}\n\n## Map\n\n{MAP_START}\n{block}\n{MAP_END}\n"


def write_maps(directory: Path, graph) -> List[Path]:
    """Write the map of every view, read from the records."""
    docs, _ = load_design(directory)
    written = []
    for doc in docs:
        if not doc.kind.map:
            continue
        block = _fence(render_map(doc, docs, graph))
        if doc.map == block:
            continue
        text = doc.path.read_text(encoding="utf-8")
        doc.path.write_text(_with_map(text, block), encoding="utf-8")
        written.append(doc.path)
    return written


# ---- index ------------------------------------------------------------------------------------


def _cell(text: str) -> str:
    return text.replace("|", "\\|")


def _detail(doc: DesignDoc) -> str:
    kind = doc.fields.get("Level") or doc.fields.get("Kind", "")
    return ", ".join(p for p in (kind, doc.fields.get("Technology", "")) if p)


def _list(items: List[str]) -> str:
    return ", ".join(items) or "—"


def render_design_index(docs: List[DesignDoc], graph) -> str:
    """INDEX.md: every record of the design by kind, every design requirement with what it
    satisfies and where it is verified, the derived ones, the gaps, and the intent not yet met."""
    from .core import anchor
    from .decisions import scope_cell

    by_id = {d.id: d for d in docs}

    def of(prefix: str) -> List[DesignDoc]:
        return [d for d in docs if d.prefix == prefix]

    def link(doc: DesignDoc) -> str:
        return f"[{doc.id} {_cell(doc.title)}]({doc.path.name})"

    def active(doc: DesignDoc) -> str:
        return str(sum(not r.retired for r in doc.requirements))

    def table(header: List[str], rows: List[List[str]]) -> List[str]:
        if not rows:
            return ["None yet.", ""]
        out = ["| " + " | ".join(header) + " |", "|" + " --- |" * len(header)]
        return out + ["| " + " | ".join(row) + " |" for row in rows] + [""]

    def tree(records: List[DesignDoc], line: Callable[[DesignDoc], str]) -> List[str]:
        out: List[str] = []

        def show(doc: DesignDoc, depth: int, seen: Set[str]) -> None:
            out.append("  " * depth + line(doc))
            for child in records:
                if child.parent == doc.id and child.id not in seen:
                    show(child, depth + 1, seen | {child.id})

        for doc in records:
            if doc.parent not in by_id:
                show(doc, 0, {doc.id})
        return (out or ["None yet."]) + [""]

    def element_line(el: DesignDoc) -> str:
        count = active(el)
        noun = "requirement" if count == "1" else "requirements"
        return (
            f"- {link(el)} ({_detail(el) or '?'}, {count} design {noun}): "
            f"{el.fields.get('Responsibility', '')}"
        )

    def node_line(node: DesignDoc) -> str:
        hosts = node.refs("Hosts")
        hosted = f" Hosts {', '.join(hosts)}." if hosts else ""
        return (
            f"- {link(node)} ({_detail(node) or '?'}): "
            f"{node.fields.get('Responsibility', '')}{hosted}"
        )

    out = [
        "# Design index",
        "",
        "Every record of the design by kind, and every design requirement with what it satisfies,",
        "how it is verified, and the level of test that pairs with it. Generated by",
        "`python -m tools.requirements index`; do not edit by hand. The kinds, the levels, and",
        "their format are in [the design README](README.md).",
        "",
        "## Context",
        "",
    ]
    out += table(
        ["External", "Kind", "Role", "Interfaces"],
        [
            [
                link(x),
                x.fields.get("Kind", "?"),
                _cell(x.fields.get("Role", "")),
                _list([i.id for i in of("IF") if x.id in i.ends]),
            ]
            for x in of("EX")
        ],
    )
    out += ["## Elements", ""] + tree(of("EL"), element_line)
    out += ["## Interfaces", ""]
    out += table(
        ["Interface", "Kind", "Provided by", "Used by", "Carries", "Requirements"],
        [
            [
                link(i),
                i.fields.get("Kind", "?"),
                _list(i.refs("Provided by")),
                _list(i.refs("Used by")),
                _list(i.refs("Carries")),
                active(i),
            ]
            for i in of("IF")
        ],
    )
    out += ["## Data", ""]
    out += table(
        ["Data item", "Kind", "Owner", "Relates to", "Requirements"],
        [
            [
                link(d),
                d.fields.get("Kind", "?"),
                _list(d.refs("Owner")),
                _list(d.refs("Relates to")),
                active(d),
            ]
            for d in of("DA")
        ],
    )
    out += ["## Scenarios", ""]
    out += table(
        ["Scenario", "Realizes", "Participants", "Steps", "Requirements"],
        [
            [
                link(s),
                _list(s.refs("Realizes")),
                _list(s.participants),
                str(len(s.steps)),
                active(s),
            ]
            for s in of("SC")
        ],
    )
    out += ["## State machines", ""]
    out += table(
        ["State machine", "Of", "States", "Transitions", "Requirements"],
        [
            [
                link(m),
                _list(m.refs("Of")),
                str(len({s for t in m.transitions for s in (t.source, t.target)} - {"[*]"})),
                str(len(m.transitions)),
                active(m),
            ]
            for m in of("SM")
        ],
    )
    out += ["## Deployment", ""] + tree(of("ND"), node_line)
    out += ["## Crosscutting concepts", ""]
    out += table(
        ["Concept", "Applies to", "Purpose", "Requirements"],
        [
            [
                link(c),
                scope_cell(c, graph),
                _cell(c.fields.get("Purpose", "")),
                active(c),
            ]
            for c in of("CC")
        ],
    )
    out += ["## Views", ""]
    out += table(
        ["View", "Viewpoint", "Applies to", "Concern"],
        [
            [
                link(v),
                v.fields.get("Viewpoint", "?"),
                scope_cell(v, graph),
                _cell(v.fields.get("Concern", "")),
            ]
            for v in of("VW")
        ],
    )
    out += ["## Design requirements", ""]
    derived = []
    for doc in (d for d in docs if d.requirements):
        out += [
            f"### {link(doc)}",
            "",
            "| Requirement | Statement | Satisfies | Verification | Test level |",
            "| --- | --- | --- | --- | --- |",
        ]
        level = verification_level(doc, by_id)
        for dr in doc.requirements:
            target = f"[{dr.id}]({doc.path.name}#{anchor(f'{dr.id} {dr.title}')})"
            if dr.retired:
                traced = "Retired"
            elif "Derived" in dr.fields:
                traced = "Derived"
                derived.append((dr, doc))
            else:
                traced = _list(dr.ids("Satisfies"))
            out.append(
                f"| {target} {_cell(dr.title)} | {_cell(dr.statement)} | {traced} "
                f"| {dr.fields.get('Verification', '?')} | {level} |"
            )
        out.append("")
    if not any(d.requirements for d in docs):
        out += ["None yet.", ""]
    out += [
        "## Derived requirements",
        "",
        "Design requirements that no requirement above asks for. Review each against the "
        "intent it serves; a need it reveals there belongs in the intent domain.",
        "",
    ]
    out += [
        f"- [{dr.id} {dr.title}]({doc.path.name}): {dr.fields['Derived']}" for dr, doc in derived
    ] or ["None."]
    gaps = [
        f"- {s.id} step {step.number}: {step.source} → {step.target} names no interface"
        for s in of("SC")
        for step in s.steps
        if not step.interface and step.source != step.target
    ]
    if of("ND"):
        hosted = {h for n in of("ND") for h in n.refs("Hosts")}
        gaps += [
            f"- {el.id} is a Software item that no deployment node hosts"
            for el in of("EL")
            if el.fields.get("Level") == "Software item" and el.id not in hosted
        ]
    out += ["", "## Gaps", "", "Places where the records do not yet say enough.", ""]
    out += gaps or ["None."]
    met: Set[str] = {
        ref
        for doc in docs
        for dr in doc.requirements
        if not dr.retired
        for ref in dr.ids("Satisfies")
    }
    unmet: Dict[str, List[str]] = {}
    for item, (domain, _, _) in graph.items.items():
        if domain == "Intent" and item.startswith("REQ-") and item not in met:
            if item in graph.retired:
                continue
            unmet.setdefault("CAP-" + item[4:6], []).append(item)
    total = sum(len(v) for v in unmet.values())
    out += ["", "## Intent not yet met", ""]
    out.append(f"{total} intent requirement(s) that no design requirement satisfies yet.")
    out.append("")
    for cap in sorted(unmet):
        reqs = sorted(unmet[cap], key=lambda r: [int(p) for p in r[4:].split(".")])
        out.append(f"- {cap}: {', '.join(reqs)}")
    return "\n".join(out).rstrip("\n") + "\n"


def write_design(directory: Path, graph) -> List[Path]:
    """Write the map of every view, then the design index."""
    written = write_maps(directory, graph)
    docs, _ = load_design(directory)
    if docs:
        path = directory / INDEX_FILE
        path.write_text(render_design_index(docs, graph), encoding="utf-8")
        written.append(path)
    return written


def write_design_index(directory: Path, graph) -> Optional[Path]:
    """Write the design index alone; ``write_design`` also writes the maps."""
    docs, _ = load_design(directory)
    if not docs:
        return None
    path = directory / INDEX_FILE
    path.write_text(render_design_index(docs, graph), encoding="utf-8")
    return path

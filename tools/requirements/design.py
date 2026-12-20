"""Design documents: element and interface specifications, each holding design requirements.

The design domain lives in ``docs/design/``, one file per document:

- ``EL-<CODE>-<slug>.md`` specifies one element of the solution at a level: the System as a
  whole, a Subsystem, or a Component. Every element but the System names its parent, so the
  elements form the decomposition.
- ``IF-<CODE>-<slug>.md`` specifies one interface: what passes between two elements, or between
  an element and something outside the system.

Either kind holds design requirements, ``## DR-<CODE>-NNN Title``: one "shall" statement each,
with the requirements it satisfies (intent requirements, or the design requirements of an
element above it) or the reason it is derived, how it will be verified, and its acceptance.
Other ``##`` sections are free: overview, views, how requirements are allocated to the parts.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple

from .scope import ID_RE

LEVELS = ("System", "Subsystem", "Component")
VERIFICATION = ("Inspection", "Analysis", "Demonstration", "Test")
ELEMENT_FIELDS = {"Level": True, "Parent": False, "Responsibility": True}
INTERFACE_FIELDS = {"Between": True, "Responsibility": True}
DR_FIELDS = {
    "Satisfies": False,
    "Derived": False,
    "Rationale": False,
    "Verification": True,
    "Acceptance": True,
    "Status": False,
}
INDEX_FILE = "INDEX.md"

_H1_RE = re.compile(r"^# ((EL|IF)-([A-Z][A-Z0-9]*)) (.+)$")
_DR_RE = re.compile(r"^## (DR-([A-Z][A-Z0-9]*)-(\d{3})) (.+)$")
_FIELD_RE = re.compile(r"^- \*\*([A-Za-z ]+):\*\* (.+)$")
_FILE_RE = re.compile(r"^((?:EL|IF)-[A-Z][A-Z0-9]*)-([a-z0-9-]+)\.md$")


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
class DesignDoc:
    id: str
    title: str
    path: Path
    fields: Dict[str, str] = field(default_factory=dict)
    requirements: List[DesignRequirement] = field(default_factory=list)

    @property
    def is_element(self) -> bool:
        return self.id.startswith("EL-")

    @property
    def code(self) -> str:
        return self.id.split("-", 1)[1]

    @property
    def parent(self) -> Optional[str]:
        found = [i for i in ID_RE.findall(self.fields.get("Parent", "")) if i.startswith("EL-")]
        return found[0] if found else None

    @property
    def between(self) -> List[str]:
        return [i for i in ID_RE.findall(self.fields.get("Between", "")) if i.startswith("EL-")]


def design_dir(requirements_dir: Path) -> Path:
    """Where design documents live, next to the requirements: ``docs/design``."""
    return requirements_dir.parent / "design"


def parse_design(path: Path):
    """The document in ``path`` and the problems found reading it."""
    from .core import Issue

    issues: List[Issue] = []
    doc: Optional[DesignDoc] = None
    dr: Optional[DesignRequirement] = None
    statement: List[str] = []
    in_fields = True

    def close() -> None:
        if dr is not None:
            dr.statement = " ".join(statement).strip()

    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        if doc is None:
            m = _H1_RE.match(line)
            if not m:
                issues.append(
                    Issue(
                        path,
                        number,
                        "the first line must be '# EL-CODE Title' or " "'# IF-CODE Title'",
                    )
                )
                return None, issues
            doc = DesignDoc(m.group(1), m.group(4).strip(), path)
            continue
        if line.startswith("#"):
            close()
            dr, statement, in_fields = None, [], False
            if m := _DR_RE.match(line):
                dr = DesignRequirement(m.group(1), m.group(4).strip(), number)
                doc.requirements.append(dr)
                if m.group(2) != doc.code:
                    issues.append(Issue(path, number, f"{dr.id} does not belong to {doc.id}"))
            elif line.startswith("# "):
                issues.append(Issue(path, number, "more than one '# ' heading in the file"))
            continue
        m = _FIELD_RE.match(line)
        if in_fields:
            allowed = ELEMENT_FIELDS if doc.is_element else INTERFACE_FIELDS
            if not m:
                issues.append(Issue(path, number, "expected '- **Field:** value' before sections"))
            elif m.group(1) not in allowed:
                issues.append(Issue(path, number, f"{doc.id}: unknown field '{m.group(1)}'"))
            else:
                doc.fields[m.group(1)] = m.group(2).strip()
            continue
        if dr is None:
            continue  # free sections: overview, views, allocation
        if m:
            if m.group(1) not in DR_FIELDS:
                issues.append(Issue(path, number, f"{dr.id}: unknown field '{m.group(1)}'"))
            elif m.group(1) in dr.fields:
                issues.append(Issue(path, number, f"{dr.id}: '{m.group(1)}' given twice"))
            else:
                dr.fields[m.group(1)] = m.group(2).strip()
        elif dr.fields:
            issues.append(
                Issue(path, number, f"{dr.id}: text after the fields; put the " "statement first")
            )
        else:
            statement.append(line.strip())
    close()
    if doc is None:
        issues.append(Issue(path, 1, "empty design document"))
    return doc, issues


def load_design(directory: Path) -> Tuple[List[DesignDoc], List]:
    """Every design document in ``directory``, with file-name problems."""
    from .core import Issue, slugify

    docs: List[DesignDoc] = []
    issues: List[Issue] = []
    if not directory.is_dir():
        return docs, issues
    paths = sorted(list(directory.glob("EL-*.md")) + list(directory.glob("IF-*.md")))
    for path in paths:
        doc, found = parse_design(path)
        issues += found
        if doc is None:
            continue
        docs.append(doc)
        m = _FILE_RE.match(path.name)
        if not m:
            issues.append(
                Issue(path, 1, "file name must be 'EL-CODE-<slug>.md' or " "'IF-CODE-<slug>.md'")
            )
        else:
            if m.group(1) != doc.id:
                issues.append(Issue(path, 1, f"file name does not match {doc.id}"))
            if m.group(2) != slugify(doc.title):
                issues.append(Issue(path, 1, f"file name should end '{slugify(doc.title)}.md'"))
    return docs, issues


def ancestors(element: str, by_id: Dict[str, DesignDoc]) -> List[str]:
    """The elements above ``element``, nearest first, stopping at a cycle."""
    out: List[str] = []
    current = by_id.get(element)
    while current is not None and current.parent and current.parent not in out:
        if current.parent == element:
            break
        out.append(current.parent)
        current = by_id.get(current.parent)
    return out


def check_design(directory: Path, graph) -> List:
    """Problems with the design documents: their format and the links between them."""
    from .core import Issue

    docs, issues = load_design(directory)
    by_id: Dict[str, DesignDoc] = {}
    codes: Dict[str, DesignDoc] = {}
    seen_dr: Dict[str, Path] = {}
    for doc in docs:
        if doc.id in by_id:
            issues.append(
                Issue(doc.path, 1, f"{doc.id} already defined in " f"{by_id[doc.id].path.name}")
            )
        elif doc.code in codes:
            issues.append(
                Issue(
                    doc.path,
                    1,
                    f"code {doc.code} is already used by "
                    f"{codes[doc.code].id}; each document needs its own code",
                )
            )
        by_id.setdefault(doc.id, doc)
        codes.setdefault(doc.code, doc)
    for doc in docs:
        fields = ELEMENT_FIELDS if doc.is_element else INTERFACE_FIELDS
        for name, required in fields.items():
            if required and name not in doc.fields:
                issues.append(Issue(doc.path, 1, f"{doc.id}: missing '{name}'"))
        if doc.is_element:
            level = doc.fields.get("Level")
            if level is not None and level not in LEVELS:
                issues.append(
                    Issue(doc.path, 1, f"{doc.id}: level must be one of " f"{', '.join(LEVELS)}")
                )
            if level == "System" and "Parent" in doc.fields:
                issues.append(Issue(doc.path, 1, f"{doc.id}: the System has no parent"))
            elif level in LEVELS[1:] and "Parent" not in doc.fields:
                issues.append(Issue(doc.path, 1, f"{doc.id}: a {level} names its parent"))
            elif "Parent" in doc.fields:
                parent = by_id.get(doc.parent or "")
                if parent is None or not parent.is_element:
                    issues.append(Issue(doc.path, 1, f"{doc.id}: parent must be a defined element"))
                elif doc.id in ancestors(doc.id, by_id) or doc.parent == doc.id:
                    issues.append(Issue(doc.path, 1, f"{doc.id}: its parents form a cycle"))
                elif parent.fields.get("Level") == "Component" and level == "Subsystem":
                    issues.append(
                        Issue(
                            doc.path, 1, f"{doc.id}: a Subsystem cannot sit inside " f"a Component"
                        )
                    )
        elif "Between" in doc.fields:
            if not doc.between:
                issues.append(Issue(doc.path, 1, f"{doc.id}: 'Between' names no element"))
            for el in doc.between:
                if el not in by_id or not by_id[el].is_element:
                    issues.append(Issue(doc.path, 1, f"{doc.id}: between undefined {el}"))
        for dr in doc.requirements:
            issues += _check_dr(doc, dr, graph, seen_dr)
    if docs:
        index = directory / INDEX_FILE
        rendered = render_design_index(docs, graph)
        if not index.is_file():
            issues.append(Issue(index, 1, "missing; run 'python -m tools.requirements index'"))
        elif index.read_text(encoding="utf-8") != rendered:
            issues.append(Issue(index, 1, "out of date; run 'python -m tools.requirements index'"))
    return issues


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


def _cell(text: str) -> str:
    return text.replace("|", "\\|")


def render_design_index(docs: List[DesignDoc], graph) -> str:
    """INDEX.md: the element tree, the interfaces, every design requirement, the derived ones,
    and the intent requirements no design requirement satisfies yet."""
    from .core import anchor

    by_id = {d.id: d for d in docs}
    elements = [d for d in docs if d.is_element]
    interfaces = [d for d in docs if not d.is_element]
    out = [
        "# Design index",
        "",
        "Every element and interface of the design, with its design requirements: what each",
        "satisfies or why it is derived, and how it will be verified. Generated by",
        "`python -m tools.requirements index`; do not edit by hand. The document kinds and their",
        "format are in [the design README](README.md).",
        "",
        "## Elements",
        "",
    ]

    def active(doc: DesignDoc) -> int:
        return sum(not r.retired for r in doc.requirements)

    def show(el: DesignDoc, depth: int) -> None:
        level, count = el.fields.get("Level", "?"), active(el)
        noun = "requirement" if count == 1 else "requirements"
        out.append(
            f"{'  ' * depth}- [{el.id} {el.title}]({el.path.name}) ({level}, {count} design "
            f"{noun}): {el.fields.get('Responsibility', '')}"
        )
        for child in elements:
            if child.parent == el.id and child is not el:
                show(child, depth + 1)

    for el in elements:
        if el.parent not in by_id:
            show(el, 0)
    if not elements:
        out.append("None yet.")
    out += ["", "## Interfaces", ""]
    if interfaces:
        out += ["| Interface | Between | Requirements |", "| --- | --- | --- |"]
        for i in interfaces:
            out.append(
                f"| [{i.id} {i.title}]({i.path.name}) | {_cell(i.fields.get('Between', ''))} "
                f"| {active(i)} |"
            )
    else:
        out.append("None yet.")
    out += ["", "## Design requirements", ""]
    derived = []
    for doc in docs:
        if not doc.requirements:
            continue
        out += [
            f"### [{doc.id} {doc.title}]({doc.path.name})",
            "",
            "| Requirement | Statement | Satisfies | Verification |",
            "| --- | --- | --- | --- |",
        ]
        for dr in doc.requirements:
            link = f"[{dr.id}]({doc.path.name}#{anchor(f'{dr.id} {dr.title}')})"
            if dr.retired:
                traced = "Retired"
            elif "Derived" in dr.fields:
                traced = "Derived"
                derived.append((dr, doc))
            else:
                traced = ", ".join(dr.ids("Satisfies")) or "—"
            out.append(
                f"| {link} {_cell(dr.title)} | {_cell(dr.statement)} | {traced} "
                f"| {dr.fields.get('Verification', '?')} |"
            )
        out.append("")
    out += ["## Derived requirements", ""]
    out.append(
        "Design requirements that no requirement above asks for. Review each against the "
        "intent it serves; a need it reveals there belongs in the intent domain."
    )
    out.append("")
    if derived:
        for dr, doc in derived:
            out.append(f"- [{dr.id} {dr.title}]({doc.path.name}): {dr.fields['Derived']}")
    else:
        out.append("None.")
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


def write_design_index(directory: Path, graph) -> Optional[Path]:
    docs, _ = load_design(directory)
    if not docs:
        return None
    path = directory / INDEX_FILE
    path.write_text(render_design_index(docs, graph), encoding="utf-8")
    return path

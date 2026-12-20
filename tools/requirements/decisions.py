"""Decision records: one file per decision, in ``docs/decisions/``.

Decisions are a domain of their own. A decision record captures one choice, its context, the
alternatives weighed, and its consequences, and says what it applies to: a whole domain, chosen
items, the trace above or below an item, or a neighborhood around one (see ``scope``). A
decision may name technologies, because choosing among them is often what it does; it states no
need of its own, because needs are requirements.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from .scope import ID_RE, resolve

STATUSES = ("Proposed", "Accepted", "Superseded", "Withdrawn")
FIELDS = {
    "Status": True,
    "Date": True,
    "Decided by": True,
    "Applies to": True,
    "Supersedes": False,
    "Superseded by": False,
}
SECTIONS = ("Context", "Decision", "Alternatives considered", "Consequences")
INDEX_FILE = "INDEX.md"

_H2_RE = re.compile(r"^## (.+)$")
_FIELD_RE = re.compile(r"^- \*\*([A-Za-z ]+):\*\* (.+)$")
_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


@dataclass
class Record:
    """A record kept one per file: '# ID Title', then '- **Field:** value' lines, then sections."""

    id: str
    title: str
    path: Path
    fields: Dict[str, str] = field(default_factory=dict)
    sections: List[str] = field(default_factory=list)

    def ids(self, name: str) -> List[str]:
        return ID_RE.findall(self.fields.get(name, ""))


Decision = Record


def decisions_dir(requirements_dir: Path) -> Path:
    """Where decision records live, next to the requirements: ``docs/decisions``."""
    return requirements_dir.parent / "decisions"


def parse_record(path: Path, prefix: str, fields: Dict[str, bool], label: str):
    """The record in ``path`` and the problems found reading it, for records whose IDs are
    ``<prefix>-NNNN`` and whose allowed fields are ``fields``."""
    from .core import Issue

    h1 = re.compile(rf"^# ({prefix}-\d{{4}}) (.+)$")
    issues: List[Issue] = []
    record: Optional[Record] = None
    in_fields = True
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        if record is None:
            m = h1.match(line)
            if not m:
                issues.append(
                    Issue(path, number, f"the first line must be '# {prefix}-NNNN Title'")
                )
                return None, issues
            record = Record(m.group(1), m.group(2).strip(), path)
            continue
        if m := _H2_RE.match(line):
            in_fields = False
            record.sections.append(m.group(1).strip())
            continue
        if in_fields:
            m = _FIELD_RE.match(line)
            if not m:
                issues.append(Issue(path, number, "expected '- **Field:** value' before sections"))
            elif m.group(1) not in fields:
                issues.append(Issue(path, number, f"unknown field '{m.group(1)}'"))
            else:
                record.fields[m.group(1)] = m.group(2).strip()
    if record is None:
        issues.append(Issue(path, 1, f"empty {label} record"))
    return record, issues


def parse_decision(path: Path) -> Tuple[Optional[Record], List]:
    return parse_record(path, "DEC", FIELDS, "decision")


def load_records(directory: Path, prefix: str, fields: Dict[str, bool], label: str):
    """Every ``<prefix>-NNNN-<slug>.md`` record in ``directory``, with file-name problems."""
    from .core import Issue, slugify

    records: List[Record] = []
    issues: List[Issue] = []
    if not directory.is_dir():
        return records, issues
    file_re = re.compile(rf"^{prefix}-(\d{{4}})-([a-z0-9-]+)\.md$")
    for path in sorted(directory.glob(f"{prefix}-*.md")):
        record, found = parse_record(path, prefix, fields, label)
        issues += found
        if record is None:
            continue
        records.append(record)
        m = file_re.match(path.name)
        if not m:
            issues.append(Issue(path, 1, f"file name must be '{prefix}-NNNN-<slug>.md'"))
        else:
            if f"{prefix}-" + m.group(1) != record.id:
                issues.append(Issue(path, 1, f"file name does not match {record.id}"))
            if m.group(2) != slugify(record.title):
                issues.append(Issue(path, 1, f"file name should end '{slugify(record.title)}.md'"))
    return records, issues


def load_decisions(directory: Path) -> Tuple[List[Record], List]:
    return load_records(directory, "DEC", FIELDS, "decision")


def check_scope(record: Record, graph, issues: List) -> None:
    """Report a record's 'Applies to' that cannot be read or names undefined items."""
    from .core import Issue

    if "Applies to" in record.fields:
        for problem in resolve(record.fields["Applies to"], graph)[1]:
            issues.append(Issue(record.path, 1, f"{record.id}: Applies to: {problem}"))


def check_decisions(directory: Path, graph) -> List:
    """Problems with the decision records."""
    from .core import Issue

    decisions, issues = load_decisions(directory)
    by_id: Dict[str, Decision] = {}
    for d in decisions:
        if d.id in by_id:
            issues.append(Issue(d.path, 1, f"{d.id} already defined in {by_id[d.id].path.name}"))
        by_id.setdefault(d.id, d)
    for d in decisions:
        for name, required in FIELDS.items():
            if required and name not in d.fields:
                issues.append(Issue(d.path, 1, f"{d.id}: missing '{name}'"))
        if d.fields.get("Status", STATUSES[0]) not in STATUSES:
            issues.append(Issue(d.path, 1, f"{d.id}: status must be one of {', '.join(STATUSES)}"))
        if "Date" in d.fields and not _DATE_RE.match(d.fields["Date"]):
            issues.append(Issue(d.path, 1, f"{d.id}: date must read YYYY-MM-DD"))
        check_scope(d, graph, issues)
        for section in SECTIONS:
            if section not in d.sections:
                issues.append(Issue(d.path, 1, f"{d.id}: missing section '## {section}'"))
        for ref in d.ids("Supersedes"):
            other = by_id.get(ref)
            if other is None:
                issues.append(Issue(d.path, 1, f"{d.id}: supersedes undefined {ref}"))
            elif d.id not in other.ids("Superseded by"):
                issues.append(Issue(d.path, 1, f"{ref} does not say it is superseded by {d.id}"))
        for ref in d.ids("Superseded by"):
            other = by_id.get(ref)
            if other is None:
                issues.append(Issue(d.path, 1, f"{d.id}: superseded by undefined {ref}"))
            elif d.id not in other.ids("Supersedes"):
                issues.append(Issue(d.path, 1, f"{ref} does not say it supersedes {d.id}"))
        superseded = bool(d.ids("Superseded by"))
        if superseded != (d.fields.get("Status") == "Superseded"):
            issues.append(
                Issue(d.path, 1, f"{d.id}: status Superseded goes with a 'Superseded by' field")
            )
    if decisions:
        index = directory / INDEX_FILE
        if not index.is_file():
            issues.append(Issue(index, 1, "missing; run 'python -m tools.requirements index'"))
        elif index.read_text(encoding="utf-8") != render_decision_index(decisions, graph):
            issues.append(Issue(index, 1, "out of date; run 'python -m tools.requirements index'"))
    return issues


def scope_cell(record: Record, graph) -> str:
    """'Applies to' for an index table, with how many items it names."""
    text = record.fields.get("Applies to", "?")
    count = len(resolve(text, graph)[0]) if "Applies to" in record.fields else 0
    return text.replace("|", "\\|") + f" ({count})"


def render_decision_index(decisions: List[Decision], graph) -> str:
    out = [
        "# Decision index",
        "",
        "One record per decision, each with what it applies to and, in brackets, how many items",
        "that names today. Generated by `python -m tools.requirements index`; do not edit by",
        "hand. The format is in [the decisions README](README.md).",
        "",
        "| Decision | Status | Applies to |",
        "| --- | --- | --- |",
    ]
    for d in decisions:
        out.append(
            f"| [{d.id} {d.title}]({d.path.name}) | {d.fields.get('Status', '?')} "
            f"| {scope_cell(d, graph)} |"
        )
    return "\n".join(out) + "\n"


def write_decision_index(directory: Path, graph) -> Optional[Path]:
    decisions, _ = load_decisions(directory)
    if not decisions:
        return None
    path = directory / INDEX_FILE
    path.write_text(render_decision_index(decisions, graph), encoding="utf-8")
    return path

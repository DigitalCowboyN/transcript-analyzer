"""Policies: rules that apply to a scope of items, one file per policy, in ``docs/policies/``.

Policies are a domain of their own. A policy names what it applies to, in the same terms a
decision does (a domain, chosen items, a trace, a neighborhood; see ``scope``); the check that
finds violations; its mode, ``Warn`` (report and pass) or ``Block`` (fail); its status, Active
or Retired; and the decisions it rests on. The rule itself is prose for people; the check is
code, named in ``CHECKS`` below. A check looks everywhere; the policy keeps only what it finds
inside its scope, so one check can serve several policies with different scopes.
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Callable, Dict, List, Tuple

from .decisions import Record, check_scope, decisions_dir, load_decisions, load_records, scope_cell
from .scope import ID_RE, resolve

MODES = ("Warn", "Block")
STATUSES = ("Active", "Retired")
FIELDS = {
    "Applies to": True,
    "Mode": True,
    "Check": True,
    "Status": True,
    "Rests on": False,
    "Date": True,
}
SECTIONS = ("Rule", "Why", "What it flags", "How to resolve")
INDEX_FILE = "INDEX.md"

_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
_FIELD_LINE_RE = re.compile(r"^- \*\*[A-Za-z ]+:\*\* ")
_REQUIREMENT_ID_RE = re.compile(r"^(?:REQ|DR)-")
_NEED_RE = re.compile(r"\b(shall|must)\b", re.IGNORECASE)
_DR_HEADING_RE = re.compile(r"^## DR-[A-Z][A-Z0-9]*-\d{3} ")
# A sentence ends at ., !, or ? followed by a space or the end, so "REQ-02.5.1" stays whole.
_SENTENCE_RE = re.compile(r".+?(?:[.!?]+(?=\s|$)|$)")


def policies_dir(requirements_dir: Path) -> Path:
    """Where policy records live, next to the requirements: ``docs/policies``."""
    return requirements_dir.parent / "policies"


# ---- checks: each looks at every item's file; the policy's scope picks what is reported ------


def _solution_terms(req_dir: Path, graph) -> List:
    """Solution terms and code, in any line of a file, Source lines included."""
    from .core import _lint_terms, load_matcher

    matcher = load_matcher(req_dir)
    issues = []
    for path in graph.files():
        issues += _lint_terms(path, matcher)
    return issues


def _refers_only_to_intent(req_dir: Path, graph) -> List:
    """References to any item outside the intent domain."""
    from .core import Issue

    issues = []
    for path in graph.files():
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if line.startswith("#"):
                continue
            for ref in ID_RE.findall(line):
                domain = graph.items[ref][0] if ref in graph.items else None
                if domain is None and ref.startswith(("CAP-", "UC-", "REQ-")):
                    domain = "Intent"
                if domain != "Intent":
                    issues.append(
                        Issue(
                            path,
                            number,
                            f"refers to {ref} ({domain or 'outside intent'}); "
                            "state the need in its own words",
                        )
                    )
    return issues


def _paragraphs(path: Path):
    """[(line number, text)] for each paragraph, bullet, or table row of a record's sections,
    skipping the title, the fields, headings, code blocks, and design requirements."""
    paragraph: List[Tuple[int, str]] = []
    in_sections = in_code = in_requirement = False
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if line.startswith("```"):
            in_code = not in_code
            if paragraph:
                yield paragraph
                paragraph = []
            continue
        if line.startswith("#"):
            in_sections = in_sections or line.startswith("## ")
            in_requirement = bool(_DR_HEADING_RE.match(line))
        if not in_sections or in_code or in_requirement:
            continue
        starts_new = line.startswith(("#", "- ", "* ", "|")) or re.match(r"^\d+\. ", line)
        if not line.strip() or starts_new:
            if paragraph:
                yield paragraph
            paragraph = []
            if not line.strip() or line.startswith("#"):
                continue
        paragraph.append((number, line.strip()))
    if paragraph:
        yield paragraph


def _sentences(paragraph: List[Tuple[int, str]]):
    """(line number, sentence) for each sentence of a paragraph that may wrap over lines."""
    text, starts = "", []
    for number, line in paragraph:
        starts.append((len(text), number))
        text += line + " "
    for m in _SENTENCE_RE.finditer(text):
        sentence = m.group(0).strip()
        if not sentence:
            continue
        offset = m.start() + (len(m.group(0)) - len(m.group(0).lstrip()))
        number = [n for start, n in starts if start <= offset][-1]
        yield number, sentence


def _needs_cite_requirements(req_dir: Path, graph) -> List:
    """Sentences outside requirements that say what must or shall be without citing the
    requirement (REQ or DR) the need comes from. Looks at decision, policy, and design records,
    skipping design requirements themselves."""
    from .core import Issue

    issues = []
    for path in graph.files("Decisions") + graph.files("Policies") + graph.files("Design"):
        for paragraph in _paragraphs(path):
            for number, sentence in _sentences(paragraph):
                cited = any(_REQUIREMENT_ID_RE.match(i) for i in ID_RE.findall(sentence))
                if _NEED_RE.search(sentence) and not cited:
                    issues.append(
                        Issue(
                            path,
                            number,
                            f"states a need no requirement holds: '{sentence[:70]}'; "
                            "add the requirement or cite it",
                        )
                    )
    return issues


def _no_code_blocks(req_dir: Path, graph) -> List:
    """Blocks of code in any record."""
    from .core import Issue

    issues = []
    for path in graph.files():
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if line.startswith("```"):
                issues.append(Issue(path, number, "code block; link to the code or a plan instead"))
                break
    return issues


def _design_traces_up(req_dir: Path, graph) -> List:
    """Design requirements that trace to nothing, or that satisfy a design requirement of a
    record that does not cover their own: one about an element they are not about or inside,
    or a crosscutting concept whose scope leaves them out."""
    from .core import Issue
    from .design import covers, design_dir, load_design

    docs, _ = load_design(design_dir(req_dir))
    by_id = {d.id: d for d in docs}
    owner = {dr.id: d for d in docs for dr in d.requirements}
    issues = []
    for doc in docs:
        for dr in doc.requirements:
            if dr.retired:
                continue
            if "Satisfies" not in dr.fields and "Derived" not in dr.fields:
                issues.append(
                    Issue(
                        doc.path,
                        dr.line,
                        f"{dr.id} traces to nothing; name what it satisfies, or mark it Derived "
                        "with the reason",
                    )
                )
            for ref in dr.ids("Satisfies"):
                source = owner.get(ref)
                if source is not None and not covers(source, doc, by_id, graph):
                    issues.append(
                        Issue(
                            doc.path,
                            dr.line,
                            f"{dr.id} satisfies {ref} of {source.id}, which does not cover "
                            f"{doc.id}; satisfy the requirement it flows from",
                        )
                    )
    return issues


_DRAWN_RE = re.compile(r"^(?:```|~~~)\s*(?:mermaid|dot|graphviz|d2)\b", re.IGNORECASE)
_IMAGE_RE = re.compile(r"!\[[^\]]*\]\([^)]+\.(?:png|jpe?g|gif|svg|webp)\)", re.IGNORECASE)


def _views_from_records(req_dir: Path, graph) -> List:
    """Pictures of the design drawn or pasted by hand into a record, rather than a view's map
    written from the records."""
    from .core import Issue
    from .design import MAP_END, MAP_START

    issues = []
    for path in graph.files():
        drawn = False
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if line.strip() in (MAP_START, MAP_END):
                drawn = line.strip() == MAP_START
            elif not drawn and (_DRAWN_RE.match(line.strip()) or _IMAGE_RE.search(line)):
                issues.append(
                    Issue(
                        path,
                        number,
                        "picture drawn by hand; record what it shows and let a view map it",
                    )
                )
    return issues


def _rests_on_decision(req_dir: Path, graph) -> List:
    """Active policies that rest on no accepted decision."""
    from .core import Issue

    decisions = {d.id: d for d in load_decisions(decisions_dir(req_dir))[0]}
    issues = []
    for p in load_policies(policies_dir(req_dir))[0]:
        if p.fields.get("Status") != "Active":
            continue
        grounds = [i for i in p.ids("Rests on") if i.startswith("DEC-")]
        if not grounds:
            issues.append(Issue(p.path, 1, f"{p.id} rests on no decision; name the one it serves"))
        for ref in grounds:
            d = decisions.get(ref)
            if d is None:
                continue  # reported as an error with the policy's fields
            status = d.fields.get("Status")
            if status == "Superseded":
                later = ", ".join(d.ids("Superseded by"))
                issues.append(
                    Issue(p.path, 1, f"{p.id} rests on {ref}, superseded by {later}; rest on that")
                )
            elif status != "Accepted":
                issues.append(Issue(p.path, 1, f"{p.id} rests on {ref}, which is {status}"))
    return issues


CHECKS: Dict[str, Callable[[Path, object], List]] = {
    "solution-terms": _solution_terms,
    "refers-only-to-intent": _refers_only_to_intent,
    "needs-cite-requirements": _needs_cite_requirements,
    "no-code-blocks": _no_code_blocks,
    "design-traces-up": _design_traces_up,
    "views-from-records": _views_from_records,
    "rests-on-decision": _rests_on_decision,
}


# ---- policy records ---------------------------------------------------------------------------


def load_policies(directory: Path) -> Tuple[List[Record], List]:
    return load_records(directory, "POL", FIELDS, "policy")


def check_policies(req_dir: Path, graph) -> List:
    """Problems with the policy records, then each active policy's violations within its scope,
    at its mode's severity."""
    from .core import Issue

    directory = policies_dir(req_dir)
    policies, issues = load_policies(directory)
    decision_ids = {i for i, (d, _, _) in graph.items.items() if d == "Decisions"}
    seen: Dict[str, Record] = {}
    for p in policies:
        if p.id in seen:
            issues.append(Issue(p.path, 1, f"{p.id} already defined in {seen[p.id].path.name}"))
        seen.setdefault(p.id, p)
        for name, required in FIELDS.items():
            if required and name not in p.fields:
                issues.append(Issue(p.path, 1, f"{p.id}: missing '{name}'"))
        for section in SECTIONS:
            if section not in p.sections:
                issues.append(Issue(p.path, 1, f"{p.id}: missing section '## {section}'"))
        mode, name, status = (p.fields.get(k) for k in ("Mode", "Check", "Status"))
        if mode is not None and mode not in MODES:
            issues.append(Issue(p.path, 1, f"{p.id}: mode must be one of {', '.join(MODES)}"))
        if status is not None and status not in STATUSES:
            issues.append(Issue(p.path, 1, f"{p.id}: status must be one of {', '.join(STATUSES)}"))
        if "Date" in p.fields and not _DATE_RE.match(p.fields["Date"]):
            issues.append(Issue(p.path, 1, f"{p.id}: date must read YYYY-MM-DD"))
        check_scope(p, graph, issues)
        if "Rests on" in p.fields and not p.ids("Rests on"):
            issues.append(Issue(p.path, 1, f"{p.id}: 'Rests on' names no decision"))
        for ref in p.ids("Rests on"):
            if ref not in decision_ids:
                issues.append(Issue(p.path, 1, f"{p.id}: rests on undefined decision {ref}"))
        if status == "Active" and name is not None and name not in CHECKS:
            issues.append(
                Issue(p.path, 1, f"{p.id}: unknown check '{name}'; known: {', '.join(CHECKS)}")
            )
    if policies:
        index = directory / INDEX_FILE
        if not index.is_file():
            issues.append(Issue(index, 1, "missing; run 'python -m tools.requirements index'"))
        elif index.read_text(encoding="utf-8") != render_policy_index(policies, graph):
            issues.append(Issue(index, 1, "out of date; run 'python -m tools.requirements index'"))
    for p in seen.values():
        name, mode = p.fields.get("Check"), p.fields.get("Mode")
        if p.fields.get("Status") != "Active" or name not in CHECKS or mode not in MODES:
            continue
        scope, problems = resolve(p.fields.get("Applies to", ""), graph)
        if problems:
            continue  # reported above; a scope that cannot be read applies to nothing
        severity = "warning" if mode == "Warn" else "error"
        for found in CHECKS[name](req_dir, graph):
            item = graph.locate(found.path, found.line)
            if item is None or item in scope:
                issues.append(Issue(found.path, found.line, f"{p.id}: {found.message}", severity))
    return issues


def render_policy_index(policies: List[Record], graph) -> str:
    out = [
        "# Policy index",
        "",
        "One record per policy: what it applies to (with how many items that names today), its",
        "mode (`Warn` reports a violation and passes, `Block` fails the check), and the check",
        "that finds violations. Generated by `python -m tools.requirements index`; do not edit by",
        "hand. The format is in [the policies README](README.md).",
        "",
        "| Policy | Status | Mode | Applies to | Check | Rests on |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for p in policies:
        rests = ", ".join(p.ids("Rests on")) or "—"
        out.append(
            f"| [{p.id} {p.title}]({p.path.name}) | {p.fields.get('Status', '?')} "
            f"| {p.fields.get('Mode', '?')} | {scope_cell(p, graph)} "
            f"| {p.fields.get('Check', '?')} | {rests} |"
        )
    return "\n".join(out) + "\n"


def write_policy_index(directory: Path, graph):
    policies, _ = load_policies(directory)
    if not policies:
        return None
    path = directory / INDEX_FILE
    path.write_text(render_policy_index(policies, graph), encoding="utf-8")
    return path

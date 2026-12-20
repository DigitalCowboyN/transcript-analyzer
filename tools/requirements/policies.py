"""Policies: rules on what each domain's records may contain, one file per policy.

A policy lives in ``docs/policies/POL-NNNN-<slug>.md``. It names the domain it governs, the
check that finds violations, and its mode: ``Warn`` reports a violation and lets the check pass;
``Block`` makes the check fail. The rule itself is prose for people; the check is code, named
in ``CHECKS`` below, so a project chooses which rules apply and how strictly, but not how a rule
is found.
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Callable, Dict, List, Tuple

from .decisions import Record, decisions_dir, load_decisions, load_records

DOMAINS = ("Intent", "Design")
MODES = ("Warn", "Block")
FIELDS = {
    "Domain": True,
    "Applies to": True,
    "Mode": True,
    "Check": True,
    "Decided by": True,
    "Date": True,
}
SECTIONS = ("Rule", "Why", "What it flags", "How to resolve")
INDEX_FILE = "INDEX.md"

_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
_DESIGN_ID_RE = re.compile(
    r"(?<![\w-])(DEC-\d{4}|SR-\d{3}|CR-[A-Za-z0-9]+(?:-[A-Za-z0-9]+)*-\d{3})\b"
)
_INTENT_ID_RE = re.compile(r"(?<![\w-])(?:CAP-\d{2}|UC-\d{2}\.\d+|REQ-\d{2}\.\d+\.\d+)(?![\w.]*\d)")
_REQ_ID_RE = re.compile(r"(?<![\w-])REQ-\d{2}\.\d+\.\d+(?![\w.]*\d)")
_NEED_RE = re.compile(r"\b(shall|must)\b", re.IGNORECASE)
# A sentence ends at ., !, or ? followed by a space or the end, so "REQ-02.5.1" stays whole.
_SENTENCE_RE = re.compile(r".+?(?:[.!?]+(?=\s|$)|$)")


def policies_dir(requirements_dir: Path) -> Path:
    """Where policy records live, next to the requirements: ``docs/policies``."""
    return requirements_dir.parent / "policies"


# ---- checks -----------------------------------------------------------------------------------


def _intent_solution_terms(req_dir: Path) -> List:
    """Capability files name no solution: no solution term and no code, Source lines included."""
    from .core import _lint_terms, load_matcher

    matcher = load_matcher(req_dir)
    issues = []
    for path in sorted(req_dir.glob("CAP-*.md")):
        issues += _lint_terms(path, matcher)
    return issues


def _intent_no_design_references(req_dir: Path) -> List:
    """Capability files never refer to design records: intent must stand without design."""
    from .core import Issue

    issues = []
    for path in sorted(req_dir.glob("CAP-*.md")):
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            for ref in _DESIGN_ID_RE.findall(line):
                issues.append(
                    Issue(path, number, f"refers to design record {ref}; state the need instead")
                )
    return issues


def _paragraphs(path: Path):
    """(first line, [(line number, text)]) for each paragraph, bullet, or table row of a record's
    sections, skipping the title, the fields, headings, and code blocks."""
    paragraph: List[Tuple[int, str]] = []
    in_sections = in_code = False
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if line.startswith("```"):
            in_code = not in_code
            if paragraph:
                yield paragraph
                paragraph = []
            continue
        if line.startswith("## "):
            in_sections = True
        if not in_sections or in_code:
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


def _design_needs_cite_requirements(req_dir: Path) -> List:
    """Decision records state no need of their own: a sentence that says what must or shall be
    names the requirement it comes from, and every record satisfies at least one requirement."""
    from .core import Issue

    decisions, _ = load_decisions(decisions_dir(req_dir))
    issues = []
    for d in decisions:
        if d.ids("Satisfies") and not any(_REQ_ID_RE.match(i) for i in d.ids("Satisfies")):
            issues.append(
                Issue(
                    d.path, 1, f"{d.id}: satisfies no requirement, only use cases or capabilities"
                )
            )
        for paragraph in _paragraphs(d.path):
            for number, sentence in _sentences(paragraph):
                if _NEED_RE.search(sentence) and not _INTENT_ID_RE.search(sentence):
                    issues.append(
                        Issue(
                            d.path,
                            number,
                            f"{d.id}: states a need no requirement holds: "
                            f"'{sentence[:70]}'; add the requirement or cite it",
                        )
                    )
    return issues


def _design_holds_no_code(req_dir: Path) -> List:
    """Decision records hold decisions, not implementation: no blocks of code."""
    from .core import Issue

    decisions, _ = load_decisions(decisions_dir(req_dir))
    issues = []
    for d in decisions:
        for number, line in enumerate(d.path.read_text(encoding="utf-8").splitlines(), 1):
            if line.startswith("```"):
                issues.append(
                    Issue(d.path, number, f"{d.id}: code block; link to the code or a plan instead")
                )
                break
    return issues


CHECKS: Dict[str, Tuple[str, Callable[[Path], List]]] = {
    "intent-solution-terms": ("Intent", _intent_solution_terms),
    "intent-no-design-references": ("Intent", _intent_no_design_references),
    "design-needs-cite-requirements": ("Design", _design_needs_cite_requirements),
    "design-holds-no-code": ("Design", _design_holds_no_code),
}


# ---- policy records ---------------------------------------------------------------------------


def load_policies(directory: Path) -> Tuple[List[Record], List]:
    return load_records(directory, "POL", FIELDS, "policy")


def check_policies(req_dir: Path) -> List:
    """Problems with the policy records, then each policy's violations at its mode's severity."""
    from .core import Issue

    directory = policies_dir(req_dir)
    policies, issues = load_policies(directory)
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
        domain, mode, name = (p.fields.get(k) for k in ("Domain", "Mode", "Check"))
        if domain is not None and domain not in DOMAINS:
            issues.append(Issue(p.path, 1, f"{p.id}: domain must be one of {', '.join(DOMAINS)}"))
        if mode is not None and mode not in MODES:
            issues.append(Issue(p.path, 1, f"{p.id}: mode must be one of {', '.join(MODES)}"))
        if "Date" in p.fields and not _DATE_RE.match(p.fields["Date"]):
            issues.append(Issue(p.path, 1, f"{p.id}: date must read YYYY-MM-DD"))
        if name is not None and name not in CHECKS:
            issues.append(
                Issue(p.path, 1, f"{p.id}: unknown check '{name}'; known: {', '.join(CHECKS)}")
            )
        elif name is not None and domain in DOMAINS and CHECKS[name][0] != domain:
            issues.append(
                Issue(p.path, 1, f"{p.id}: check '{name}' is for the {CHECKS[name][0]} domain")
            )
    if policies:
        index = directory / INDEX_FILE
        if not index.is_file():
            issues.append(Issue(index, 1, "missing; run 'python -m tools.requirements index'"))
        elif index.read_text(encoding="utf-8") != render_policy_index(policies):
            issues.append(Issue(index, 1, "out of date; run 'python -m tools.requirements index'"))
    for p in seen.values():
        name, mode = p.fields.get("Check"), p.fields.get("Mode")
        if name not in CHECKS or mode not in MODES:
            continue
        severity = "warning" if mode == "Warn" else "error"
        for found in CHECKS[name][1](req_dir):
            issues.append(Issue(found.path, found.line, f"{p.id}: {found.message}", severity))
    return issues


def render_policy_index(policies: List[Record]) -> str:
    out = [
        "# Policy index",
        "",
        "One record per policy on what a domain's records may contain. `Warn` reports a",
        "violation and lets the check pass; `Block` fails the check. Generated by",
        "`python -m tools.requirements index`; do not edit by hand. The format is in",
        "[the policies README](README.md).",
        "",
        "| Policy | Domain | Mode | Check |",
        "| --- | --- | --- | --- |",
    ]
    for p in policies:
        out.append(
            f"| [{p.id} {p.title}]({p.path.name}) | {p.fields.get('Domain', '?')} "
            f"| {p.fields.get('Mode', '?')} | {p.fields.get('Check', '?')} |"
        )
    return "\n".join(out) + "\n"


def write_policy_index(directory: Path):
    policies, _ = load_policies(directory)
    if not policies:
        return None
    path = directory / INDEX_FILE
    path.write_text(render_policy_index(policies), encoding="utf-8")
    return path

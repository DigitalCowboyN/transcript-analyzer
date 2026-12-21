"""Parse and check the capability → use case → requirement documents.

The documents in ``docs/requirements/`` are the source of truth; nothing here generates them.
See ``docs/requirements/README.md`` for the format this module enforces.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional, Tuple

DEFAULT_DIR = Path("docs/requirements")
INDEX_FILE = "INDEX.md"

PRIORITIES = ("Must", "Should", "Could")
STATUSES = ("retired",)
UC_FIELDS = {"Actor": True, "Goal": True, "Outcome": True, "Scope": False}
REQ_FIELDS = {
    "Rationale": False,
    "Acceptance": True,
    "Priority": True,
    "Source": True,
    "Status": False,
}

# Words that commit to a solution. Requirements say what, design says how. Matching is on whole
# words, ignoring case, except the acronyms, which are matched as capitals only so that ordinary
# words ("the rest", "said") are not caught. A project adds its own terms in TERMS_FILE.
SOLUTION_TERMS = (
    "llm",
    "llms",
    "gpt",
    "chatgpt",
    "claude",
    "anthropic",
    "openai",
    "gemini",
    "artificial intelligence",
    "machine learning",
    "neural",
    "model",
    "models",
    "prompt",
    "prompts",
    "embedding",
    "embeddings",
    "vector",
    "vectors",
    "token",
    "tokens",
    "fine-tune",
    "fine-tuning",
    "retrieval-augmented",
    "database",
    "databases",
    "sql",
    "neo4j",
    "graph database",
    "eventstore",
    "eventstoredb",
    "event store",
    "event log",
    "redis",
    "celery",
    "cache",
    "schema",
    "json",
    "yaml",
    "markdown",
    "csv",
    "xml",
    "html",
    "pdf",
    "docx",
    "endpoint",
    "endpoints",
    "webhook",
    "websocket",
    "screen",
    "screens",
    "button",
    "click",
    "browser",
    "web",
    "dashboard",
    "workbench",
    "gallery",
    "frontend",
    "backend",
    "command line",
    "email",
    "slack",
    "server",
    "servers",
    "docker",
    "kubernetes",
    "cloud",
    "python",
    "rust",
    "rattle",
    "react",
    "javascript",
    "typescript",
    "spacy",
    "fastapi",
    "microservice",
    "microservices",
    "uuid",
    "hash",
    "regex",
    "plugin",
    "plugins",
    "plug-in",
    "headless",
)
SOLUTION_ACRONYMS = (
    "AI",
    "API",
    "APIs",
    "UI",
    "GUI",
    "CLI",
    "REST",
    "HTTP",
    "HTTPS",
    "URL",
    "SSE",
    "DB",
    "RAG",
)

TERMS_FILE = "solution-terms.txt"

_CAP_FILE_RE = re.compile(r"^CAP-(\d{2})-([a-z0-9-]+)\.md$")
_H1_RE = re.compile(r"^# (CAP-(\d{2})) (.+)$")
_H2_RE = re.compile(r"^## (UC-(\d{2})\.(\d+)) (.+)$")
_H3_RE = re.compile(r"^### (REQ-(\d{2})\.(\d+)\.(\d+)) (.+)$")
_FIELD_RE = re.compile(r"^- \*\*([A-Za-z]+):\*\* (.+)$")
_SCOPE_RE = re.compile(r"^Open \((OQ-\d+)\)$")
# Fields whose references are checked with their record, so the general scan skips them.
_LINK_FIELD_RE = re.compile(
    r"^- \*\*(?:Applies to|Supersedes|Superseded by|Rests on|Satisfies|Parent|Provided by|Used by"
    r"|Carries|Owner|Relates to|Realizes|Of|Hosts):\*\* "
)
_SOURCE_RE = re.compile(r"^(\*\*Sources\.\*\*|- \*\*Source:\*\*)")
# Names of records in the old project, such as CAP:serve-workbench-and-gallery, are references,
# not content, and are skipped when Source lines are checked.
_OLD_RECORD_RE = re.compile(r"\b(?:CAP|UC):[a-z0-9-]+")
_TBD_RE = re.compile(r"\bTBD\b")


@dataclass
class Issue:
    path: Path
    line: int
    message: str
    severity: str = "error"  # or "warning", from a policy in Warn mode

    def __str__(self) -> str:
        prefix = "warning: " if self.severity == "warning" else ""
        return f"{self.path}:{self.line}: {prefix}{self.message}"


@dataclass
class Requirement:
    id: str
    title: str
    line: int
    statement: str = ""
    fields: Dict[str, str] = field(default_factory=dict)

    @property
    def retired(self) -> bool:
        return self.fields.get("Status") == "retired"


@dataclass
class UseCase:
    id: str
    title: str
    line: int
    fields: Dict[str, str] = field(default_factory=dict)
    requirements: List[Requirement] = field(default_factory=list)


@dataclass
class Capability:
    id: str
    title: str
    path: Path
    intent: bool = False
    sources: bool = False
    intent_text: str = ""
    use_cases: List[UseCase] = field(default_factory=list)


@dataclass
class Readme:
    actors: List[str]
    open_questions: List[str]
    capabilities: List[Tuple[str, str, str, int]]  # (id, link target, title, line)


def slugify(title: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")


class TermMatcher:
    """Finds solution-specific terms: words in any case, acronyms in capitals only."""

    def __init__(self, words=SOLUTION_TERMS, acronyms=SOLUTION_ACRONYMS):
        self.words = re.compile(_alternation(words), re.I)
        self.acronyms = re.compile(_alternation(acronyms))

    def find(self, text: str) -> List[str]:
        found = [(m.start(), m.group(1)) for m in self.words.finditer(text)]
        found += [(m.start(), m.group(1)) for m in self.acronyms.finditer(text)]
        return [term for _, term in sorted(found)]


def _alternation(terms) -> str:
    longest_first = sorted(set(terms), key=len, reverse=True)
    return r"(?<![\w-])(" + "|".join(re.escape(t) for t in longest_first) + r")(?![\w-])"


def load_matcher(directory: Path) -> TermMatcher:
    """The default terms plus the project's own, one per line in ``TERMS_FILE``.

    A line in capitals ("CI") is matched in capitals only; any other line in any case. Blank
    lines and lines starting with ``#`` are ignored. There is no way to allow a default term:
    solution-specific content belongs in decision records, never in requirements.
    """
    words, acronyms = list(SOLUTION_TERMS), list(SOLUTION_ACRONYMS)
    path = directory / TERMS_FILE
    if path.is_file():
        for line in path.read_text(encoding="utf-8").splitlines():
            term = line.strip()
            if term and not term.startswith("#"):
                (acronyms if term.isupper() else words).append(term)
    return TermMatcher(words, acronyms)


_DEFAULT_MATCHER = TermMatcher()


def solution_terms(text: str, matcher: TermMatcher = _DEFAULT_MATCHER) -> List[str]:
    """Return the solution-specific terms in ``text``, in order of appearance."""
    return matcher.find(text)


def _table_rows(lines: List[str], heading: str) -> List[Tuple[int, List[str]]]:
    """Rows (line number, cells) of the first table under ``## heading``, header excluded."""
    rows: List[Tuple[int, List[str]]] = []
    inside = False
    for number, line in enumerate(lines, 1):
        if line.startswith("## "):
            if inside:
                break
            inside = line[3:].strip() == heading
            continue
        if inside and line.startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if all(re.fullmatch(r":?-+:?", c) for c in cells):
                continue
            rows.append((number, cells))
    return rows[1:]  # drop the header row


def parse_readme(path: Path) -> Readme:
    lines = path.read_text(encoding="utf-8").splitlines()
    actors = [cells[0] for _, cells in _table_rows(lines, "Actors")]
    questions = [cells[0] for _, cells in _table_rows(lines, "Open questions")]
    capabilities = []
    for number, cells in _table_rows(lines, "Capabilities"):
        m = re.fullmatch(r"\[(CAP-\d{2})\]\(([^)]+)\)", cells[0])
        if m and len(cells) >= 2:
            capabilities.append((m.group(1), m.group(2), cells[1], number))
        else:
            capabilities.append(("", "", cells[0], number))
    return Readme(actors, questions, capabilities)


def parse_capability(path: Path) -> Tuple[Optional[Capability], List[Issue]]:
    """Parse one ``CAP-NN-<slug>.md`` file, reporting format problems as issues."""
    issues: List[Issue] = []

    def issue(line: int, message: str) -> None:
        issues.append(Issue(path, line, message))

    lines = path.read_text(encoding="utf-8").splitlines()
    cap: Optional[Capability] = None
    uc: Optional[UseCase] = None
    req: Optional[Requirement] = None
    statement: List[str] = []

    def close_requirement() -> None:
        if req is not None:
            req.statement = " ".join(statement).strip()

    in_intent = False  # the Intent paragraph may run over several lines
    for number, line in enumerate(lines, 1):
        if not line.strip():
            in_intent = False
            continue
        if line.startswith("#"):
            close_requirement()
            statement = []
            if m := _H1_RE.match(line):
                if cap is not None:
                    issue(number, "more than one capability heading in the file")
                    continue
                cap = Capability(m.group(1), m.group(3).strip(), path)
                uc, req = None, None
                continue
            if cap is None:
                issue(number, "the first heading must be '# CAP-NN Title'")
                continue
            if m := _H2_RE.match(line):
                if m.group(2) != cap.id[4:]:
                    issue(number, f"{m.group(1)} does not belong to {cap.id}")
                uc = UseCase(m.group(1), m.group(4).strip(), number)
                cap.use_cases.append(uc)
                req = None
                continue
            if m := _H3_RE.match(line):
                if uc is None:
                    issue(number, f"{m.group(1)} comes before any use case")
                    continue
                if m.group(1).rsplit(".", 1)[0] != "REQ-" + uc.id[3:]:
                    issue(number, f"{m.group(1)} does not belong to {uc.id}")
                req = Requirement(m.group(1), m.group(5).strip(), number)
                uc.requirements.append(req)
                continue
            issue(number, "headings must be '# CAP-NN', '## UC-NN.N', or '### REQ-NN.N.N'")
            continue
        if cap is None:
            issue(number, "text before the capability heading")
            continue
        if uc is None:
            if line.startswith("**Intent.**"):
                cap.intent, in_intent = True, True
                cap.intent_text = line[len("**Intent.**") :].strip()
            elif line.startswith("**Sources.**"):
                cap.sources, in_intent = True, False
            elif in_intent:
                cap.intent_text += " " + line.strip()
            continue  # the capability's paragraphs may run over several lines
        m = _FIELD_RE.match(line)
        if req is None:
            if not m:
                issue(number, f"{uc.id}: expected '- **Field:** value' lines only")
            elif m.group(1) not in UC_FIELDS:
                issue(number, f"{uc.id}: unknown field '{m.group(1)}'")
            elif m.group(1) in uc.fields:
                issue(number, f"{uc.id}: '{m.group(1)}' given twice")
            else:
                uc.fields[m.group(1)] = m.group(2).strip()
            continue
        if m:
            if m.group(1) not in REQ_FIELDS:
                issue(number, f"{req.id}: unknown field '{m.group(1)}'")
            elif m.group(1) in req.fields:
                issue(number, f"{req.id}: '{m.group(1)}' given twice")
            else:
                req.fields[m.group(1)] = m.group(2).strip()
        elif req.fields:
            issue(number, f"{req.id}: text after the fields; put the statement first")
        else:
            statement.append(line.strip())
    close_requirement()

    if cap is None:
        if not issues:
            issue(1, "no '# CAP-NN Title' heading")
        return None, issues
    return cap, issues


def _check_requirement(path: Path, req: Requirement) -> List[Issue]:
    issues = []
    for name, required in REQ_FIELDS.items():
        if required and name not in req.fields:
            issues.append(Issue(path, req.line, f"{req.id}: missing '{name}'"))
    if not req.statement:
        issues.append(Issue(path, req.line, f"{req.id}: missing statement"))
    else:
        shalls = len(re.findall(r"\bshall\b", req.statement, re.I))
        if not re.search(r"\bthe system shall\b", req.statement, re.I):
            issues.append(Issue(path, req.line, f"{req.id}: statement must say 'The system shall'"))
        elif shalls > 1:
            issues.append(Issue(path, req.line, f"{req.id}: one 'shall' per requirement; split it"))
    priority = req.fields.get("Priority")
    if priority is not None and priority not in PRIORITIES:
        issues.append(
            Issue(path, req.line, f"{req.id}: priority must be one of {', '.join(PRIORITIES)}")
        )
    status = req.fields.get("Status")
    if status is not None and status not in STATUSES:
        issues.append(Issue(path, req.line, f"{req.id}: status must be 'retired' if given"))
    return issues


def _check_use_case(path: Path, uc: UseCase, readme: Readme) -> List[Issue]:
    issues = []
    for name, required in UC_FIELDS.items():
        if required and name not in uc.fields:
            issues.append(Issue(path, uc.line, f"{uc.id}: missing '{name}'"))
    actor = uc.fields.get("Actor")
    if actor is not None and actor not in readme.actors:
        issues.append(Issue(path, uc.line, f"{uc.id}: actor '{actor}' is not in the README"))
    scope = uc.fields.get("Scope")
    if scope is not None:
        m = _SCOPE_RE.match(scope)
        if not m:
            issues.append(Issue(path, uc.line, f"{uc.id}: scope must read 'Open (OQ-n)'"))
        elif m.group(1) not in readme.open_questions:
            issues.append(
                Issue(path, uc.line, f"{uc.id}: {m.group(1)} is not an open question in the README")
            )
    if not any(not r.retired for r in uc.requirements):
        issues.append(Issue(path, uc.line, f"{uc.id}: has no requirements"))
    return issues


def _lint_terms(path: Path, matcher: TermMatcher) -> List[Issue]:
    issues = []
    in_sources = False  # a Sources paragraph may wrap over several lines
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            in_sources = False
            continue
        if _SOURCE_RE.match(line):
            in_sources = line.startswith("**Sources.**")
        if in_sources or _SOURCE_RE.match(line):
            line = _OLD_RECORD_RE.sub("", line)
        for term in solution_terms(line, matcher):
            issues.append(Issue(path, number, f"solution-specific term '{term}'"))
        if "`" in line:
            issues.append(Issue(path, number, "code in a requirement; describe it in words"))
    return issues


def load(directory: Path = DEFAULT_DIR) -> Tuple[Readme, List[Capability], List[Issue]]:
    """Parse the README and every capability file, checking each file on its own."""
    readme = parse_readme(directory / "README.md")
    capabilities, issues = [], []
    for path in sorted(directory.glob("CAP-*.md")):
        cap, found = parse_capability(path)
        issues += found
        if cap is None:
            continue
        capabilities.append(cap)
        m = _CAP_FILE_RE.match(path.name)
        if not m:
            issues.append(Issue(path, 1, "file name must be 'CAP-NN-<slug>.md'"))
        else:
            if "CAP-" + m.group(1) != cap.id:
                issues.append(Issue(path, 1, f"file name does not match {cap.id}"))
            if m.group(2) != slugify(cap.title):
                issues.append(Issue(path, 1, f"file name should end '{slugify(cap.title)}.md'"))
        if not cap.intent:
            issues.append(Issue(path, 1, f"{cap.id}: missing '**Intent.**' paragraph"))
        if not cap.sources:
            issues.append(Issue(path, 1, f"{cap.id}: missing '**Sources.**' paragraph"))
        if not cap.use_cases:
            issues.append(Issue(path, 1, f"{cap.id}: has no use cases"))
        for uc in cap.use_cases:
            issues += _check_use_case(path, uc, readme)
            for req in uc.requirements:
                issues += _check_requirement(path, req)
    return readme, capabilities, issues


def check(directory: Path = DEFAULT_DIR) -> List[Issue]:
    """Every problem with the requirement documents in ``directory``; empty when all is well."""
    readme_path = directory / "README.md"
    readme, capabilities, issues = load(directory)

    defined: Dict[str, Tuple[Path, int]] = {}
    for cap in capabilities:
        items = [(cap.id, 1)]
        for uc in cap.use_cases:
            items.append((uc.id, uc.line))
            items += [(req.id, req.line) for req in uc.requirements]
        for item_id, line in items:
            if item_id in defined:
                first = defined[item_id]
                issues.append(
                    Issue(cap.path, line, f"{item_id} already defined at {first[0]}:{first[1]}")
                )
            else:
                defined[item_id] = (cap.path, line)

    listed = {}
    for cap_id, target, title, line in readme.capabilities:
        if not cap_id:
            issues.append(
                Issue(readme_path, line, "capability rows must read '| [CAP-NN](file) | Title |'")
            )
            continue
        listed[cap_id] = (target, title, line)
    for cap in capabilities:
        if cap.id not in listed:
            issues.append(Issue(readme_path, 1, f"{cap.id} is missing from the capabilities table"))
            continue
        target, title, line = listed.pop(cap.id)
        if target != cap.path.name:
            issues.append(Issue(readme_path, line, f"{cap.id} should link to {cap.path.name}"))
        if title != cap.title:
            issues.append(Issue(readme_path, line, f"{cap.id} title should be '{cap.title}'"))
    for cap_id, (_, _, line) in listed.items():
        issues.append(Issue(readme_path, line, f"{cap_id} is listed but has no file"))

    from .decisions import check_decisions, decisions_dir
    from .design import MAP_END, MAP_START, check_design, design_dir
    from .policies import check_policies, policies_dir
    from .scope import ID_RE, build_graph

    graph = build_graph(directory)
    issues += check_design(design_dir(directory), graph)
    issues += check_decisions(decisions_dir(directory), graph)
    issues += check_policies(directory, graph)
    records = [readme_path] + [cap.path for cap in capabilities]
    for folder in (design_dir(directory), decisions_dir(directory), policies_dir(directory)):
        records += [p for p in graph.files() if p.parent == folder]
    for path in records:
        drawn = False
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            # Headings define items; link fields are checked with their record; a map written
            # from the records is checked against them.
            if line.strip() in (MAP_START, MAP_END):
                drawn = line.strip() == MAP_START
                continue
            if drawn or line.startswith("#"):
                continue
            if path.parent != directory and _LINK_FIELD_RE.match(line):
                continue
            for ref in ID_RE.findall(line):
                if ref not in graph.items:
                    issues.append(Issue(path, number, f"reference to undefined {ref}"))

    index_path = directory / INDEX_FILE
    if not index_path.is_file():
        issues.append(Issue(index_path, 1, "missing; run 'python -m tools.requirements index'"))
    elif index_path.read_text(encoding="utf-8") != render_index(directory):
        issues.append(Issue(index_path, 1, "out of date; run 'python -m tools.requirements index'"))
    return issues


def anchor(heading: str) -> str:
    """The link anchor that GitHub gives a Markdown heading with this text."""
    return re.sub(r"[^\w\- ]", "", heading.strip().lower()).replace(" ", "-")


def _cell(text: str) -> str:
    return text.replace("|", "\\|")


def _summary(capabilities: List[Capability]) -> Tuple[str, int]:
    """One line of counts, and how many active requirements carry a TBD."""
    counts = {p: 0 for p in PRIORITIES}
    use_cases = retired = tbd = 0
    for cap in capabilities:
        for uc in cap.use_cases:
            use_cases += 1
            for req in uc.requirements:
                if req.retired:
                    retired += 1
                    continue
                priority = req.fields.get("Priority", "?")
                counts[priority] = counts.get(priority, 0) + 1
                marks = " ".join([req.statement, req.fields.get("Acceptance", "")])
                tbd += bool(_TBD_RE.search(marks))
    total = sum(counts.values())
    by_priority = ", ".join(f"{counts[p]} {p}" for p in PRIORITIES)
    line = (
        f"{len(capabilities)} capabilities, {use_cases} use cases, {total} requirements "
        f"({by_priority})"
    )
    if retired:
        line += f"; {retired} retired"
    return line, tbd


def render_index(directory: Path = DEFAULT_DIR) -> str:
    """INDEX.md: every capability, use case, and requirement, linked to where it is defined."""
    _, capabilities, _ = load(directory)
    counts, tbd = _summary(capabilities)
    out = [
        "# Requirements index",
        "",
        "Every capability, use case, and requirement, with each requirement's statement and",
        "priority. Generated from the capability files by `python -m tools.requirements index`;",
        "do not edit by hand (`python -m tools.requirements check` reports it when out of date).",
        "Rationale, acceptance criteria, and sources are in the capability files: follow the links.",
        "The method, actors, terms, and open questions are in the [README](README.md).",
        "",
        f"**{counts}; {tbd} with a TBD.**",
        "",
        "| Capability | Use cases | Requirements |",
        "| --- | --- | --- |",
    ]
    for cap in capabilities:
        active = sum(not r.retired for uc in cap.use_cases for r in uc.requirements)
        heading = f"{cap.id} {cap.title}"
        out.append(f"| [{heading}](#{anchor(heading)}) | {len(cap.use_cases)} | {active} |")
    for cap in capabilities:
        out += ["", f"## {cap.id} {cap.title}", ""]
        if cap.intent_text:
            out += [f"{cap.intent_text} [Full text]({cap.path.name}).", ""]
        for uc in cap.use_cases:
            target = f"{cap.path.name}#{anchor(f'{uc.id} {uc.title}')}"
            out += [f"### [{uc.id} {uc.title}]({target})", ""]
            actor = uc.fields.get("Actor", "?")
            line = f"**{actor}:** {uc.fields.get('Goal', '')}"
            scope = uc.fields.get("Scope")
            if scope:
                line += f" *(Scope: {scope})*"
            out += [line, "", "| Requirement | Statement | Priority |", "| --- | --- | --- |"]
            for req in uc.requirements:
                link = f"[{req.id}]({cap.path.name}#{anchor(f'{req.id} {req.title}')})"
                priority = "Retired" if req.retired else req.fields.get("Priority", "?")
                out.append(f"| {link} {_cell(req.title)} | {_cell(req.statement)} | {priority} |")
            out.append("")
    return "\n".join(out).rstrip("\n") + "\n"


def write_index(directory: Path = DEFAULT_DIR) -> Path:
    path = directory / INDEX_FILE
    path.write_text(render_index(directory), encoding="utf-8")
    return path


def tree(directory: Path = DEFAULT_DIR) -> str:
    """The decomposition as an indented outline, with a summary line."""
    _, capabilities, _ = load(directory)
    out: List[str] = []
    open_scope = []
    for cap in capabilities:
        out.append(f"{cap.id} {cap.title}")
        for uc in cap.use_cases:
            scope = uc.fields.get("Scope")
            if scope:
                open_scope.append(f"{uc.id} {scope[5:]}")
            note = f"  [{uc.fields.get('Actor', '?')}]" + (f"  {scope}" if scope else "")
            out.append(f"  {uc.id} {uc.title}{note}")
            for req in uc.requirements:
                if req.retired:
                    out.append(f"    {req.id} {req.title}  (retired)")
                    continue
                out.append(f"    {req.id} {req.title}  ({req.fields.get('Priority', '?')})")
    counts, tbd = _summary(capabilities)
    out.append("")
    out.append(f"{counts}; {tbd} with a TBD")
    if open_scope:
        out.append("Open scope: " + ", ".join(open_scope))
    return "\n".join(out)

"""The records of every domain pass their own checks, and the checks catch what they claim to."""

from pathlib import Path

import pytest

from tools.requirements.__main__ import main
from tools.requirements.decisions import decisions_dir, render_decision_index, load_decisions
from tools.requirements.decisions import write_decision_index
from tools.requirements.design import MAP_END, MAP_START, covers, design_dir, load_design
from tools.requirements.design import write_design
from tools.requirements.policies import load_policies, policies_dir, write_policy_index
from tools.requirements.scope import build_graph, resolve
from tools.requirements.core import (
    DEFAULT_DIR,
    check,
    anchor,
    load,
    load_matcher,
    slugify,
    solution_terms,
    render_index,
    tree,
    write_index,
)

ROOT = Path(__file__).resolve().parents[2]
DOCS = ROOT / DEFAULT_DIR

README = """# Requirements

## Actors

| Actor | Who |
| --- | --- |
| Researcher | Studies conversations |

## Open questions

| ID | Question | Affects |
| --- | --- | --- |
| OQ-1 | Audio? | UC-01.1 |

## Capabilities

| ID | Capability |
| --- | --- |
| [CAP-01](CAP-01-capture-conversations.md) | Capture conversations |
"""

CAP = """# CAP-01 Capture conversations

**Intent.** Bring conversations in.

**Sources.** CAP:import-transcripts (how conversations arrive).

## UC-01.1 Add a conversation

- **Actor:** Researcher
- **Goal:** Make a conversation available.
- **Outcome:** It is kept.

### REQ-01.1.1 Preserve the original

The system shall keep the original text
unchanged.

- **Acceptance:** The original is identical after analysis.
- **Priority:** Must
- **Source:** ADR-0006
"""

# CAP with a second requirement under UC-01.1 and a second use case, for scopes.
CAP_WIDE = CAP + """
### REQ-01.1.2 Name the speaker

The system shall name who spoke each line.

- **Acceptance:** Each line has a speaker.
- **Priority:** Should
- **Source:** NEW

## UC-01.2 Remove a conversation

- **Actor:** Researcher
- **Goal:** Take a conversation out.
- **Outcome:** It is gone.

### REQ-01.2.1 Forget on request

The system shall forget a conversation on request.

- **Acceptance:** It cannot be found afterward.
- **Priority:** Must
- **Source:** NEW
"""


def write(tmp_path: Path, cap: str = CAP, readme: str = README) -> Path:
    tmp_path.mkdir(parents=True, exist_ok=True)
    (tmp_path / "README.md").write_text(readme, encoding="utf-8")
    (tmp_path / "CAP-01-capture-conversations.md").write_text(cap, encoding="utf-8")
    write_index(tmp_path)
    return tmp_path


def reindex(req: Path) -> Path:
    """Regenerate every domain's index, as 'python -m tools.requirements index' does."""
    write_index(req)
    graph = build_graph(req)
    write_design(design_dir(req), graph)
    write_decision_index(decisions_dir(req), graph)
    write_policy_index(policies_dir(req), graph)
    return req


def messages(directory: Path):
    return [issue.message for issue in check(directory)]


POLICY = """# POL-{number:04d} {title}

- **Applies to:** {scope}
- **Mode:** {mode}
- **Check:** {check}
- **Status:** {status}
{rests}- **Date:** 2026-12-20

## Rule

The rule.

## Why

The reason.

## What it flags

What it flags.

## How to resolve

How to resolve.
"""


def write_policy(
    req: Path,
    check_name: str = "solution-terms",
    mode: str = "Warn",
    number: int = 1,
    title: str = "Intent names no solution",
    scope: str = "domain Intent",
    status: str = "Active",
    rests: str = None,
) -> Path:
    """A policy record next to the requirements in ``req``, with fresh indexes."""
    directory = policies_dir(req)
    directory.mkdir(parents=True, exist_ok=True)
    text = POLICY.format(
        number=number,
        title=title,
        scope=scope,
        mode=mode,
        check=check_name,
        status=status,
        rests=f"- **Rests on:** {rests}\n" if rests else "",
    )
    (directory / f"POL-{number:04d}-{slugify(title)}.md").write_text(text, encoding="utf-8")
    return reindex(req)


def terms_found(tmp_path: Path, cap: str, terms: str = None):
    """The solution-term findings for ``cap`` under a Warn policy, without the policy prefix."""
    req = write_policy(write(tmp_path / "requirements", cap))
    if terms is not None:
        (req / "solution-terms.txt").write_text(terms, encoding="utf-8")
    found = [i for i in check(req) if "solution-specific" in i.message]
    assert all(i.severity == "warning" and i.message.startswith("POL-0001: ") for i in found)
    return [i.message.removeprefix("POL-0001: ") for i in found]


def test_repository_requirements_pass():
    assert [str(i) for i in check(DOCS) if i.severity == "error"] == []


def test_every_capability_decomposes_to_requirements():
    _, capabilities, _ = load(DOCS)
    assert len(capabilities) >= 1
    for cap in capabilities:
        assert cap.use_cases, cap.id
        for uc in cap.use_cases:
            assert uc.requirements, uc.id


def test_minimal_document_passes(tmp_path):
    assert messages(write(tmp_path)) == []


def test_statement_may_span_lines(tmp_path):
    _, [cap], _ = load(write(tmp_path))
    req = cap.use_cases[0].requirements[0]
    assert req.statement == "The system shall keep the original text unchanged."


@pytest.mark.parametrize(
    "old, new, expected",
    [
        ("The system shall keep", "The system keeps", "statement must say 'The system shall'"),
        ("unchanged.", "unchanged, and shall log it.", "one 'shall' per requirement; split it"),
        ("- **Priority:** Must", "- **Priority:** High", "priority must be one of"),
        (
            "- **Acceptance:** The original is identical after analysis.\n",
            "",
            "missing 'Acceptance'",
        ),
        (
            "- **Source:** ADR-0006",
            "- **Source:** ADR-0006\n- **Owner:** Sam",
            "unknown field 'Owner'",
        ),
        ("- **Actor:** Researcher", "- **Actor:** Analyst", "actor 'Analyst' is not in the README"),
        (
            "- **Outcome:** It is kept.",
            "- **Outcome:** It is kept.\n- **Scope:** Open (OQ-7)",
            "OQ-7 is not an open question",
        ),
        (
            "- **Outcome:** It is kept.",
            "- **Outcome:** It is kept.\n- **Scope:** Later",
            "scope must read 'Open (OQ-n)'",
        ),
        ("### REQ-01.1.1", "### REQ-01.2.1", "REQ-01.2.1 does not belong to UC-01.1"),
        ("## UC-01.1", "## UC-02.1", "UC-02.1 does not belong to CAP-01"),
        ("**Intent.** Bring conversations in.\n", "", "missing '**Intent.**' paragraph"),
        (
            "- **Priority:** Must\n",
            "- **Priority:** Must\n- **Status:** dropped\n",
            "status must be 'retired'",
        ),
        ("- **Source:** ADR-0006", "- **Source:** ADR-0006\n\nMore text.", "text after the fields"),
        ("unchanged.", "unchanged, per REQ-01.1.9.", "reference to undefined REQ-01.1.9"),
    ],
)
def test_format_errors_are_reported(tmp_path, old, new, expected):
    assert old in CAP, old  # a replacement that misses would pass vacuously
    found = messages(write(tmp_path, CAP.replace(old, new, 1)))
    assert any(expected in m for m in found), found


def test_use_case_without_requirements(tmp_path):
    cap = CAP.split("### REQ")[0]
    assert any("UC-01.1: has no requirements" in m for m in messages(write(tmp_path, cap)))


def test_retired_requirements_do_not_count(tmp_path):
    cap = CAP.replace("- **Priority:** Must\n", "- **Priority:** Must\n- **Status:** retired\n")
    assert any("UC-01.1: has no requirements" in m for m in messages(write(tmp_path, cap)))


def test_duplicate_ids(tmp_path):
    req = CAP[CAP.index("### REQ") :]
    assert any(
        "REQ-01.1.1 already defined" in m for m in messages(write(tmp_path, CAP + "\n" + req))
    )


def test_readme_table_must_match_files(tmp_path):
    readme = README.replace("| Capture conversations |", "| Capture transcripts |")
    readme += "| [CAP-02](CAP-02-structure-conversations.md) | Structure conversations |\n"
    found = messages(write(tmp_path, readme=readme))
    assert any("CAP-01 title should be 'Capture conversations'" in m for m in found)
    assert any("CAP-02 is listed but has no file" in m for m in found)


def test_file_name_must_match_title(tmp_path):
    write(tmp_path, CAP.replace("# CAP-01 Capture conversations", "# CAP-01 Capture calls"))
    found = messages(tmp_path)
    assert any("file name should end 'capture-calls.md'" in m for m in found)


def test_solution_terms_are_flagged(tmp_path):
    cap = CAP.replace("unchanged.", "unchanged in the database.")
    assert terms_found(tmp_path, cap) == ["solution-specific term 'database'"]


def test_solution_terms_are_checked_only_under_a_policy(tmp_path):
    cap = CAP.replace("unchanged.", "unchanged in the database.")
    assert messages(write(tmp_path, cap)) == []


@pytest.mark.parametrize(
    "text, terms",
    [
        ("Store it in Neo4j via the API", ["Neo4j", "API"]),
        ("the rest of the conversation, as it said", []),
        ("a language model reads the prompt", ["model", "prompt"]),
        ("an email when done; export as Markdown", ["email", "Markdown"]),
        ("the UI and a ui-less mode", ["UI"]),
        ("the website", []),
        ("languages added as a plugin, tests run headless", ["plugin", "headless"]),
    ],
)
def test_solution_terms(text, terms):
    assert solution_terms(text) == terms


def test_project_terms_extend_the_defaults(tmp_path):
    cap = CAP.replace("unchanged.", "unchanged in the repo, checked in CI, as the cache says.")
    found = terms_found(tmp_path, cap, "# project terms\n\nrepo\nCI\n")
    assert found == [
        "solution-specific term 'repo'",
        "solution-specific term 'CI'",
        "solution-specific term 'cache'",
    ]


def test_project_acronyms_match_capitals_only(tmp_path):
    (tmp_path / "solution-terms.txt").write_text("CI\n", encoding="utf-8")
    matcher = load_matcher(tmp_path)
    assert solution_terms("a ci step and a CI step", matcher) == ["CI"]


def test_no_line_can_allow_a_default_term(tmp_path):
    (tmp_path / "solution-terms.txt").write_text("!API\n", encoding="utf-8")
    assert solution_terms("behind an API", load_matcher(tmp_path)) == ["API"]


def test_longer_terms_win(tmp_path):
    (tmp_path / "solution-terms.txt").write_text("pull\npull request\n", encoding="utf-8")
    assert solution_terms("open a pull request", load_matcher(tmp_path)) == ["pull request"]


def test_sources_are_checked_but_old_record_names_are_not(tmp_path):
    cap = CAP.replace(
        "**Sources.** CAP:import-transcripts (how conversations arrive).",
        "**Sources.** CAP:import-transcripts, UC:upload-json\n(a JSON upload endpoint).",
    ).replace("- **Source:** ADR-0006", "- **Source:** ADR-0006, the API docs")
    assert terms_found(tmp_path, cap) == [
        "solution-specific term 'JSON'",
        "solution-specific term 'endpoint'",
        "solution-specific term 'API'",
    ]


def test_code_is_flagged_even_in_sources(tmp_path):
    cap = CAP.replace("- **Source:** ADR-0006", "- **Source:** ADR-0006 (`keep_original()`)")
    req = write_policy(write(tmp_path / "requirements", cap))
    assert "POL-0001: code in a requirement; describe it in words" in messages(req)


def test_slugify():
    assert slugify("Share and hand off findings") == "share-and-hand-off-findings"


def test_tree_summarizes(tmp_path):
    out = tree(write(tmp_path))
    assert "  UC-01.1 Add a conversation  [Researcher]" in out
    assert "    REQ-01.1.1 Preserve the original  (Must)" in out
    assert "1 capabilities, 1 use cases, 1 requirements (1 Must, 0 Should, 0 Could)" in out


def test_cli_exit_codes(tmp_path, capsys):
    assert main(["check", "--dir", str(write(tmp_path))]) == 0
    write(tmp_path, CAP.replace("The system shall keep", "Keep"))
    assert main(["check", "--dir", str(tmp_path)]) == 1
    assert main(["check", "--dir", str(tmp_path / "missing")]) == 2


def test_index_lists_every_use_case_and_requirement():
    text = (DOCS / "INDEX.md").read_text(encoding="utf-8")
    _, capabilities, _ = load(DOCS)
    for cap in capabilities:
        assert f"## {cap.id} {cap.title}" in text
        for uc in cap.use_cases:
            assert f"[{uc.id} {uc.title}]" in text
            for req in uc.requirements:
                assert f"[{req.id}]" in text and req.statement in text


def test_index_links_point_at_real_headings():
    import re

    text = (DOCS / "INDEX.md").read_text(encoding="utf-8")
    for name, target in re.findall(r"\]\((CAP-[^)#]+\.md)#([^)]+)\)", text):
        headings = [
            anchor(line.lstrip("#").strip())
            for line in (DOCS / name).read_text(encoding="utf-8").splitlines()
            if line.startswith("#")
        ]
        assert target in headings, (name, target)


def test_stale_or_missing_index_is_reported(tmp_path):
    write(tmp_path)
    cap_file = tmp_path / "CAP-01-capture-conversations.md"
    cap_file.write_text(CAP.replace("Preserve the original", "Keep the original"), encoding="utf-8")
    assert any("INDEX.md" in str(i.path) and "out of date" in i.message for i in check(tmp_path))
    write_index(tmp_path)
    assert check(tmp_path) == []
    (tmp_path / "INDEX.md").unlink()
    assert any("missing" in i.message for i in check(tmp_path))


def test_index_content(tmp_path):
    text = render_index(write(tmp_path))
    assert "| [CAP-01 Capture conversations](#cap-01-capture-conversations) | 1 | 1 |" in text
    assert (
        "### [UC-01.1 Add a conversation](CAP-01-capture-conversations.md#uc-011-add-a-conversation)"
        in text
    )
    assert "**Researcher:** Make a conversation available." in text
    assert (
        "| [REQ-01.1.1](CAP-01-capture-conversations.md#req-0111-preserve-the-original)"
        " Preserve the original | The system shall keep the original text unchanged. | Must |"
    ) in text
    assert "Bring conversations in. [Full text](CAP-01-capture-conversations.md)." in text


@pytest.mark.parametrize(
    "heading, expected",
    [
        ("REQ-05.3.4 People's corrections win", "req-0534-peoples-corrections-win"),
        ("UC-03.3 Identify what was mentioned", "uc-033-identify-what-was-mentioned"),
        ("REQ-05.1.1 Change, reject, or add findings", "req-0511-change-reject-or-add-findings"),
    ],
)
def test_anchor(heading, expected):
    assert anchor(heading) == expected


DECISION = """# DEC-0001 Keep originals in plain files

- **Status:** Accepted
- **Date:** 2026-12-20
- **Decided by:** Owner
- **Applies to:** REQ-01.1.1

## Context

Originals must stay unchanged (REQ-01.1.1).

## Decision

Keep each original as a plain file that nothing rewrites.

## Alternatives considered

A database row, which an update could change in place.

## Consequences

Anyone can compare an original with its first copy.
"""


def write_decisions(tmp_path: Path, records=None, readme: str = README, cap: str = CAP) -> Path:
    """Requirements in tmp_path/requirements and records in tmp_path/decisions."""
    req = write(tmp_path / "requirements", cap, readme)
    directory = decisions_dir(req)
    directory.mkdir(parents=True, exist_ok=True)
    for name, text in (records or {"DEC-0001-keep-originals-in-plain-files.md": DECISION}).items():
        (directory / name).write_text(text, encoding="utf-8")
    return reindex(req)


def test_repository_decisions_are_indexed():
    directory = decisions_dir(DOCS)
    decisions, issues = load_decisions(directory)
    assert issues == []
    assert decisions
    index = (directory / "INDEX.md").read_text(encoding="utf-8")
    assert index == render_decision_index(decisions, build_graph(DOCS))


def test_decisions_are_a_domain_of_their_own(tmp_path):
    assert decisions_dir(tmp_path / "docs" / "requirements") == tmp_path / "docs" / "decisions"
    assert design_dir(tmp_path / "docs" / "requirements") == tmp_path / "docs" / "design"


def test_decision_record_passes(tmp_path):
    assert messages(write_decisions(tmp_path)) == []


def test_decision_index_lists_records_with_their_scope(tmp_path):
    req = write_decisions(tmp_path)
    text = (decisions_dir(req) / "INDEX.md").read_text(encoding="utf-8")
    assert (
        "| [DEC-0001 Keep originals in plain files](DEC-0001-keep-originals-in-plain-files.md)"
        " | Accepted | REQ-01.1.1 (1) |"
    ) in text


@pytest.mark.parametrize(
    "old, new, expected",
    [
        ("- **Status:** Accepted", "- **Status:** Maybe", "status must be one of"),
        ("2026-12-20", "20 Dec 2026", "date must read YYYY-MM-DD"),
        ("REQ-01.1.1\n", "REQ-09.9.9\n", "Applies to: scope names undefined REQ-09.9.9"),
        ("- **Applies to:** REQ-01.1.1", "- **Applies to:** not yet", "cannot read scope term"),
        ("- **Applies to:** REQ-01.1.1", "- **Applies to:** domain Elsewhere", "unknown domain"),
        ("- **Applies to:** REQ-01.1.1\n", "", "missing 'Applies to'"),
        ("- **Decided by:** Owner\n", "", "missing 'Decided by'"),
        ("- **Status:**", "- **Kind:** Architecture\n- **Status:**", "unknown field 'Kind'"),
        ("## Alternatives considered", "## Options", "missing section '## Alternatives"),
        ("# DEC-0001 Keep", "Keep", "the first line must be '# DEC-NNNN Title'"),
        ("- **Status:** Accepted", "- **Status:** Superseded", "status Superseded goes with"),
    ],
)
def test_decision_errors_are_reported(tmp_path, old, new, expected):
    record = DECISION.replace(old, new)
    req = write_decisions(tmp_path, {"DEC-0001-keep-originals-in-plain-files.md": record})
    found = messages(req)
    assert any(expected in m for m in found), found


def test_decision_may_apply_to_any_domain(tmp_path):
    record = DECISION.replace(
        "- **Applies to:** REQ-01.1.1",
        "- **Applies to:** domain Intent; domain Policies; trace down from UC-01.1",
    )
    req = write_decisions(tmp_path, {"DEC-0001-keep-originals-in-plain-files.md": record})
    assert messages(req) == []
    text = (decisions_dir(req) / "INDEX.md").read_text(encoding="utf-8")
    assert "| domain Intent; domain Policies; trace down from UC-01.1 (3) |" in text


def test_decision_file_name_must_match(tmp_path):
    found = messages(write_decisions(tmp_path, {"DEC-0002-keep-originals.md": DECISION}))
    assert any("file name does not match DEC-0001" in m for m in found)
    assert any("file name should end 'keep-originals-in-plain-files.md'" in m for m in found)


def test_supersede_links_must_go_both_ways(tmp_path):
    newer = DECISION.replace(
        "# DEC-0001 Keep originals in plain files", "# DEC-0002 Keep originals"
    ).replace("- **Applies to:**", "- **Supersedes:** DEC-0001\n- **Applies to:**")
    records = {
        "DEC-0001-keep-originals-in-plain-files.md": DECISION,
        "DEC-0002-keep-originals.md": newer,
    }
    found = messages(write_decisions(tmp_path, records))
    assert "DEC-0001 does not say it is superseded by DEC-0002" in found
    older = DECISION.replace("Accepted", "Superseded").replace(
        "- **Applies to:**", "- **Superseded by:** DEC-0002\n- **Applies to:**"
    )
    records["DEC-0001-keep-originals-in-plain-files.md"] = older
    assert messages(write_decisions(tmp_path / "again", records)) == []


def test_stale_decision_index_is_reported(tmp_path):
    req = write_decisions(tmp_path)
    record = decisions_dir(req) / "DEC-0001-keep-originals-in-plain-files.md"
    record.write_text(DECISION.replace("Accepted", "Withdrawn"), encoding="utf-8")
    assert any("out of date" in m for m in messages(req))


def test_references_must_exist_in_every_domain(tmp_path):
    readme = README + "\nThe languages are in DEC-0001; DEC-0002 is not written yet.\n"
    record = DECISION.replace("Anyone can compare", "As POL-0007 says, anyone can compare")
    req = write_decisions(
        tmp_path, {"DEC-0001-keep-originals-in-plain-files.md": record}, readme=readme
    )
    assert sorted(messages(req)) == [
        "reference to undefined DEC-0002",
        "reference to undefined POL-0007",
    ]


def test_index_command_writes_the_decision_index(tmp_path, capsys):
    req = write_decisions(tmp_path)
    (decisions_dir(req) / "INDEX.md").unlink()
    assert main(["index", "--dir", str(req)]) == 0
    assert (decisions_dir(req) / "INDEX.md").is_file()


# ---- design -----------------------------------------------------------------------------------

EL_SYS = """# EL-SYS Conversation keeper

- **Level:** System
- **Responsibility:** Keep conversations as they arrived.

## Overview

It keeps conversations and hands out copies.

## DR-SYS-001 Store originals unchanged

The keeper shall store each original byte for byte.

- **Satisfies:** REQ-01.1.1
- **Verification:** Test
- **Acceptance:** A stored original matches its source byte for byte.
"""

EL_STORE = """# EL-STORE Original store

- **Level:** Subsystem
- **Parent:** EL-SYS
- **Responsibility:** Hold originals.

## DR-STORE-001 Refuse overwrites

The store shall refuse to overwrite an original.

- **Satisfies:** DR-SYS-001
- **Verification:** Test
- **Acceptance:** Writing to an existing original fails.
"""

IF_SRC = """# IF-SRC Conversation source

- **Kind:** Data
- **Provided by:** EX-REC
- **Used by:** EL-SYS
- **Responsibility:** Bring conversations in.

## DR-SRC-001 Accept plain text

The source interface shall accept conversations as plain text.

- **Derived:** The recording tool emits plain text.
- **Verification:** Demonstration
- **Acceptance:** A plain-text conversation is accepted.
"""

EX_REC = """# EX-REC Recorder

- **Kind:** System
- **Role:** Records conversations and hands them over.
"""

DESIGN = {
    "EL-SYS-conversation-keeper.md": EL_SYS,
    "EL-STORE-original-store.md": EL_STORE,
    "EX-REC-recorder.md": EX_REC,
    "IF-SRC-conversation-source.md": IF_SRC,
}


def write_records(tmp_path: Path, docs=None, cap: str = CAP, **changes) -> Path:
    """Requirements and design documents; ``changes`` maps a file name to (old, new)."""
    req = write(tmp_path / "requirements", cap)
    directory = design_dir(req)
    directory.mkdir(parents=True, exist_ok=True)
    for name, text in (DESIGN if docs is None else docs).items():
        if name in changes:
            text = text.replace(*changes[name])
        (directory / name).write_text(text, encoding="utf-8")
    return reindex(req)


def test_repository_design_is_well_formed():
    docs, issues = load_design(design_dir(DOCS))
    assert issues == []


def test_design_documents_pass(tmp_path):
    assert messages(write_records(tmp_path)) == []


def test_design_index_shows_tree_interfaces_derived_and_unmet(tmp_path):
    req = write_records(tmp_path, cap=CAP_WIDE)
    text = (design_dir(req) / "INDEX.md").read_text(encoding="utf-8")
    assert (
        "- [EL-SYS Conversation keeper](EL-SYS-conversation-keeper.md) (System, 1 design "
        "requirement): Keep conversations as they arrived.\n"
        "  - [EL-STORE Original store](EL-STORE-original-store.md) (Subsystem, 1 design "
        "requirement): Hold originals."
    ) in text
    assert (
        "| [IF-SRC Conversation source](IF-SRC-conversation-source.md) | Data | EX-REC | EL-SYS "
        "| — | 1 |"
    ) in text
    assert (
        "| [EX-REC Recorder](EX-REC-recorder.md) | System | Records conversations and hands them "
        "over. | IF-SRC |"
    ) in text
    assert "Store originals unchanged | The keeper shall store" in text
    assert "| REQ-01.1.1 | Test | System test |" in text
    assert "| DR-SYS-001 | Test | Item integration test |" in text
    assert "| Derived | Demonstration | System test |" in text
    assert (
        "- [DR-SRC-001 Accept plain text](IF-SRC-conversation-source.md): "
        "The recording tool emits plain text."
    ) in text
    assert "2 intent requirement(s) that no design requirement satisfies yet." in text
    assert "- CAP-01: REQ-01.1.2, REQ-01.2.1" in text


S = "EL-STORE-original-store.md"


@pytest.mark.parametrize(
    "old, new, expected",
    [
        ("- **Level:** Subsystem", "- **Level:** Module", "level must be one of"),
        ("- **Parent:** EL-SYS\n", "", "a Subsystem names its parent"),
        ("- **Parent:** EL-SYS", "- **Parent:** EL-NONE", "'Parent' names undefined EL-NONE"),
        ("- **Parent:** EL-SYS", "- **Parent:** EX-REC", "'Parent' names EX-REC; it takes EL-"),
        ("- **Parent:** EL-SYS", "- **Parent:** EL-SYS, EL-STORE", "'Parent' names one item"),
        ("- **Level:** Subsystem", "- **Level:** Subsystem\n- **Level:** Unit", "given twice"),
        ("- **Parent:** EL-SYS", "- **Parent:** EL-STORE", "its parents form a cycle"),
        ("- **Responsibility:** Hold originals.\n", "", "missing 'Responsibility'"),
        ("## DR-STORE-001", "## DR-SYS-002", "DR-SYS-002 does not belong to EL-STORE"),
        ("- **Verification:** Test", "- **Verification:** Vibes", "verification must be one"),
        ("- **Verification:** Test\n", "", "missing 'Verification'"),
        ("- **Acceptance:** Writing", "- **Owner:** Me\n- **Acceptance:** Writing", "'Owner'"),
        ("The store shall refuse to overwrite", "The store refuses to overwrite", "shall be true"),
        ("The store shall refuse", "The store shall log and shall refuse", "one 'shall'"),
        ("- **Satisfies:** DR-SYS-001", "- **Satisfies:** DR-SYS-009", "undefined DR-SYS-009"),
        ("- **Satisfies:** DR-SYS-001", "- **Satisfies:** UC-01.1", "(REQ or DR) only"),
        ("- **Satisfies:** DR-SYS-001", "- **Satisfies:** soon", "names no requirement"),
        (
            "- **Satisfies:** DR-SYS-001",
            "- **Satisfies:** DR-SYS-001\n- **Derived:** Because.",
            "not both",
        ),
        ("- **Verification:** Test", "- **Verification:** Test\n- **Status:** gone", "retired"),
        ("Hold originals.", "Hold originals, as REQ-07.7.7 asks.", "undefined REQ-07.7.7"),
        ("# EL-STORE Original store", "# Original store", "the first line must be"),
    ],
)
def test_design_errors_are_reported(tmp_path, old, new, expected):
    found = messages(write_records(tmp_path, **{S: (old, new)}))
    assert any(expected in m for m in found), found


def test_the_system_has_no_parent(tmp_path):
    change = ("- **Level:** System", "- **Level:** System\n- **Parent:** EL-STORE")
    found = messages(write_records(tmp_path, **{"EL-SYS-conversation-keeper.md": change}))
    assert "EL-SYS: the System has no parent" in found


@pytest.mark.parametrize(
    "old, new, expected",
    [
        ("**Provided by:** EX-REC", "**Provided by:** EL-NONE", "'Provided by' names undefined"),
        ("**Used by:** EL-SYS", "**Used by:** the keeper", "'Used by' names no EL- or EX- item"),
        ("**Used by:** EL-SYS", "**Used by:** EX-REC", "EX-REC provides it and cannot also"),
        ("**Used by:** EL-SYS", "**Used by:** EX-REC", "joins at least one element"),
        ("**Kind:** Data", "**Kind:** Pipe", "kind must be one of Call, Message, Stream"),
        ("- **Kind:** Data\n", "", "missing 'Kind'"),
        ("- **Kind:** Data", "- **Kind:** Data\n- **Between:** EL-SYS", "unknown field 'Between'"),
    ],
)
def test_interface_errors_are_reported(tmp_path, old, new, expected):
    found = messages(write_records(tmp_path, **{"IF-SRC-conversation-source.md": (old, new)}))
    assert any(expected in m for m in found), found


def test_codes_are_unique_across_kinds(tmp_path):
    docs = dict(DESIGN)
    docs["EX-SYS-another-system.md"] = "# EX-SYS Another system\n\n- **Kind:** System\n"
    docs["EX-SYS-another-system.md"] += "- **Role:** Link.\n"
    found = messages(write_records(tmp_path, docs))
    assert any("code SYS is already used by EL-SYS" in m for m in found), found


def test_design_file_name_must_match(tmp_path):
    docs = {"EL-SYS-keeper.md": EL_SYS}
    found = messages(write_records(tmp_path, docs))
    assert any("file name should end 'conversation-keeper.md'" in m for m in found), found


def test_stale_design_index_is_reported(tmp_path):
    req = write_records(tmp_path)
    path = design_dir(req) / S
    path.write_text(EL_STORE.replace("- **Verification:** Test", "- **Verification:** Analysis"))
    assert any("out of date" in m for m in messages(req))


def _record(heading: str, fields: dict, body: str = "") -> str:
    lines = [f"# {heading}", ""] + [f"- **{k}:** {v}" for k, v in fields.items()]
    return "\n".join(lines) + "\n" + (f"\n{body.strip()}\n" if body else "")


# A design with a record of every kind, at every level from System to Component.
FULL = dict(DESIGN)
FULL.update(
    {
        "EL-APP-keeper-app.md": _record(
            "EL-APP Keeper app",
            {
                "Level": "Software item",
                "Parent": "EL-STORE",
                "Technology": "Python",
                "Responsibility": "Run the store.",
            },
        ),
        "EL-WRITE-writer.md": _record(
            "EL-WRITE Writer",
            {"Level": "Component", "Parent": "EL-APP", "Responsibility": "Write originals."},
            """
## DR-WRITE-001 Write once

The writer shall open each original for writing once.

- **Satisfies:** DR-STORE-001, DR-LOG-001
- **Verification:** Test
- **Acceptance:** A second open for writing fails.
""",
        ),
        "EX-USER-listener.md": _record(
            "EX-USER Listener", {"Kind": "Person", "Role": "Listens to kept conversations."}
        ),
        "IF-PLAY-playback.md": _record(
            "IF-PLAY Playback",
            {
                "Kind": "User",
                "Provided by": "EL-APP",
                "Used by": "EX-USER",
                "Carries": "DA-CONV",
                "Responsibility": "Play a conversation back.",
            },
        ),
        "DA-CONV-conversation.md": _record(
            "DA-CONV Conversation",
            {
                "Kind": "Entity",
                "Owner": "EL-STORE",
                "Relates to": "DA-TURN",
                "Meaning": "One conversation as it arrived.",
            },
        ),
        "DA-TURN-turn.md": _record(
            "DA-TURN Turn",
            {"Kind": "Value", "Owner": "EL-STORE", "Meaning": "What one speaker said in one go."},
        ),
        "SC-KEEP-keep-a-conversation.md": _record(
            "SC-KEEP Keep a conversation",
            {"Realizes": "UC-01.1", "Purpose": "Show a conversation arriving and played back."},
            """
## Steps

1. EX-REC → EL-WRITE: sends a conversation (IF-SRC)
2. EL-WRITE → EL-WRITE: writes it once
3. EX-USER → EL-APP: asks to hear it (IF-PLAY)
""",
        ),
        "SM-LIFE-conversation-life.md": _record(
            "SM-LIFE Conversation life",
            {"Of": "EL-APP", "Purpose": "Show what happens to a conversation over time."},
            """
## Transitions

- [*] → Received
- Received → Kept: written
- Kept → [*]
""",
        ),
        "ND-PROD-production.md": _record(
            "ND-PROD Production", {"Kind": "Environment", "Responsibility": "Serve listeners."}
        ),
        "ND-HOST-host.md": _record(
            "ND-HOST Host",
            {
                "Kind": "Node",
                "Parent": "ND-PROD",
                "Hosts": "EL-APP",
                "Responsibility": "Run the app.",
            },
        ),
        "CC-LOG-logging.md": _record(
            "CC-LOG Logging",
            {"Applies to": "trace down from EL-STORE", "Purpose": "Say what was written."},
            """
## DR-LOG-001 Log each write

Each write shall be logged with the conversation it concerns.

- **Derived:** Operators need to see what was written.
- **Verification:** Inspection
- **Acceptance:** Each write appears in the log.
""",
        ),
        "VW-CTX-context.md": _record(
            "VW-CTX Context",
            {"Viewpoint": "Context", "Applies to": "EL-SYS", "Concern": "What the keeper meets."},
        ),
        "VW-STR-structure.md": _record(
            "VW-STR Structure",
            {
                "Viewpoint": "Structure",
                "Applies to": "trace down from EL-SYS; EX-REC, EX-USER",
                "Concern": "What the keeper is made of.",
            },
        ),
        "VW-DATA-data.md": _record(
            "VW-DATA Data",
            {"Viewpoint": "Data", "Applies to": "domain Design", "Concern": "What is kept."},
        ),
        "VW-DEP-deployment.md": _record(
            "VW-DEP Deployment",
            {"Viewpoint": "Deployment", "Applies to": "domain Design", "Concern": "Where it runs."},
        ),
        "VW-TRACE-trace.md": _record(
            "VW-TRACE Trace",
            {
                "Viewpoint": "Traceability",
                "Applies to": "trace down from CAP-01",
                "Concern": "How needs flow into design.",
            },
        ),
    }
)


def full(tmp_path: Path, **changes) -> Path:
    return write_records(tmp_path, FULL, CAP_WIDE, **changes)


def text_of(req: Path, name: str) -> str:
    return (design_dir(req) / name).read_text(encoding="utf-8")


def test_every_kind_passes_and_is_indexed(tmp_path):
    req = full(tmp_path)
    assert messages(req) == []
    index = text_of(req, "INDEX.md")
    for line in (
        "| [EX-USER Listener](EX-USER-listener.md) | Person | Listens to kept conversations. "
        "| IF-PLAY |",
        "      - [EL-WRITE Writer](EL-WRITE-writer.md) (Component, 1 design requirement): "
        "Write originals.",
        "| [IF-PLAY Playback](IF-PLAY-playback.md) | User | EL-APP | EX-USER | DA-CONV | 0 |",
        "| [DA-CONV Conversation](DA-CONV-conversation.md) | Entity | EL-STORE | DA-TURN | 0 |",
        "| [SC-KEEP Keep a conversation](SC-KEEP-keep-a-conversation.md) | UC-01.1 "
        "| EX-REC, EL-WRITE, EX-USER, EL-APP | 3 | 0 |",
        "| [SM-LIFE Conversation life](SM-LIFE-conversation-life.md) | EL-APP | 2 | 3 | 0 |",
        "  - [ND-HOST Host](ND-HOST-host.md) (Node): Run the app. Hosts EL-APP.",
        "| [CC-LOG Logging](CC-LOG-logging.md) | trace down from EL-STORE (9) "
        "| Say what was written. | 1 |",
        "| [VW-CTX Context](VW-CTX-context.md) | Context | EL-SYS (1) | What the keeper meets. |",
        "| DR-STORE-001, DR-LOG-001 | Test | Component integration test |",
        "| Derived | Inspection | Each level in scope |",
        "- [DR-LOG-001 Log each write](CC-LOG-logging.md): Operators need to see what was "
        "written.",
        "None.",
    ):
        assert line in index, line


@pytest.mark.parametrize(
    "name, lines",
    [
        (
            "VW-CTX-context.md",
            [
                "inside:\n  EL-SYS:\n    title: Conversation keeper\n    level: System\n",
                "outside:\n  EX-USER:\n    title: Listener\n    kind: Person\n",
                "  IF-PLAY:\n    title: Playback\n    kind: User\n    provider: EL-SYS\n"
                "    users: [EX-USER]\n",
                "    provider: EX-REC\n    users: [EL-SYS]\n",
            ],
        ),
        (
            "VW-STR-structure.md",
            [
                "elements:\n  EL-SYS:\n    title: Conversation keeper\n    level: System\n"
                "    parts:\n      EL-STORE:\n",
                "            level: Software item\n            technology: Python\n"
                "            parts:\n              EL-WRITE:\n",
                "externals:\n  EX-REC:\n",
                "    provider: EL-APP\n    users: [EX-USER]\n",
                "    provider: EX-REC\n    users: [EL-SYS]\n",
            ],
        ),
        (
            "VW-DATA-data.md",
            [
                "owners:\n  EL-STORE:\n    title: Original store\n    data:\n      DA-CONV:\n",
                "        kind: Entity\n        relates: [DA-TURN]\n",
            ],
        ),
        (
            "VW-DEP-deployment.md",
            [
                "nodes:\n  ND-PROD:\n    title: Production\n    kind: Environment\n",
                "        hosts:\n          EL-APP: Keeper app\n",
            ],
        ),
        (
            "VW-TRACE-trace.md",
            [
                "intent:\n  REQ-01.1.1:\n    title: Preserve the original\n    satisfied_by:\n"
                "      DR-SYS-001:\n        title: Store originals unchanged\n"
                "        record: EL-SYS\n",
                "          DR-STORE-001:\n",
                "              DR-WRITE-001:\n                title: Write once\n",
                "  REQ-01.2.1:\n    title: Forget on request\nstandalone: {}\n",
            ],
        ),
    ],
)
def test_views_carry_maps_written_from_the_records(tmp_path, name, lines):
    text = text_of(full(tmp_path), name)
    assert "## Map\n\n<!-- map: written from the records" in text
    assert "\n```yaml\n" in text
    for line in lines:
        assert line in text, (line, text)


def test_maps_read_as_yaml(tmp_path):
    yaml = pytest.importorskip("yaml")
    req = full(tmp_path)
    for name in ("VW-CTX-context.md", "VW-STR-structure.md", "VW-TRACE-trace.md"):
        text = text_of(req, name)
        block = text.split("```yaml\n", 1)[1].split("\n```", 1)[0]
        assert isinstance(yaml.safe_load(block), dict), name
    trace = yaml.safe_load(text_of(req, "VW-TRACE-trace.md").split("```yaml\n")[1].split("```")[0])
    assert list(trace["intent"]["REQ-01.1.1"]["satisfied_by"]) == ["DR-SYS-001"]


@pytest.mark.parametrize(
    "text, expected",
    [
        ("Keeper app", "Keeper app"),
        ("Software item", "Software item"),
        ("EL-APP", "EL-APP"),
        ("REQ-01.1.1", "REQ-01.1.1"),
        ("no", '"no"'),
        ("Keep: everything", '"Keep: everything"'),
        ("a, b", '"a, b"'),
        ("#1 choice", '"#1 choice"'),
        ("2024", '"2024"'),
        ("", '""'),
        ('Say "hi"', '"Say \\"hi\\""'),
    ],
)
def test_map_text_is_quoted_only_when_it_must_be(text, expected):
    from tools.requirements.design import _scalar

    assert _scalar(text) == expected


def test_scenarios_and_state_machines_carry_no_map(tmp_path):
    req = full(tmp_path)
    for name in ("SC-KEEP-keep-a-conversation.md", "SM-LIFE-conversation-life.md"):
        assert "<!-- map:" not in text_of(req, name)
    path = design_dir(req) / "SM-LIFE-conversation-life.md"
    path.write_text(
        FULL["SM-LIFE-conversation-life.md"] + f"\n## Map\n\n{MAP_START}\n```yaml\n```\n{MAP_END}\n"
    )
    assert (
        "SM-LIFE: only a view carries a map; take this one out and let a view map it"
        in messages(req)
    )


def test_a_changed_record_makes_its_map_stale(tmp_path):
    req = full(tmp_path)
    path = design_dir(req) / "DA-TURN-turn.md"
    path.write_text(text_of(req, "DA-TURN-turn.md").replace("Value", "Entity"))
    found = messages(req)
    assert "VW-DATA: map out of date; run 'python -m tools.requirements index'" in found
    assert main(["index", "--dir", str(req)]) == 0
    assert messages(req) == []
    assert text_of(req, "VW-DATA-data.md").count("<!-- map:") == 1


def test_a_missing_map_is_reported(tmp_path):
    req = full(tmp_path)
    path = design_dir(req) / "VW-DEP-deployment.md"
    path.write_text(FULL["VW-DEP-deployment.md"])
    assert "VW-DEP: map missing; run 'python -m tools.requirements index'" in messages(req)


def test_a_step_with_no_interface_is_a_gap(tmp_path):
    req = full(tmp_path, **{"SC-KEEP-keep-a-conversation.md": (" (IF-PLAY)", "")})
    assert messages(req) == []
    assert "- SC-KEEP step 3: EX-USER → EL-APP names no interface" in text_of(req, "INDEX.md")


@pytest.mark.parametrize(
    "child, parent, expected",
    [
        ("Component", "Software item", None),
        ("Unit", "Component", None),
        ("Component", "Component", None),
        ("Subsystem", "Subsystem", None),
        ("Unit", "Software item", None),
        ("Software item", "Component", "a Software item cannot sit inside a Component"),
        ("Software item", "Software item", "a Software item cannot sit inside a Software item"),
        ("Unit", "Unit", "a Unit cannot sit inside a Unit"),
        ("Subsystem", "Unit", "a Subsystem cannot sit inside a Unit"),
        ("System", "Unit", "the System has no parent"),
    ],
)
def test_levels_nest_from_system_to_unit(tmp_path, child, parent, expected):
    docs = {
        **DESIGN,
        "EL-PART-part.md": _record(
            "EL-PART Part", {"Level": child, "Parent": "EL-STORE", "Responsibility": "A part."}
        ),
    }
    change = ("- **Level:** Subsystem", f"- **Level:** {parent}")
    found = [m for m in messages(write_records(tmp_path, docs, **{S: change})) if "EL-PART" in m]
    assert (f"EL-PART: {expected}" in found) if expected else found == [], found


def test_a_design_has_one_system(tmp_path):
    found = messages(write_records(tmp_path, **{S: ("Subsystem\n- **Parent:** EL-SYS", "System")}))
    assert "EL-STORE: a design has one System; EL-STORE, EL-SYS are all Systems" in found


def test_a_file_of_no_known_kind_is_reported(tmp_path):
    req = write_records(tmp_path, {**DESIGN, "NOTE-scribbles.md": "# Scribbles\n"})
    assert any("not a design record; name it 'PREFIX-CODE-<slug>.md'" in m for m in messages(req))


@pytest.mark.parametrize(
    "name, old, new, expected",
    [
        (
            "EX-REC-recorder.md",
            "hands them over.\n",
            "hands them over.\n\n## DR-REC-001 X\n",
            "EX-REC: an external holds no design requirements",
        ),
        (
            "SC-KEEP-keep-a-conversation.md",
            "2. EL-WRITE → EL-WRITE: writes it once",
            "2. The writer writes it",
            "SC-KEEP: a step reads 'N. FROM → TO: what passes",
        ),
        (
            "SC-KEEP-keep-a-conversation.md",
            "asks to hear it (IF-PLAY)",
            "asks to hear it (IF-SRC)",
            "SC-KEEP step 3: IF-SRC does not join EX-USER and EL-APP",
        ),
        (
            "SC-KEEP-keep-a-conversation.md",
            "2. EL-WRITE → EL-WRITE",
            "2. EL-WRITE → DA-TURN",
            "SC-KEEP step 2: DA-TURN is not an element or external",
        ),
        (
            "SC-KEEP-keep-a-conversation.md",
            "## Steps",
            "## Notes",
            "SC-KEEP: a scenario lists its steps under '## Steps'",
        ),
        ("SC-KEEP-keep-a-conversation.md", "UC-01.1", "UC-01.9", "'Realizes' names undefined"),
        (
            "SM-LIFE-conversation-life.md",
            "- Kept → [*]",
            "- Kept, then gone",
            "SM-LIFE: a transition reads '- STATE → STATE: event'",
        ),
        (
            "SM-LIFE-conversation-life.md",
            "## Transitions",
            "## Notes",
            "SM-LIFE: a state machine lists its transitions under '## Transitions'",
        ),
        ("SM-LIFE-conversation-life.md", "**Of:** EL-APP", "**Of:** DA-TURN", "it takes EL- items"),
        (
            "ND-PROD-production.md",
            "Environment",
            "Runtime",
            "ND-HOST: a Node cannot sit inside " "a Runtime",
        ),
        (
            "ND-PROD-production.md",
            "- **Kind:** Environment",
            "- **Kind:** Environment\n- **Parent:** ND-HOST",
            "ND-PROD: an Environment has no parent",
        ),
        ("ND-HOST-host.md", "**Hosts:** EL-APP", "**Hosts:** EL-NONE", "'Hosts' names undefined"),
        ("DA-TURN-turn.md", "**Owner:** EL-STORE", "**Owner:** EX-REC", "it takes EL- items"),
        (
            "DA-CONV-conversation.md",
            "**Relates to:** DA-TURN",
            "**Relates to:** DA-NONE",
            "'Relates to' names undefined DA-NONE",
        ),
        (
            "CC-LOG-logging.md",
            "trace down from EL-STORE",
            "trace down from EL-NONE",
            "CC-LOG: 'Applies to': scope names undefined EL-NONE",
        ),
        (
            "VW-CTX-context.md",
            "**Viewpoint:** Context",
            "**Viewpoint:** Mood",
            "viewpoint must be one of Context, Structure, Data, Deployment, Traceability",
        ),
    ],
)
def test_kind_errors_are_reported(tmp_path, name, old, new, expected):
    found = messages(full(tmp_path, **{name: (old, new)}))
    assert any(expected in m for m in found), found


@pytest.mark.parametrize(
    "source, doc, expected",
    [
        ("EL-SYS", "EL-WRITE", True),
        ("EL-WRITE", "EL-SYS", False),
        ("EL-STORE", "EL-STORE", False),
        ("IF-PLAY", "EL-WRITE", True),
        ("IF-PLAY", "EL-STORE", False),
        ("EL-APP", "IF-PLAY", True),
        ("DA-CONV", "EL-WRITE", True),
        ("DA-CONV", "EL-SYS", False),
        ("SM-LIFE", "EL-WRITE", True),
        ("SC-KEEP", "EL-WRITE", True),
        ("CC-LOG", "EL-WRITE", True),
        ("CC-LOG", "EL-SYS", False),
        ("ND-PROD", "ND-HOST", True),
        ("ND-HOST", "ND-PROD", False),
        ("ND-HOST", "EL-WRITE", True),
    ],
)
def test_what_a_record_covers(tmp_path, source, doc, expected):
    req = full(tmp_path)
    graph = build_graph(req)
    by_id = {d.id: d for d in load_design(design_dir(req))[0]}
    assert covers(by_id[source], by_id[doc], by_id, graph) is expected


def test_a_requirement_outside_a_concept_scope_is_flagged(tmp_path):
    req = full(tmp_path, **{"CC-LOG-logging.md": ("trace down from EL-STORE", "EL-SYS")})
    assert findings(req, "design-traces-up", "domain Design") == [
        "DR-WRITE-001 satisfies DR-LOG-001 of CC-LOG, which does not cover EL-WRITE; "
        "satisfy the requirement it flows from"
    ]


def test_hand_drawn_pictures_are_flagged_and_written_maps_are_not(tmp_path):
    sketch = (
        "## Sketch\n\n```mermaid\nflowchart LR\n    A --> B\n```\n\n![map](map.png)\n\n## Overview"
    )
    req = full(tmp_path, **{"EL-SYS-conversation-keeper.md": ("## Overview", sketch)})
    assert (
        findings(req, "views-from-records", "domain Design")
        == ["picture drawn by hand; record what it shows and let a view map it"] * 2
    )


@pytest.mark.parametrize(
    "scope, items",
    [
        ("neighborhood of DA-CONV within 1", "DA-CONV EL-STORE DA-TURN IF-PLAY"),
        (
            "trace down from UC-01.1",
            "UC-01.1 REQ-01.1.1 REQ-01.1.2 DR-SYS-001 DR-STORE-001 " "DR-WRITE-001 SC-KEEP",
        ),
        ("trace up from SC-KEEP", "SC-KEEP UC-01.1 CAP-01"),
        ("neighborhood of ND-HOST within 1", "ND-HOST ND-PROD EL-APP"),
    ],
)
def test_scope_follows_every_kind_of_link(tmp_path, scope, items):
    found, problems = resolve(scope, build_graph(full(tmp_path)))
    assert problems == []
    assert found == set(items.split())


# ---- scope ------------------------------------------------------------------------------------


@pytest.mark.parametrize(
    "scope, items",
    [
        ("domain Design", "EL-SYS DR-SYS-001 EL-STORE DR-STORE-001 EX-REC IF-SRC DR-SRC-001"),
        ("domain Intent", "CAP-01 UC-01.1 REQ-01.1.1 REQ-01.1.2 UC-01.2 REQ-01.2.1"),
        ("REQ-01.1.2, REQ-01.2.1; domain Policies", "REQ-01.1.2 REQ-01.2.1"),
        ("trace down from REQ-01.1.1", "REQ-01.1.1 DR-SYS-001 DR-STORE-001"),
        ("trace down from EL-SYS", "EL-SYS DR-SYS-001 EL-STORE DR-STORE-001 IF-SRC DR-SRC-001"),
        (
            "trace up from DR-STORE-001",
            "DR-STORE-001 EL-STORE EL-SYS DR-SYS-001 REQ-01.1.1 UC-01.1 CAP-01",
        ),
        ("neighborhood of REQ-01.1.1 within 1", "REQ-01.1.1 UC-01.1 DR-SYS-001"),
        (
            "neighborhood of REQ-01.1.1 within 2",
            "REQ-01.1.1 UC-01.1 DR-SYS-001 CAP-01 REQ-01.1.2 EL-SYS DR-STORE-001",
        ),
    ],
)
def test_scope_terms(tmp_path, scope, items):
    graph = build_graph(write_records(tmp_path, cap=CAP_WIDE))
    found, problems = resolve(scope, graph)
    assert problems == []
    assert found == set(items.split())


@pytest.mark.parametrize(
    "scope, problem",
    [
        ("trace sideways from CAP-01", "cannot read scope term 'trace sideways from CAP-01'"),
        ("domain Elsewhere", "unknown domain 'Elsewhere'"),
        ("trace down from CAP-09", "scope names undefined CAP-09"),
        ("REQ-01.1.1, soon", "cannot read scope term 'REQ-01.1.1, soon'"),
        ("", "empty scope"),
    ],
)
def test_scope_problems(tmp_path, scope, problem):
    graph = build_graph(write_records(tmp_path))
    assert any(problem in p for p in resolve(scope, graph)[1])


# ---- policies ---------------------------------------------------------------------------------


def test_repository_policies_are_well_formed():
    policies, issues = load_policies(policies_dir(DOCS))
    assert issues == []
    assert all(p.fields["Mode"] == "Warn" for p in policies)
    assert all(p.fields.get("Rests on") for p in policies if p.fields["Status"] == "Active")


def test_policy_record_passes(tmp_path):
    req = write_policy(write(tmp_path / "requirements"))
    assert messages(req) == []
    index = (policies_dir(req) / "INDEX.md").read_text(encoding="utf-8")
    assert (
        "| [POL-0001 Intent names no solution](POL-0001-intent-names-no-solution.md)"
        " | Active | Warn | domain Intent (3) | solution-terms | — |"
    ) in index


def test_warn_passes_and_block_fails(tmp_path, capsys):
    cap = CAP.replace("unchanged.", "unchanged in the database.")
    req = write_policy(write(tmp_path / "requirements", cap))
    assert main(["check", "--dir", str(req)]) == 0
    out = capsys.readouterr()
    assert "warning: POL-0001: solution-specific term 'database'" in out.out
    assert "requirements OK, 1 warning(s)" in out.out
    write_policy(req, mode="Block")
    assert main(["check", "--dir", str(req)]) == 1
    assert "1 problem(s)" in capsys.readouterr().err


@pytest.mark.parametrize(
    "field, value, expected",
    [
        ("mode", "Shout", "mode must be one of Warn, Block"),
        ("status", "Maybe", "status must be one of Active, Retired"),
        ("check_name", "no-such-check", "unknown check 'no-such-check'"),
        ("scope", "domain Elsewhere", "Applies to: unknown domain 'Elsewhere'"),
        ("scope", "the requirements", "Applies to: cannot read scope term"),
        ("rests", "DEC-0042", "rests on undefined decision DEC-0042"),
        ("rests", "the owner", "'Rests on' names no decision"),
    ],
)
def test_policy_errors_are_reported(tmp_path, field, value, expected):
    req = write_policy(write(tmp_path / "requirements"), **{field: value})
    found = messages(req)
    assert any(expected in m for m in found), found


def test_retired_policy_does_not_run(tmp_path):
    cap = CAP.replace("unchanged.", "unchanged in the database.")
    req = write(tmp_path / "requirements", cap)
    write_policy(req, check_name="a-check-since-removed", status="Retired")
    assert messages(req) == []


def test_policy_reports_only_inside_its_scope(tmp_path):
    cap = CAP_WIDE.replace("unchanged.", "unchanged in the database.").replace(
        "on request.", "from the database on request."
    )
    req = write(tmp_path / "requirements", cap)
    write_policy(req, scope="trace down from UC-01.2")
    found = [(i.line, i.message) for i in check(req)]
    text = "The system shall forget a conversation from the database on request."
    line = cap.splitlines().index(text) + 1
    assert found == [(line, "POL-0001: solution-specific term 'database'")]


def test_intent_refers_only_to_intent(tmp_path):
    cap = CAP.replace(
        "- **Acceptance:**", "- **Rationale:** As DEC-0001 decided.\n- **Acceptance:**"
    )
    req = write_decisions(tmp_path, cap=cap)
    write_policy(req, "refers-only-to-intent", title="Intent stands on its own")
    found = [(i.severity, i.message) for i in check(req)]
    assert found == [
        ("warning", "POL-0001: refers to DEC-0001 (Decisions); state the need in its own words")
    ]


def findings(req: Path, check_name: str, scope: str):
    write_policy(req, check_name, title="A rule", scope=scope)
    return [i.message.removeprefix("POL-0001: ") for i in check(req) if i.severity == "warning"]


def test_decision_need_without_a_requirement_is_flagged(tmp_path):
    record = DECISION.replace(
        "Originals must stay unchanged (REQ-01.1.1).",
        "Originals must stay unchanged (REQ-01.1.1). Each copy must be signed by its owner.",
    )
    req = write_decisions(tmp_path, {"DEC-0001-keep-originals-in-plain-files.md": record})
    found = findings(req, "needs-cite-requirements", "domain Decisions")
    assert len(found) == 1, found
    assert "states a need no requirement holds: 'Each copy must be signed" in found[0]


def test_decision_need_with_a_dotted_id_is_not_split(tmp_path):
    record = DECISION.replace(
        "Originals must stay unchanged (REQ-01.1.1).",
        "As REQ-01.1.1 says, originals must stay\nunchanged.",
    )
    req = write_decisions(tmp_path, {"DEC-0001-keep-originals-in-plain-files.md": record})
    assert findings(req, "needs-cite-requirements", "domain Decisions") == []


def test_design_narrative_needs_a_requirement_but_design_requirements_do_not(tmp_path):
    change = ("It keeps conversations", "It must never lose one. It keeps conversations")
    req = write_records(tmp_path, **{"EL-SYS-conversation-keeper.md": change})
    found = findings(req, "needs-cite-requirements", "domain Design")
    assert len(found) == 1 and "'It must never lose one.'" in found[0], found
    assert findings(req, "needs-cite-requirements", "domain Decisions") == []


def test_decision_code_block_is_flagged(tmp_path):
    record = DECISION.replace(
        "Keep each original as a plain file that nothing rewrites.",
        "Keep each original as a plain file.\n\n```\nopen(path, 'x')\n```",
    )
    req = write_decisions(tmp_path, {"DEC-0001-keep-originals-in-plain-files.md": record})
    assert findings(req, "no-code-blocks", "domain Decisions") == [
        "code block; link to the code or a plan instead"
    ]
    assert findings(req, "no-code-blocks", "domain Intent") == []


def test_design_requirement_tracing_to_nothing_is_flagged(tmp_path):
    change = ("- **Satisfies:** DR-SYS-001\n", "")
    req = write_records(tmp_path, **{S: change})
    assert findings(req, "design-traces-up", "domain Design") == [
        "DR-STORE-001 traces to nothing; name what it satisfies, or mark it Derived with the reason"
    ]


def test_design_requirement_satisfying_a_sibling_is_flagged(tmp_path):
    docs = dict(DESIGN)
    docs["EL-VIEW-viewer.md"] = (
        EL_STORE.replace("EL-STORE Original store", "EL-VIEW Viewer")
        .replace("DR-STORE-001", "DR-VIEW-001")
        .replace("- **Satisfies:** DR-SYS-001", "- **Satisfies:** DR-STORE-001")
    )
    req = write_records(tmp_path, docs)
    assert findings(req, "design-traces-up", "domain Design") == [
        "DR-VIEW-001 satisfies DR-STORE-001 of EL-STORE, which does not cover EL-VIEW; "
        "satisfy the requirement it flows from"
    ]


def test_interface_requirement_traces_to_an_element_it_connects(tmp_path):
    fine = ("- **Derived:** The recording tool emits plain text.", "- **Satisfies:** DR-SYS-001")
    req = write_records(tmp_path, **{"IF-SRC-conversation-source.md": fine})
    assert findings(req, "design-traces-up", "domain Design") == []
    wrong = (fine[0], "- **Satisfies:** DR-STORE-001")
    req = write_records(tmp_path / "again", **{"IF-SRC-conversation-source.md": wrong})
    assert findings(req, "design-traces-up", "domain Design") == [
        "DR-SRC-001 satisfies DR-STORE-001 of EL-STORE, which does not cover IF-SRC; "
        "satisfy the requirement it flows from"
    ]


@pytest.mark.parametrize(
    "status, rests, expected",
    [
        ("Accepted", "DEC-0001", []),
        ("Accepted", None, ["POL-0002 rests on no decision; name the one it serves"]),
        ("Proposed", "DEC-0001", ["POL-0002 rests on DEC-0001, which is Proposed"]),
    ],
)
def test_policies_rest_on_accepted_decisions(tmp_path, status, rests, expected):
    record = DECISION.replace("- **Status:** Accepted", f"- **Status:** {status}")
    req = write_decisions(tmp_path, {"DEC-0001-keep-originals-in-plain-files.md": record})
    write_policy(req, "solution-terms", number=2, title="Another rule", rests=rests)
    write_policy(req, "rests-on-decision", title="Rest", scope="POL-0002", rests="DEC-0001")
    found = [i.message for i in check(req) if i.severity == "warning"]
    assert found == [f"POL-0001: {m}" for m in expected]


def test_policy_resting_on_a_superseded_decision_is_flagged(tmp_path):
    older = DECISION.replace("Accepted", "Superseded").replace(
        "- **Applies to:**", "- **Superseded by:** DEC-0002\n- **Applies to:**"
    )
    newer = DECISION.replace(
        "# DEC-0001 Keep originals in plain files", "# DEC-0002 Keep originals"
    )
    newer = newer.replace("- **Applies to:**", "- **Supersedes:** DEC-0001\n- **Applies to:**")
    records = {
        "DEC-0001-keep-originals-in-plain-files.md": older,
        "DEC-0002-keep-originals.md": newer,
    }
    req = write_decisions(tmp_path, records)
    write_policy(req, "rests-on-decision", title="Rest", scope="domain Policies", rests="DEC-0001")
    assert [i.message for i in check(req) if i.severity == "warning"] == [
        "POL-0001: POL-0001 rests on DEC-0001, superseded by DEC-0002; rest on that"
    ]


def test_index_command_writes_the_policy_index(tmp_path):
    req = write_policy(write(tmp_path / "requirements"))
    (policies_dir(req) / "INDEX.md").unlink()
    assert any("missing" in m for m in messages(req))
    assert main(["index", "--dir", str(req)]) == 0
    assert messages(req) == []

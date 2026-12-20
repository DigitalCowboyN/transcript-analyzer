"""The requirement documents pass their own checks, and the checks catch what they claim to."""

from pathlib import Path

import pytest

from tools.requirements.__main__ import main
from tools.requirements.decisions import decisions_dir, render_decision_index, load_decisions
from tools.requirements.decisions import write_decision_index
from tools.requirements.policies import load_policies, policies_dir, write_policy_index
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


def write(tmp_path: Path, cap: str = CAP, readme: str = README) -> Path:
    tmp_path.mkdir(parents=True, exist_ok=True)
    (tmp_path / "README.md").write_text(readme, encoding="utf-8")
    (tmp_path / "CAP-01-capture-conversations.md").write_text(cap, encoding="utf-8")
    write_index(tmp_path)
    return tmp_path


def messages(directory: Path):
    return [issue.message for issue in check(directory)]


POLICY = """# POL-{number:04d} {title}

- **Domain:** {domain}
- **Applies to:** The records the check reads
- **Mode:** {mode}
- **Check:** {check}
- **Decided by:** Owner
- **Date:** 2026-12-20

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
    check_name: str = "intent-solution-terms",
    mode: str = "Warn",
    number: int = 1,
    title: str = "Intent names no solution",
    domain: str = "Intent",
) -> Path:
    """A policy record next to the requirements in ``req``, with a fresh policy index."""
    directory = policies_dir(req)
    directory.mkdir(parents=True, exist_ok=True)
    text = POLICY.format(number=number, title=title, domain=domain, mode=mode, check=check_name)
    (directory / f"POL-{number:04d}-{slugify(title)}.md").write_text(text, encoding="utf-8")
    write_policy_index(directory)
    return req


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

- **Kind:** Design element
- **Status:** Accepted
- **Date:** 2026-12-20
- **Decided by:** Owner
- **Satisfies:** REQ-01.1.1

## Context

Originals must stay unchanged (REQ-01.1.1).

## Decision

Keep each original as a plain file that nothing rewrites.

## Alternatives considered

A database row, which an update could change in place.

## Consequences

Anyone can compare an original with its first copy.
"""


def write_decisions(tmp_path: Path, records=None, readme: str = README) -> Path:
    """Requirements in tmp_path/requirements and records in tmp_path/design/decisions."""
    req = tmp_path / "requirements"
    req.mkdir(parents=True)
    write(req, readme=readme)
    directory = decisions_dir(req)
    directory.mkdir(parents=True)
    for name, text in (records or {"DEC-0001-keep-originals-in-plain-files.md": DECISION}).items():
        (directory / name).write_text(text, encoding="utf-8")
    write_decision_index(directory)
    return req


def test_repository_decisions_are_indexed():
    directory = decisions_dir(DOCS)
    decisions, issues = load_decisions(directory)
    assert issues == []
    if decisions:
        index = (directory / "INDEX.md").read_text(encoding="utf-8")
        assert index == render_decision_index(decisions)


def test_decisions_live_next_to_the_requirements(tmp_path):
    assert decisions_dir(tmp_path / "docs" / "requirements") == tmp_path / "docs/design/decisions"


def test_decision_record_passes(tmp_path):
    assert messages(write_decisions(tmp_path)) == []


def test_decision_index_lists_records(tmp_path):
    req = write_decisions(tmp_path)
    text = (decisions_dir(req) / "INDEX.md").read_text(encoding="utf-8")
    assert (
        "| [DEC-0001 Keep originals in plain files](DEC-0001-keep-originals-in-plain-files.md)"
        " | Design element | Accepted | REQ-01.1.1 |"
    ) in text


@pytest.mark.parametrize(
    "old, new, expected",
    [
        ("- **Kind:** Design element", "- **Kind:** Vibe", "kind must be one of"),
        ("- **Status:** Accepted", "- **Status:** Maybe", "status must be one of"),
        ("2026-12-20", "20 Dec 2026", "date must read YYYY-MM-DD"),
        ("REQ-01.1.1", "REQ-09.9.9", "satisfies undefined REQ-09.9.9"),
        ("- **Satisfies:** REQ-01.1.1", "- **Satisfies:** not yet", "names no requirement"),
        ("- **Decided by:** Owner\n", "", "missing 'Decided by'"),
        ("- **Kind:**", "- **Flavor:**", "unknown field 'Flavor'"),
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


def test_decision_file_name_must_match(tmp_path):
    found = messages(write_decisions(tmp_path, {"DEC-0002-keep-originals.md": DECISION}))
    assert any("file name does not match DEC-0001" in m for m in found)
    assert any("file name should end 'keep-originals-in-plain-files.md'" in m for m in found)


def test_supersede_links_must_go_both_ways(tmp_path):
    newer = DECISION.replace(
        "# DEC-0001 Keep originals in plain files", "# DEC-0002 Keep originals"
    ).replace("- **Satisfies:**", "- **Supersedes:** DEC-0001\n- **Satisfies:**")
    records = {
        "DEC-0001-keep-originals-in-plain-files.md": DECISION,
        "DEC-0002-keep-originals.md": newer,
    }
    found = messages(write_decisions(tmp_path, records))
    assert "DEC-0001 does not say it is superseded by DEC-0002" in found
    older = DECISION.replace("Accepted", "Superseded").replace(
        "- **Satisfies:**", "- **Superseded by:** DEC-0002\n- **Satisfies:**"
    )
    records["DEC-0001-keep-originals-in-plain-files.md"] = older
    assert messages(write_decisions(tmp_path / "again", records)) == []


def test_stale_decision_index_is_reported(tmp_path):
    req = write_decisions(tmp_path)
    record = decisions_dir(req) / "DEC-0001-keep-originals-in-plain-files.md"
    record.write_text(DECISION.replace("Accepted", "Withdrawn"), encoding="utf-8")
    assert any("out of date" in m for m in messages(req))


def test_requirements_may_reference_decisions(tmp_path):
    readme = README + "\nThe languages are in DEC-0001; DEC-0002 is not written yet.\n"
    found = messages(write_decisions(tmp_path, readme=readme))
    assert found == ["reference to undefined DEC-0002"]


def test_index_command_writes_the_decision_index(tmp_path, capsys):
    req = write_decisions(tmp_path)
    (decisions_dir(req) / "INDEX.md").unlink()
    assert main(["index", "--dir", str(req)]) == 0
    assert (decisions_dir(req) / "INDEX.md").is_file()


# ---- policies ---------------------------------------------------------------------------------


def test_repository_policies_are_well_formed():
    policies, issues = load_policies(policies_dir(DOCS))
    assert issues == []
    assert {p.fields["Domain"] for p in policies} == {"Intent", "Design"}
    assert all(p.fields["Mode"] == "Warn" for p in policies)


def test_policy_record_passes(tmp_path):
    req = write_policy(write(tmp_path / "requirements"))
    assert messages(req) == []
    index = (policies_dir(req) / "INDEX.md").read_text(encoding="utf-8")
    assert (
        "| [POL-0001 Intent names no solution](POL-0001-intent-names-no-solution.md)"
        " | Intent | Warn | intent-solution-terms |"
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
        ("domain", "Testing", "domain must be one of Intent, Design"),
        ("check_name", "no-such-check", "unknown check 'no-such-check'"),
        ("domain", "Design", "check 'intent-solution-terms' is for the Intent domain"),
    ],
)
def test_policy_errors_are_reported(tmp_path, field, value, expected):
    req = write_policy(write(tmp_path / "requirements"), **{field: value})
    found = messages(req)
    assert any(expected in m for m in found), found


def test_intent_must_not_refer_to_design(tmp_path):
    cap = CAP.replace(
        "- **Acceptance:**", "- **Rationale:** As DEC-0001 decided.\n- **Acceptance:**"
    )
    req = write_decisions(tmp_path)
    (req / "CAP-01-capture-conversations.md").write_text(cap, encoding="utf-8")
    write_index(req)
    write_policy(req, "intent-no-design-references", title="Intent stands without design")
    found = [i for i in check(req) if i.message.startswith("POL-0001")]
    assert [(i.severity, i.message) for i in found] == [
        ("warning", "POL-0001: refers to design record DEC-0001; state the need instead")
    ]


def design_findings(tmp_path, record: str, check_name: str = "design-needs-cite-requirements"):
    req = write_decisions(tmp_path, {"DEC-0001-keep-originals-in-plain-files.md": record})
    write_policy(req, check_name, title="Design rule", domain="Design")
    return [i.message.removeprefix("POL-0001: ") for i in check(req) if i.severity == "warning"]


def test_design_need_without_a_requirement_is_flagged(tmp_path):
    record = DECISION.replace(
        "Originals must stay unchanged (REQ-01.1.1).",
        "Originals must stay unchanged (REQ-01.1.1). Each copy must be signed by its owner.",
    )
    found = design_findings(tmp_path, record)
    assert len(found) == 1, found
    assert "DEC-0001: states a need no requirement holds: 'Each copy must be signed" in found[0]


def test_design_need_with_a_dotted_id_is_not_split(tmp_path):
    record = DECISION.replace(
        "Originals must stay unchanged (REQ-01.1.1).",
        "As REQ-01.1.1 says, originals must stay\nunchanged.",
    )
    assert design_findings(tmp_path, record) == []


def test_design_must_satisfy_a_requirement(tmp_path):
    record = DECISION.replace("- **Satisfies:** REQ-01.1.1", "- **Satisfies:** UC-01.1")
    assert design_findings(tmp_path, record) == [
        "DEC-0001: satisfies no requirement, only use cases or capabilities"
    ]


def test_design_code_block_is_flagged(tmp_path):
    record = DECISION.replace(
        "Keep each original as a plain file that nothing rewrites.",
        "Keep each original as a plain file.\n\n```\nopen(path, 'x')\n```",
    )
    assert design_findings(tmp_path, record, "design-holds-no-code") == [
        "DEC-0001: code block; link to the code or a plan instead"
    ]


def test_index_command_writes_the_policy_index(tmp_path):
    req = write_policy(write(tmp_path / "requirements"))
    (policies_dir(req) / "INDEX.md").unlink()
    assert any("missing" in m for m in messages(req))
    assert main(["index", "--dir", str(req)]) == 0
    assert messages(req) == []

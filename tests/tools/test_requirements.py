"""The requirement documents pass their own checks, and the checks catch what they claim to."""

from pathlib import Path

import pytest

from tools.requirements.__main__ import main
from tools.requirements.core import (
    DEFAULT_DIR,
    anchor,
    check,
    load,
    render_index,
    slugify,
    solution_terms,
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

**Sources.** CAP:import-transcripts (a JSON upload endpoint).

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
    (tmp_path / "README.md").write_text(readme, encoding="utf-8")
    (tmp_path / "CAP-01-capture-conversations.md").write_text(cap, encoding="utf-8")
    write_index(tmp_path)
    return tmp_path


def messages(directory: Path):
    return [issue.message for issue in check(directory)]


def test_repository_requirements_pass():
    assert [str(i) for i in check(DOCS)] == []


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


def test_solution_terms_are_flagged_outside_sources(tmp_path):
    cap = CAP.replace("unchanged.", "unchanged in the database.")
    found = [i for i in check(write(tmp_path, cap)) if "solution-specific" in i.message]
    assert [i.message for i in found] == ["solution-specific term 'database'"]  # Sources exempt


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


def test_wrapped_sources_paragraph_is_exempt(tmp_path):
    cap = CAP.replace(
        "**Sources.** CAP:import-transcripts (a JSON upload endpoint).",
        "**Sources.** CAP:import-transcripts\n(a JSON upload endpoint).\n\nThe API is next.",
    )
    found = [i.message for i in check(write(tmp_path, cap)) if "solution-specific" in i.message]
    assert found == ["solution-specific term 'API'"]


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

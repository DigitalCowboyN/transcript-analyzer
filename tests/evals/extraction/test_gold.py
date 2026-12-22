"""The gold answers are only worth something if they are honest: every quote occurs in its
transcript, nothing is ambiguous, and the counts agree with data/samples/MANIFEST.md."""

# ce: carries out VER-GCHECK

from pathlib import Path

import pytest

from evals.extraction.model import GoldFile, load_gold
from evals.extraction.score import check_gold

ROOT = Path(__file__).resolve().parents[3]


def _gold_by_stem():
    return {g.stem: g for g in load_gold()}


def test_gold_passes_its_own_check():
    assert check_gold(load_gold(), str(ROOT)) == []


def test_every_sample_transcript_has_gold():
    samples = {p.stem for p in (ROOT / "data" / "samples").glob("*.txt")}
    assert samples and samples <= set(_gold_by_stem())


def test_focus_group_room_mic_split_matches_manifest():
    lines = _gold_by_stem()["focus_group_mixed"].speakers.lines
    raw = (
        (ROOT / "data" / "samples" / "focus_group_mixed.txt")
        .read_text(encoding="utf-8")
        .splitlines()
    )
    room_mic = {n: who for n, who in lines.items() if raw[n - 1].startswith("Room Mic:")}
    counts = {
        name: sum(1 for w in room_mic.values() if w == name)
        for name in ("Marcus", "Denise", "Carlos")
    }
    assert counts == {"Marcus": 11, "Denise": 12, "Carlos": 11}
    assert len(room_mic) == 34


def test_manifest_counts_for_lens_targets():
    gold = _gold_by_stem()
    required = lambda items: [i for i in items if i.required]  # noqa: E731
    ui = gold["user_interview_mature"].persona
    assert len(required(ui.pain_points)) == 3 and len(required(ui.quotable_lines)) == 2
    assert len(required(ui.goals)) >= 3
    raw = gold["persona_interview_raw"].persona
    assert (
        len(required(raw.goals)),
        len(required(raw.pain_points)),
        len(required(raw.quotable_lines)),
    ) == (2, 6, 2)
    mm = gold["team_meeting_mature"].meeting_minutes
    assert (
        len(required(mm.decisions)),
        len(required(mm.action_items)),
        len(required(mm.objectives)),
    ) == (2, 4, 2)
    assert all(i.owner and i.due for i in required(mm.action_items))


# ---- the check catches broken gold (so a passing check means something)

TRANSCRIPT = """---
title: t
---
Ann: We decided to ship the new export flow on Friday.
Bob: I will write the migration guide before then.
Room Mic: This is Cy, the guide should cover Acme Corp accounts too.
"""


def _write(tmp_path, gold_dict):
    (tmp_path / "t.txt").write_text(TRANSCRIPT, encoding="utf-8")
    return [GoldFile.model_validate({"transcript": "t.txt", **gold_dict})]


def _item(i, *evidence, **kw):
    return {"id": i, "description": i, "evidence": list(evidence), **kw}


def test_check_flags_paraphrased_evidence(tmp_path):
    gold = _write(
        tmp_path,
        {"meeting_minutes": {"decisions": [_item("d", "we chose to ship the export flow")]}},
    )
    (problem,) = check_gold(gold, str(tmp_path))
    assert "not_found" in problem


def test_check_flags_overlapping_evidence(tmp_path):
    gold = _write(
        tmp_path,
        {
            "meeting_minutes": {
                "decisions": [
                    _item("a", "We decided to ship the new export flow"),
                    _item("b", "ship the new export flow on Friday"),
                ]
            }
        },
    )
    (problem,) = check_gold(gold, str(tmp_path))
    assert "overlaps" in problem


def test_check_flags_speaker_and_entity_mistakes(tmp_path):
    gold = _write(
        tmp_path,
        {
            "speakers": {
                "lines": {4: "Ann", 6: "Cy", 9: "Nobody"}
            },  # line 5 missing, 9 out of range
            "entities": [
                {
                    "id": "acme",
                    "canonical": "Acme Corp",
                    "type": "org",
                    "surface_forms": ["acme corp"],
                }
            ],
        },
    )
    problems = check_gold(gold, str(tmp_path))
    assert any("line 9" in p for p in problems)
    assert any("labeled line 5 has no gold speaker" in p for p in problems)
    assert any(
        "'acme corp' not in transcript" in p for p in problems
    )  # surface forms are case-sensitive


@pytest.mark.parametrize(
    "stem", ["user_interview_mature", "team_meeting_mature", "persona_interview_raw"]
)
def test_item_ids_are_unique_per_file(stem):
    g = _gold_by_stem()[stem]
    ids = [
        i["id"]
        for sec in (g.persona, g.meeting_minutes)
        if sec
        for cat in sec.model_dump().values()
        if isinstance(cat, list)
        for i in cat
    ]
    assert len(ids) == len(set(ids))

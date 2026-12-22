"""Scoring rules, plus naive baselines on the real gold to show the scores discriminate."""

# ce: carries out VER-SCORER

import datetime
from pathlib import Path

import pytest

from evals.extraction.model import (
    GoldDue,
    GoldEntity,
    GoldItem,
    PredEntity,
    PredItem,
    Prediction,
    load_gold,
)
from evals.extraction.score import (
    due_matches,
    oracle,
    same_person,
    score_all,
    score_entities,
    score_items,
)
from evals.extraction.text import NormalizedText

ROOT = str(Path(__file__).resolve().parents[3])

RAW = (
    "Ann: The sync keeps failing every night and nobody notices until morning. "
    "Ann: Exporting a report takes twenty clicks and I always lose my filters. "
    "Ann: Honestly the dashboard colors are fine, no complaints there at all."
)
NT = NormalizedText(RAW)
GOLD = [
    GoldItem(
        id="sync",
        description="sync fails",
        evidence=["The sync keeps failing every night"],
    ),
    GoldItem(
        id="export",
        description="export is slow",
        evidence=["Exporting a report takes twenty clicks"],
    ),
    GoldItem(
        id="colors",
        description="colors",
        evidence=["the dashboard colors are fine"],
        required=False,
    ),
]


def _p(*quotes, **kw):
    return PredItem(text=kw.pop("text", "x"), quotes=list(quotes), **kw)


def test_perfect_and_empty():
    s = score_items(
        NT,
        GOLD,
        [_p("sync keeps failing every night"), _p("takes twenty clicks and I always")],
    )
    assert (s["recall"], s["precision"], s["f1"], s["grounded"]) == (1.0, 1.0, 1.0, 1.0)
    empty = score_items(NT, GOLD, [])
    assert (empty["recall"], empty["precision"], empty["f1"]) == (0.0, None, 0.0)
    assert [m["id"] for m in empty["missed"]] == ["sync", "export"]


def test_unsupported_ungrounded_duplicate_and_optional():
    s = score_items(
        NT,
        GOLD,
        [
            _p("The sync keeps failing every night"),  # match
            _p(
                "nobody notices until morning", "keeps failing every night and"
            ),  # duplicate of sync
            _p(
                "the dashboard colors are fine"
            ),  # optional gold: supported, no recall credit needed
            _p("the sync is unreliable and slow"),  # paraphrase: not found -> ungrounded
            _p("I always lose my filters"),  # real text, but no gold item -> unsupported
        ],
    )
    assert s["required_hit"] == 1 and s["optional_hit"] == 1
    assert (s["duplicates"], s["ungrounded"], s["unsupported"]) == (1, 1, 1)
    assert s["precision"] == 3 / 5 and s["grounded"] == 4 / 5 and s["recall"] == 0.5


def test_one_prediction_credits_one_gold_item():
    whole = (
        "The sync keeps failing every night and nobody notices until morning. "
        "Ann: Exporting a report takes twenty clicks"
    )
    s = score_items(NT, GOLD, [_p(whole)])
    assert s["required_hit"] == 1


def test_quotable_lines_ground_on_their_own_text():
    s = score_items(
        NT,
        GOLD,
        [PredItem(text="Exporting a report takes twenty clicks")],
        quote_is_text=True,
    )
    assert s["required_hit"] == 1 and s["grounded"] == 1.0


def test_action_item_owner_and_due():
    gold = [
        GoldItem(
            id="a",
            description="a",
            evidence=["The sync keeps failing every night"],
            owner=["Ann", "Ann Lee"],
            due=GoldDue(date=datetime.date(2026, 3, 27), aliases=["march 27"]),
        )
    ]
    right = score_items(
        NT,
        gold,
        [
            _p(
                "sync keeps failing every night",
                owner="ann lee",
                due="Friday, March 27th",
            )
        ],
    )
    wrong = score_items(
        NT, gold, [_p("sync keeps failing every night", owner="Bob", due="2026-03-28")]
    )
    assert (right["owner_correct"], right["due_correct"]) == (1, 1)
    assert (wrong["owner_correct"], wrong["due_correct"], wrong["owner_checked"]) == (
        0,
        0,
        1,
    )


@pytest.mark.parametrize(
    "pred,gold,ok",
    [
        ("Ravi", "Ravi Okafor", True),
        ("ravi okafor", "Ravi Okafor", True),
        ("Priya Nandan", "Priya Nair", False),
        ("Speaker 2", "Speaker 1", False),
        ("Speaker 1", "Speaker 1", True),
        (None, "Ann", False),
    ],
)
def test_same_person(pred, gold, ok):
    assert same_person(pred, gold) is ok


@pytest.mark.parametrize(
    "pred,ok",
    [
        ("2026-03-19", True),
        ("Thursday", True),
        ("this Thursday (Mar 19)", True),
        ("2026-03-20", False),
        ("next week", False),
        (None, False),
    ],
)
def test_due_matches(pred, ok):
    assert (
        due_matches(
            pred,
            GoldDue(date=datetime.date(2026, 3, 19), aliases=["thursday", "march 19"]),
        )
        is ok
    )


def test_entities_split_merge_and_missed_form():
    gold = [
        GoldEntity(
            id="acme",
            canonical="Acme Corp",
            type="org",
            surface_forms=["Acme Corp", "Acme"],
        ),
        GoldEntity(
            id="ll",
            canonical="Ledgerline",
            type="product",
            surface_forms=["Ledgerline"],
        ),
    ]
    good = score_entities(
        gold,
        [
            PredEntity(name="Acme Corp", mentions=["Acme's"]),
            PredEntity(name="Ledgerline"),
        ],
    )
    assert (good["recall"], good["form_coverage"], good["splits"], good["merges"]) == (
        1.0,
        1.0,
        0,
        [],
    )
    split = score_entities(
        gold,
        [
            PredEntity(name="Acme Corp"),
            PredEntity(name="Acme"),
            PredEntity(name="Ledgerline"),
        ],
    )
    assert split["splits"] == 1
    merged = score_entities(gold, [PredEntity(name="Ledgerline", mentions=["Acme Corp"])])
    assert len(merged["merges"]) == 1
    missed = score_entities(gold, [PredEntity(name="Acme Corp"), PredEntity(name="Ledgerline")])
    assert missed["form_coverage"] == 2 / 3


# ---- the real gold: oracle is perfect; naive baselines score low where they should


@pytest.fixture(scope="module")
def gold():
    return load_gold()


def _predictions(gold, make):
    return {g.stem: Prediction.model_validate(make(g)) for g in gold}


def test_oracle_scores_perfectly(gold):
    r = score_all(gold, _predictions(gold, oracle), ROOT)
    s = r["summary"]
    for section in ("persona", "meeting_minutes"):
        for cat, m in s[section].items():
            assert (m["recall"], m["precision"], m["grounded"]) == (1.0, 1.0, 1.0), (
                section,
                cat,
            )
    assert (
        s["meeting_minutes"]["action_items"]["owner_correct"]
        == s["meeting_minutes"]["action_items"]["owner_checked"]
    )
    assert s["speakers"]["relabel_named_accuracy"] == 1.0
    assert s["entities"]["cross_file"]["rate"] == 1.0 and r["missing_predictions"] == []


def test_missing_prediction_files_score_zero(gold):
    r = score_all(gold, {}, ROOT)
    assert len(r["missing_predictions"]) == len(gold)
    assert r["summary"]["persona"]["all"]["recall"] == 0.0


def test_keeping_printed_labels_fails_the_shared_mic(gold):
    """A system that never splits "Room Mic" gets the easy lines right and every shared-mic line
    wrong; mapped to the best single person it is right only for Denise's 12 of 34 lines.
    """

    def printed(g):
        if g.speakers is None:
            return {}
        raw = (Path(ROOT) / g.transcript).read_text(encoding="utf-8").splitlines()
        return {"speakers": {n: raw[n - 1].split(":", 1)[0] for n in g.speakers.lines}}

    s = score_all(gold, _predictions(gold, printed), ROOT)["summary"]["speakers"]
    assert s["relabel_named_accuracy"] == 0.0
    assert s["relabel_cluster_accuracy"] == pytest.approx(12 / 34)
    assert s["named_accuracy"] == pytest.approx((82 - 34) / 82)


def test_anonymous_but_correct_split_gets_cluster_credit(gold):
    def anon(g):
        if g.speakers is None:
            return {}
        names = {"Marcus": "Voice A", "Denise": "Voice B", "Carlos": "Voice C"}
        return {"speakers": {n: names.get(s, s) for n, s in g.speakers.lines.items()}}

    s = score_all(gold, _predictions(gold, anon), ROOT)["summary"]["speakers"]
    assert s["relabel_named_accuracy"] == 0.0 and s["relabel_cluster_accuracy"] == 1.0


def test_every_sentence_as_a_pain_point_has_high_recall_low_precision(gold):
    """Dumping every sentence of the transcript as a pain point finds most of them but is
    mostly noise, which is what precision is for."""
    import re

    def dump(g):
        if g.persona is None:
            return {}
        raw = (Path(ROOT) / g.transcript).read_text(encoding="utf-8")
        sentences = [s for s in re.split(r"(?<=[.?!])\s+", raw) if len(s.split()) >= 3]
        return {"persona": {"pain_points": [{"text": s, "quotes": [s]} for s in sentences]}}

    m = score_all(gold, _predictions(gold, dump), ROOT)["summary"]["persona"]["pain_points"]
    assert m["recall"] >= 0.8
    assert m["precision"] < 0.25


def test_lowercase_name_breaks_cross_file_consistency(gold):
    def naive(g):
        if g.entities is None:
            return {}
        # name each entity by the first surface form seen in this file
        return {
            "entities": [
                {"name": e.surface_forms[0], "mentions": e.surface_forms} for e in g.entities
            ]
        }

    cf = score_all(gold, _predictions(gold, naive), ROOT)["summary"]["entities"]["cross_file"]
    acme = next(row for row in cf["entities"] if row["id"] == "acme-corp")
    assert not acme["consistent"] and acme["names"]["stakeholder_review_mixed"] == "acme corp"

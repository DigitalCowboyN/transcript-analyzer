"""Quote location: tolerant of case and punctuation, strict about words and their order."""

# ce: carries out VER-OVERLAP

from evals.extraction.text import (
    LOCATED,
    MAX_QUOTE_CHARS,
    NOT_FOUND,
    TOO_LONG,
    TOO_SHORT,
    NormalizedText,
    hits,
    locate,
    normalize,
)

RAW = (
    "Jordan: I shouldn't have to teach the app the same lesson twice. Acme's dashboard — it's fine."
)


def test_normalize_collapses_case_and_punctuation():
    assert normalize("  It's  the SAME—lesson, twice! ") == "its the same lesson twice"
    assert normalize("it\u2019s") == normalize("it's") == "its"  # contractions stay one word


def test_locate_ignores_case_punctuation_and_curly_quotes():
    loc = locate(
        NormalizedText(RAW),
        "I SHOULDN\u2019T have to teach the app, the same lesson twice",
    )
    assert loc.status == LOCATED
    ((start, end),) = loc.spans
    assert RAW[start:end] == "I shouldn't have to teach the app the same lesson twice"


def test_locate_is_strict_about_words():
    nt = NormalizedText(RAW)
    assert locate(nt, "I should not have to teach the app").status == NOT_FOUND  # paraphrase
    assert locate(nt, "have to teach app the").status == NOT_FOUND  # word dropped / reordered


def test_locate_matches_whole_words_only():
    nt = NormalizedText("the macme dashboard is fine today")
    assert locate(nt, "acme dashboard is").status == NOT_FOUND


def test_ellipsis_pieces_are_located_separately():
    loc = locate(NormalizedText(RAW), "I shouldn't have to... the same lesson twice")
    assert loc.status == LOCATED and len(loc.spans) == 2


def test_short_and_long_quotes_are_not_credited():
    nt = NormalizedText(RAW)
    assert locate(nt, "it's fine").status == TOO_SHORT
    assert locate(nt, "x " * MAX_QUOTE_CHARS).status == TOO_LONG


def test_hits_needs_half_of_the_shorter_span():
    assert hits((0, 100), (10, 30)) == 20  # quote contains the evidence
    assert hits((0, 10), (5, 100)) == 5  # half the quote lies in the evidence
    assert hits((0, 10), (8, 100)) == 0  # only 2 of 10 chars overlap
    assert hits((0, 10), (20, 30)) == 0

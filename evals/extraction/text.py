"""Locate verbatim quotes in a transcript, tolerant of case and punctuation.

A quote is matched against a normalized view of the transcript (lowercased, apostrophes
dropped, every other run of non-alphanumeric characters collapsed to one space), and its position is mapped back to
character offsets in the original text. "Verbatim" therefore means "the same words in the same
order"; a dropped comma or a curly-vs-straight apostrophe does not break a match, a paraphrase
does. A quote may elide text with an ellipsis; each piece is located separately.
"""

# ce: implements EL-OVERLAP

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import List, Tuple

Span = Tuple[int, int]  # [start, end) character offsets in the original transcript

MIN_QUOTE_WORDS = 3  # shorter pieces ("yes", "big time") are too ambiguous to ground anything
MAX_QUOTE_CHARS = 1000  # longer quotes are not specific enough to credit

_ELLIPSIS = re.compile(r"\.{3,}|\u2026")
_APOSTROPHES = frozenset("'\u2019\u02bc")  # dropped, not spaced: "it's" -> "its" (one word)

# Quote statuses.
LOCATED = "located"
NOT_FOUND = "not_found"
TOO_SHORT = "too_short"
TOO_LONG = "too_long"


def normalize(text: str) -> str:
    """Lowercase, drop apostrophes, and collapse every other run of non-alphanumeric
    characters to a single space."""
    out: List[str] = []
    pending_space = False
    for ch in text:
        if ch in _APOSTROPHES:
            continue
        if ch.isalnum():
            if pending_space and out:
                out.append(" ")
            pending_space = False
            out.append(ch.lower())
        else:
            pending_space = True
    return "".join(out)


class NormalizedText:
    """A transcript's normalized form plus a map from each normalized char to its source offset."""

    def __init__(self, raw: str):
        self.raw = raw
        chars: List[str] = []
        offsets: List[int] = []
        pending_space = False
        for i, ch in enumerate(raw):
            if ch in _APOSTROPHES:
                continue
            if ch.isalnum():
                if pending_space and chars:
                    chars.append(" ")
                    offsets.append(i)
                pending_space = False
                for low in ch.lower():  # lower() can expand a char; keep the source offset
                    chars.append(low)
                    offsets.append(i)
            else:
                pending_space = True
        self.text = "".join(chars)
        self._offsets = offsets

    def find_all(self, needle: str) -> List[Span]:
        """Every whole-word occurrence of an already-normalized needle, as source spans."""
        spans: List[Span] = []
        if not needle:
            return spans
        start = 0
        while True:
            i = self.text.find(needle, start)
            if i < 0:
                return spans
            j = i + len(needle)
            left_ok = i == 0 or self.text[i - 1] == " "
            right_ok = j == len(self.text) or self.text[j] == " "
            if left_ok and right_ok:
                spans.append((self._offsets[i], self._offsets[j - 1] + 1))
            start = i + 1


@dataclass
class QuoteLocation:
    quote: str
    status: str
    spans: List[Span] = field(default_factory=list)  # every occurrence of every piece


def locate(transcript: NormalizedText, quote: str) -> QuoteLocation:
    """Find a quote (or each ellipsis-separated piece of it) in the transcript."""
    if len(quote) > MAX_QUOTE_CHARS:
        return QuoteLocation(quote, TOO_LONG)
    pieces = [normalize(p) for p in _ELLIPSIS.split(quote)]
    pieces = [p for p in pieces if len(p.split()) >= MIN_QUOTE_WORDS]
    if not pieces:
        return QuoteLocation(quote, TOO_SHORT)
    spans: List[Span] = []
    for piece in pieces:
        found = transcript.find_all(piece)
        if not found:
            return QuoteLocation(quote, NOT_FOUND)
        spans.extend(found)
    return QuoteLocation(quote, LOCATED, spans)


def overlap(a: Span, b: Span) -> int:
    return max(0, min(a[1], b[1]) - max(a[0], b[0]))


# ce: entrance of IF-HITS
def hits(quote_span: Span, evidence_span: Span) -> int:
    """Overlap in characters if it covers at least half of the shorter span, else 0."""
    ov = overlap(quote_span, evidence_span)
    shorter = min(quote_span[1] - quote_span[0], evidence_span[1] - evidence_span[0])
    return ov if ov > 0 and ov * 2 >= shorter else 0

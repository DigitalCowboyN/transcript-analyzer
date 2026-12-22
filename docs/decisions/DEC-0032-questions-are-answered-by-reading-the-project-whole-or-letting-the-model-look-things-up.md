# DEC-0032 Questions are answered by reading the project whole or letting the model look things up

- **Status:** Accepted
- **Date:** 2026-12-21
- **Decided by:** Owner ("The rest of the decision look good", 2026-12-22)
- **Applies to:** from EL-ASK, EL-SEARCH follow parts, owns; IF-OUTSIDE

## Context

A question is answered from a project's conversations, with every claim cited, or not at all
(REQ-06.4.1 to REQ-06.4.3). Some tens of hour-long conversations fit in one request, though what fits is
more than what is read well (DEC-0020).

## Decision

While a project is within the reading length measured for answering, the request holds all of it, and the
answer rests on everything said. Beyond that, the model is given the means to search the project's words, read its findings and themes, and
open conversations, and does so for as many rounds as it needs, up to a limit. Either way it returns
claims with quotes, which are looked up.

## Alternatives considered

- **Fetch the closest passages first, then answer from those**: one quick request. But it answers from
  whatever happened to resemble the question, and cannot notice what it has not been shown.
- **Search by meaning, over an index of passages**: finds other wordings. But a model that searches
  for itself tries other wordings on its own. The index can be added later as one more means.
- **Answer from findings alone**: small and quick. But it cannot answer what no lens looked for. For the whole company it is
  the first step all the same (DEC-0049).

## Consequences

- Questions over large projects take longer, and the person sees what is being looked at meanwhile.
- The answer says whether it rests on every conversation or on those it looked at.

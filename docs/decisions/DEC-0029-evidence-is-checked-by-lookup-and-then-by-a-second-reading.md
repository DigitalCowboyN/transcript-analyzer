# DEC-0029 Evidence is checked by lookup and then by a second reading

- **Status:** Accepted
- **Date:** 2026-12-21
- **Decided by:** Owner ("The rest of the decision look good", 2026-12-22)
- **Applies to:** from EL-GROUND, EL-SECOND follow parts, provides, owns; EL-PIPE

## Context

Nothing is shown without words from the conversation behind it (REQ-04.1.1, REQ-04.1.2). That the
words are there does not mean that they support the finding: a real quote can stand under a wrong
conclusion.

## Decision

Two checks, by different means. The service looks every quote up in the original by itself. Then a
second request, which sees the finding, its quotes, and the turns around them, but not how the
first one reached it, says whether the words support the finding, partly support it, or do not.
What is not supported is held for review and not shown as a finding.

Who gives the second answer is one of the questions in DEC-0051: "do these words support this?" is what decision models are made for.

## Alternatives considered

- **Lookup alone**: free and certain, but it catches only invented quotes.
- **The provider's own citations**: positions guaranteed by the service. But as of December 2026 they
  cannot be combined with a reply in a fixed shape, and they tie the core promise of the system to
  one provider.
- **Asking the first request to check itself**: no extra cost. But it tends to agree with itself.

## Consequences

- Accepted is that findings get a second look. Who or what gives it waits for the trial (DEC-0051).
- One more request for each lens, much smaller than the first.
- The second reading is part of the method, so its worth shows in the scores. A method without it
  can be compared, and used if it does as well.

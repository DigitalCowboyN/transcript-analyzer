# DEC-0016 Corrections are matched to new results by position and quote

- **Status:** Accepted
- **Date:** 2026-12-21
- **Decided by:** Owner ("The rest of the decision look good", 2026-12-22)
- **Applies to:** from EL-CORR follow parts, owns; from DA-PLACE follow parts

## Context

A correction has to survive re-analysis by any method (REQ-05.3.1) and be attached to what was
said rather than to what the system produced (REQ-05.3.2). The words of the original are the only
thing that stays put when methods change.

## Decision

A correction stores the place it concerns: start and end positions in the original, and the
quoted words. After re-analysis it applies to the new finding of the same type whose evidence
overlaps that place by at least half, the measure the evaluation tool uses. No match, or two
equally good ones, sends the correction to review.

## Alternatives considered

- **Match by meaning**, with a language model: catches rewordings. But it can be wrong without
  a sign, and a correction that silently moves is worse than one that asks.
- **Match by exact position**: simple. But a new method often quotes a little more or less of
  the same passage.

## Consequences

- Finding text can change freely between methods without disturbing corrections.
- A correction to a finding that a better method quotes from elsewhere needs a person's look.

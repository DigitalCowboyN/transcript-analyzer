# DEC-0030 Confidence comes from measured results

- **Status:** Accepted
- **Date:** 2026-12-21
- **Decided by:** Owner ("The rest of the decision look good", 2026-12-22)
- **Applies to:** from EL-CONF, EL-METHOD, EL-REVIEW follow parts

## Context

A confidence has to track how often findings are right (REQ-04.2.2), because people decide from it
what to check.

## Decision

The confidence of a finding is how often findings like it proved right on the reference set: same
method, same type, same verdict of the second reading. As people review real findings, their
corrections refine the figure for that team.

The same holds for judgments of what was meant (DR-JUDGE-001). A model's own share is where this starts, and it is set right by results. DEC-0051 tries that out.

## Alternatives considered

- **Ask the model how sure it is**: simple. But the number means nothing until it is compared with
  results, and then the results are the better number.
- **Run several times and count agreement**: a good sign, at several times the price. It stays open as a
  method version.

## Consequences

- Accepted is that confidence is earned by results. Where the shares come from waits for the trial (DEC-0051).
- Until the reference set has enough answers of a type, confidence for it is coarse: a few bands,
  not fine numbers.

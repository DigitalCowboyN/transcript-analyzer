# DEC-0018 Python for the analysis service and the evaluation tool

- **Status:** Proposed
- **Date:** 2026-12-21
- **Decided by:** Not yet decided
- **Applies to:** from EL-SVC, EL-EVAL follow parts

## Context

The analysis service spends its time waiting: for the outside service, the store, and people. What
it does itself is check shapes, match words, and put data together. The evaluation tool's checker
and scorer are written in Python and work (REQ-08.1.2, REQ-08.1.3).

## Decision

Both are written in Python, with types checked on every change and the shape of all data checked
where it enters.

## Alternatives considered

- **Rust**: catches more mistakes before they run, and is much faster at what it computes. But
  little is computed here, and changing how a method works, which is most of the work at first, takes
  longer.
- **TypeScript for everything**: one language, with types shared by the service and the web app. A
  real advantage. But the scorer would be written again, and the published description of the
  interface already gives the web app its types (DEC-0022).

## Consequences

- Doing many things at once is by waiting on many at once, not by many threads.
- If a unit does turn out slow, such as matching quotes across a large project, that unit alone
  can be replaced.

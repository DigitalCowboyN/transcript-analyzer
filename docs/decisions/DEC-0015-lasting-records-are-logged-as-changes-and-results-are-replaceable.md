# DEC-0015 Lasting records are logged as changes and results are replaceable

- **Status:** Proposed
- **Date:** 2026-12-21
- **Decided by:** Not yet decided
- **Applies to:** EL-STORE, EL-LASTING, EL-PRODUCED, EL-CORR, CC-KEEP

## Context

Only what people supply cannot be made again: originals, context, lens definitions, and
corrections (REQ-10.5.1). Every change to findings and structure has to be on record and
reversible (REQ-05.4.1, REQ-05.4.2). Results change whenever a method improves, and nobody
needs the history of how a machine arrived at them.

## Decision

Lasting records are kept as current state plus a log of changes, written together. The log is
only ever added to, except when a removal erases content (REQ-09.3.1). Produced results are kept
apart, each under a key made from everything that went into it. They can be thrown away and
made again.

## Alternatives considered

- **Everything as events, with views built from them**: one uniform history. But produced
  results need no history of their own, and in the previous project about 40% of the code did
  nothing but move events.
- **Current state only**: the simplest. But it cannot show who changed what, or undo.
- **Files under version control**: history for free. But it has no permissions per project, and
  removing content from its history is hard.

## Consequences

- Improving a method means making results again, never migrating them.
- Showing an analysis as it stood at a past time (REQ-05.4.3) needs the results shown then, since
  a language model does not give the same answer twice. Results that people have seen are kept
  until the owner discards them.

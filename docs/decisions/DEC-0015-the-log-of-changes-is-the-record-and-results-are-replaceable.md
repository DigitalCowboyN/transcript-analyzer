# DEC-0015 The log of changes is the record, and results are replaceable

- **Status:** Accepted
- **Date:** 2026-12-21
- **Decided by:** Owner ("The rest of the decision look good", 2026-12-22)
- **Applies to:** from EL-STORE, EL-CORR, CC-KEEP follow parts

## Context

Only what people supply cannot be made again: originals, context, lens definitions, and
corrections (REQ-10.5.1). Every change to findings and structure has to be on record and
reversible (REQ-05.4.1, REQ-05.4.2). Results change whenever a method improves. For most
of them nobody needs the history. For the context of a statement the owner does: how it was added to, changed, and removed
(REQ-05.5.1).

## Decision

What people give, change, and ask for is kept as the original text and a log of entries. So is every change an
analysis makes to the context of a statement, with the method that made it. The log is the
record. How things stand now is worked out from it when a project is opened. The enriched copy holds it for whoever opens the files, and is
written anew rather than kept in step (DEC-0043). The log is
only ever added to, except when a removal erases content (REQ-09.3.1). Produced results are kept
apart, each under a key made from everything that went into it. They can be thrown away and
made again.

## Alternatives considered

- **Everything as events, results included**: one uniform history. But produced
  results need no history of their own, and in the previous project about 40% of the code did
  nothing but move events.
- **Current state plus a log, written together**: what this decision said at first. Reading needs no working out. But the two can disagree, and
  keeping them from it is what a transaction is for. Working out a conversation takes a fraction of a millisecond.
- **Current state only**: the simplest. But it cannot show who changed what, or undo.
- **Files under version control**: history for free. But removing content from its history is hard, and it records
  that a file changed, not that a person rejected a finding and why.

## Consequences

- Improving a method means making results again, never migrating them.
- Showing an analysis as it stood at a past time (REQ-05.4.3) needs the results shown then, since
  a language model does not give the same answer twice. Results that people have seen are kept
  until the owner discards them.
- No change to how something stands can be made without leaving its entry, since there is no other way to make one.

## Revisions

- 2026-12-22: the current state is no longer stored beside the log (DEC-0017).
- 2026-12-22: changes a method makes to the context of a statement are now in the log, at the owner's request. It said that nobody needs them.

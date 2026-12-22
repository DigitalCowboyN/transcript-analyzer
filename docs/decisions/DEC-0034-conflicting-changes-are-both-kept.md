# DEC-0034 Conflicting changes are both kept

- **Status:** Accepted
- **Date:** 2026-12-21
- **Decided by:** Owner ("The rest of the decision look good", 2026-12-22)
- **Applies to:** from EL-CORR, EL-WFIX follow parts, provides; IF-APP

## Context

When two people change the same thing at once, neither change may be lost (REQ-07.3.4).

## Decision

Each change names the version it was made on, which is the number of the last entry about that thing. The store accepts an entry only if
that still is the last. If not, it returns what came between, and the change is entered beside the first and marked as a
conflict. The first stays in force until a person chooses.

## Alternatives considered

- **Lock what someone is editing**: no conflicts. But locks are forgotten, and block others for hours.
- **The last change wins**: simplest. But it loses the other one without a word.
- **Merge as people type**: suits long shared texts. A finding is a sentence and a few fields, where a
  merge of two opinions is nobody's.

## Consequences

- Conflicts are rare, since most changes are to different findings, but each needs a person.

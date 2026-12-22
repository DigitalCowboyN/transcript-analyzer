# DEC-0038 Real conversations are measured in a private part of the reference set

- **Status:** Accepted
- **Date:** 2026-12-21
- **Decided by:** Owner ("The rest of the decision look good", 2026-12-22)
- **Applies to:** from EL-GOLD, EL-PROMOTE, EL-RUNNER, ND-EVALRT, ND-TESTENV follow parts; IF-AIT

## Context

The five reference conversations were written for the purpose and are easier than real talk. Reviewed
real conversations can join the reference set where their use permits (REQ-08.3.2). This
repository is public.

## Decision

The reference set has two parts of the same shape. The public part is in this repository and holds only
conversations written for it. The private part stays with the running system and is scored there, under
production access. A method needs a score on both.

## Alternatives considered

- **Real conversations with names replaced, in the public part**: one set. But what identifies a person is
  more than names, and what is published stays published.
- **A private repository**: easy to run tests from. But the conversations then live in one more place
  that removals have to reach.

## Consequences

- A change can be tested in public against the public part only. The owner runs the private part before a
  method goes into use.

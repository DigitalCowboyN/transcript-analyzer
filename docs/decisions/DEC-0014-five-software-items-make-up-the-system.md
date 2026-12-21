# DEC-0014 Five software items make up the system

- **Status:** Accepted
- **Date:** 2026-12-21
- **Decided by:** Owner (2026-12-21: approved the proposed split into five)
- **Applies to:** EL-SYS, EL-SVC, EL-WEB, EL-STORE, EL-LANG, EL-EVAL

## Context

The system analyzes transcripts, lets people read and correct the results, keeps what people
gave it, takes on languages one at a time (REQ-01.5.2), and measures its own methods with no
one present (REQ-08.4.1). These parts change for different reasons and run in different places.

## Decision

Five software items, each built, tested, and released on its own:
- the **analysis service** does the work and is the only way to the data;
- the **web app** is where people read, correct, ask, and share;
- the **store** holds the data;
- a **language plugin** adds one language; there is one plugin per added language;
- the **evaluation tool** scores methods against the reference set, and knows nothing of how
  they work.

## Alternatives considered

- **One application**: the least to run. But then the measuring tool shares code with what it
  measures, and a language cannot be added without changing the system.
- **A service per analysis step**: each scales alone. But every step reads the same
  conversation and hands on to the next, so the split buys network calls and failure points
  for work that one process does well.

## Consequences

- The analysis service is the largest item. Its inside is divided into components with
  interfaces between them, so that a part can move out later if it needs to.
- The evaluation tool's reference check and scorer exist already. Everything else is still to
  be built.

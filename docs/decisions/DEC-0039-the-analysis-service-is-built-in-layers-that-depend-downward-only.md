# DEC-0039 The analysis service is built in layers that depend downward only

- **Status:** Accepted
- **Date:** 2026-12-21
- **Decided by:** Owner ("The rest of the decision look good", 2026-12-22)
- **Applies to:** from EL-SVC follow parts within 1 keep elements

## Context

The service is the largest software item. A first draft of its interfaces, drawn from what each part
does, had six of its seven parts depending on one another in a circle.

## Decision

Eight components in a fixed order: front door, operations, delivery, synthesis, curation,
pipeline, outside work, access. Each uses only what is below it. Where something below has to
reach something above, it leaves a record in the store that the part above reads.

## Alternatives considered

- **Free use between parts**: quickest to begin with. But then no part can be tested or replaced
  without the rest.
- **Every part talks through messages**: loosest. But a simple request then crosses the service as a chain of
  messages, and following one takes special tools.

## Consequences

- Operations knows how the parts work together, and the parts do not.
- The order can be checked from the code on every change.

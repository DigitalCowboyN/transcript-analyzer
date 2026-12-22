# DEC-0040 News is recorded with the change it tells of

- **Status:** Proposed
- **Date:** 2026-12-21
- **Decided by:** Not yet decided
- **Applies to:** from EL-OUTBOX follow parts, provides, owns; from EL-NOTICE, EL-API follow parts

## Context

Viewers see changes within seconds (REQ-07.3.2), tools are told of new and corrected findings
(REQ-07.2.3), and people hear of finished work after they have left (REQ-10.1.2). Changes are made in two
processes, and either can stop at any moment.

## Decision

Each change stores, in its own transaction, a short record of what happened. The front door and the
notifier read those records in order and pass them on.

## Alternatives considered

- **The part that makes the change calls the notifier**: direct. But a crash between the two loses the
  news, and every part has to know the notifier.
- **A message broker**: made for this. But it is one more product to run, and it cannot share a transaction with the
  database.

## Consequences

- A notice can arrive twice after a crash, never not at all. Receivers can tell by its number.

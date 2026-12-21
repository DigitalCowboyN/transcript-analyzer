# DEC-0027 Production starts on one application host and one database

- **Status:** Proposed
- **Date:** 2026-12-21
- **Decided by:** Not yet decided
- **Applies to:** trace down from ND-PROD

## Context

Teams analyze dozens of conversations, not millions, and the target project size is not set
yet (REQ-10.1.4, OQ-4). Analysis runs long; requests have to stay quick.

## Decision

One host runs two processes of the same service, one answering requests and one doing analysis.
The database runs on its own, and backups go to storage elsewhere. All of it is packaged as
containers, so testing runs the same thing.

## Alternatives considered

- **Many hosts under an orchestrator**: survives losing one. But it is a lot to operate for
  this size.
- **Everything on one machine, database included**: cheapest. But one failure then takes the
  records and the service together.

## Consequences

- Losing the host stops work but loses no records (REQ-10.3.1).
- More analysis capacity means more worker processes, which can later run on other hosts.

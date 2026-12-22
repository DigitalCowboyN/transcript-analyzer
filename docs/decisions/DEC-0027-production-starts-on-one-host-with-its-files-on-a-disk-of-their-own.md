# DEC-0027 Production starts on one host with its files on a disk of their own

- **Status:** Accepted
- **Date:** 2026-12-22
- **Decided by:** Owner ("The rest of the decision look good", 2026-12-22)
- **Applies to:** trace down from ND-PROD

## Context

Teams analyze dozens of conversations, not millions, and the target project size is not set
yet (REQ-10.1.4, OQ-4). Analysis runs long; requests have to stay quick. Everything lasting is in files
(DEC-0017).

## Decision

One host runs three kinds of process: one that answers requests, one or more that do analysis, and the store. The files are
on a disk that is not part of the host, so it can be attached to another. Copies go to storage elsewhere. All of it is packaged as
containers, so testing runs the same thing.

## Alternatives considered

- **Many hosts under an orchestrator**: survives losing one. But it is a lot to operate for
  this size.
- **A second host for the store**: what this decision said at first, when the store was a database. It kept the records apart
  from the service. A disk of their own does that, with one machine fewer.
- **Files in object storage from the start**: nothing to attach, and any number of hosts. But each write then takes tens of
  milliseconds in place of a fraction of one, for a size nobody has reached. It is the next step (DEC-0017).

## Consequences

- Losing the host stops work but loses no records. The disk is attached to another host, or the latest copy is restored.
- More analysis capacity means more worker processes. When one host cannot hold them, the workers move first, since they reach the
  store only through its interface.

## Revisions

- 2026-12-22: one host and a disk, in place of an application host and a database host (DEC-0017).

# DEC-0005 Serve teams and the individuals in them

- **Status:** Accepted
- **Date:** 2026-12-20
- **Decided by:** Owner (answer to OQ-2)
- **Applies to:** trace down from CAP-11; trace down from UC-07.3; REQ-01.2.3; REQ-01.1.5

## Context

OQ-2 asked whether the system serves one researcher or teams sharing projects. Several use
cases, among them working on a project with colleagues (UC-07.3), were left open until it
was answered.

## Decision

Teams, and the individuals in them, who have needs of their own: personal notes, meetings, user
or customer interviews, and team material used in individual project work.

## Alternatives considered

The question offered a single researcher. The owner chose teams and their members together.

## Consequences

- CAP-11 was added for teams, and UC-07.3 is no longer open; conflicting corrections are
  handled (REQ-07.3.4).
- Conversations have kinds (REQ-01.2.3), and a person can keep personal notes (REQ-01.1.5).

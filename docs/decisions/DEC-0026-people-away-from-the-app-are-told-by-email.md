# DEC-0026 People away from the app are told by email

- **Status:** Accepted
- **Date:** 2026-12-21
- **Decided by:** Owner ("The rest of the decision look good", 2026-12-22)
- **Applies to:** from EX-MAIL follow provides, used by

## Context

A researcher is told when analysis ends even if they have left (REQ-10.1.2).

## Decision

Email, through an outside mail service. A message says what happened and links to it, and
carries nothing that was said in a conversation.

## Alternatives considered

- **Browser notifications**: immediate. But they need the browser running and each person's
  consent on each device.
- **Team chat**: where people already are. But every product needs its own connection. The
  notices to connected tools can feed one.

## Consequences

- The mail service sees who uses the system and the titles of projects, so it counts among the
  outside services the owner approves.

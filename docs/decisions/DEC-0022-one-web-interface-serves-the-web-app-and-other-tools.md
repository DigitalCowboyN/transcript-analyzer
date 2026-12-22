# DEC-0022 One web interface serves the web app and other tools

- **Status:** Accepted
- **Date:** 2026-12-21
- **Decided by:** Owner ("The rest of the decision look good", 2026-12-22)
- **Applies to:** from EL-API follow parts, provides

## Context

The web app, connected tools (REQ-07.2.1), and the audio project (REQ-01.4.4) all need to reach
the same conversations and findings under the same permissions.

## Decision

The service offers one interface over HTTP, carrying JSON, with a published and versioned
description. People and programs use the same requests and differ only in what their credentials
allow. Viewers get changes pushed to them as server-sent events.

## Alternatives considered

- **A private interface for the web app and a public one for tools**: each fits its user. But
  that is two sets of permission checks to keep right.
- **A query language over HTTP**: flexible reads. But limiting access and cost per query is
  harder, and few callers need it.
- **Two-way sockets for live changes**: more than is needed, since changes flow one way.

## Consequences

- The web app proves the interface that tools rely on.
- A change to a request affects outside callers, so versions overlap when one changes.

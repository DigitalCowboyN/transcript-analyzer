# DEC-0002 Separate access to outside services for testing

- **Kind:** Constraint
- **Status:** Accepted
- **Date:** 2026-12-20
- **Decided by:** Owner (answer to OQ-5)
- **Satisfies:** REQ-08.4.1, REQ-08.4.2, REQ-09.2.1

## Context

Analysis is expected to depend on outside services, such as a hosted language model. UC-08.4
asks that the reference set be analyzed and scored with no person present, through access to
outside services that is separate from production and chosen by settings alone. UC-09.2 limits
content to services the owner has approved.

## Decision

In production the system reaches outside services through their published APIs. In testing,
including the unattended reference runs (REQ-08.4.1), it reaches them through separately
licensed access that runs headless, with no person at a screen. Which access a run uses is a
setting (REQ-08.4.2), and every scorecard records it.

Which services, and which licensed tool for testing, are not yet chosen.

## Alternatives considered

None were weighed: the owner gave the direction. Testing through production access alone is
the obvious alternative; the owner's reasons for keeping them apart were not recorded.

## Consequences

- Results under either access must be comparable, so the same reference run can be scored
  under both (REQ-08.4.2).
- The list of approved services (REQ-09.2.1) covers both kinds of access.
- How long each service may keep conversation content is still open (OQ-6) and applies to both.
- Choosing the services and the testing tool are technology decisions still to be made.

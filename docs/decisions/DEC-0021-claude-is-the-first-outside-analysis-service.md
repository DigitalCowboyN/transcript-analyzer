# DEC-0021 Claude is the first outside analysis service

- **Status:** Accepted
- **Date:** 2026-12-21
- **Decided by:** Owner ("The rest of the decision look good", 2026-12-22)
- **Applies to:** from EX-AI follow provides, used by

## Context

DEC-0002 has production reach outside services through their published interfaces, and testing
through separately licensed access that runs headless. It leaves open which. Conversation
content goes only to services the owner approves (REQ-09.2.1), and a method is used only once
it is scored (REQ-08.2.2).

## Decision

Start with Anthropic's Claude: its programming interface in production, and Claude Code run
headless under its own licence in testing. The model for each purpose is chosen by score on
the reference set, not by name. A second service is added only with a score of its own.

## Alternatives considered

- **Another provider**: none has been scored, so this is a starting point rather than a finding.
  The reference set can compare them.
- **A model run on the owner's machines**: no content leaves. But its quality is unmeasured, and it
  needs hardware the project does not have. It stays open for content that may not leave.
- **The provider's hosted agents**: less to build for questions over a project. But they keep a history of
  each session until it is deleted, which works against REQ-09.2.3.

## Consequences

- How long content is kept depends on the model. According to the provider's documentation of December
  2026, its newest models need it to keep content for 30 days, while some earlier ones can run
  with nothing kept. OQ-6 therefore decides which models can be used at all.
- Accepted with one thing still to confirm: that the testing licence allows unattended runs.
- Requests that nobody is waiting for, such as a new lens applied to a whole project, can go by the
  provider's slower route at half the price.
- Everything specific to the service stays inside the gateway, so replacing it touches one
  component.

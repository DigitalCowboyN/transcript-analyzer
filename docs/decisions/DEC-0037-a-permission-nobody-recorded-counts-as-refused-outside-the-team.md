# DEC-0037 A permission nobody recorded counts as refused outside the team

- **Status:** Accepted
- **Date:** 2026-12-21
- **Decided by:** Owner ("The rest of the decision look good", 2026-12-22)
- **Applies to:** from EL-USES follow parts, provides, owns; from EL-DELIV, EL-GATE follow parts

## Context

Each conversation records what its participants agreed to, and one without that record is marked as
not yet known (REQ-09.5.1). What is not permitted is refused (REQ-09.5.2).

## Decision

Not yet known counts as refused for sharing outside the team and for use as a reference answer.
Those cannot be taken back. For analysis, quoting within the team, and sending to outside services,
the owner sets once whether unknown stops them. As delivered, it does not, and the conversation
carries a visible mark.

## Alternatives considered

- **Unknown stops everything**: safest. But nobody could analyze anything before filling in a form,
  and people would tick it unread.
- **Unknown allows everything**: easiest. But the first mistake reaches people outside.

## Consequences

- Sending to outside services before consent is recorded is the owner's risk to take. The setting is
  shown when the system is installed, not buried.

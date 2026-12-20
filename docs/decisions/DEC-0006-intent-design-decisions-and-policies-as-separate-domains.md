# DEC-0006 Intent, design, decisions, and policies as separate domains

- **Status:** Accepted
- **Date:** 2026-12-20
- **Decided by:** Owner (2026-12-20: decisions and policies are their own things, not design or requirements; there are design requirements, in several kinds of design document)
- **Applies to:** domain Intent; domain Design; domain Decisions; domain Policies

## Context

This project's knowledge was kept in intent, a design domain holding the decision records, and
policies. The owner corrected that on 2026-12-20: decisions are a domain of their own, and so
are policies; neither is design, and neither is requirements. Design has requirements of its
own, in several kinds of design document. The same correction was made in context-engine, whose
checker this project uses.

Systems engineering draws the same lines: ISO/IEC/IEEE 15288 separates stakeholder needs,
system requirements, architecture definition, and design definition; ISO/IEC/IEEE 42010 makes
decisions and their rationale part of an architecture description rather than one of its
elements; TOGAF has decisions justify the policies that enforce them.

## Decision

Four domains, each a folder of records with its own rules and generated index:

| Domain | Folder | Holds |
| --- | --- | --- |
| Intent | `docs/requirements/` | Capabilities, use cases, and requirements: no solution, and no reference outside intent |
| Design | `docs/design/` | The chosen solution: element and interface specifications holding design requirements (DEC-0009) |
| Decisions | `docs/decisions/` | One record per decision: context, decision, alternatives, consequences, and what it applies to (DEC-0007) |
| Policies | `docs/policies/` | One record per rule: what it applies to, the check, the mode, and the decision it rests on (DEC-0008) |

Design points up to the intent it satisfies; decisions and policies point at what they apply to;
intent points at nothing outside itself. The decision records moved from
`docs/design/decisions/` to `docs/decisions/`; in each, `Satisfies` became `Applies to`, naming
the same items, and `Kind` was dropped.

## Alternatives considered

- **Decisions inside design**, as before: rejected by the owner. The answers to OQ-1 and OQ-2
  shaped requirements, not design, and are now decision records (DEC-0004, DEC-0005).
- **The owner's answers kept in the requirements README**: they are decisions, so the README now
  points to their records.

## Consequences

- Solution-specific content belongs in design documents and decision records, never in intent.
- The design domain has a format (DEC-0009) and no content yet.

# DEC-0008 Policy records name scope, mode, status, and grounds

- **Status:** Accepted
- **Date:** 2026-12-20
- **Decided by:** Owner (2026-12-20: policies are their own domain; policies that warn on content outside each domain's scope)
- **Applies to:** domain Policies

## Context

This project's policies came with context-engine's checker: one record per rule, naming a
domain, a mode, and a check. Policies are now a domain of their own (DEC-0006) and apply to a
scope (DEC-0007). A policy enforces a decision, so it should say which.

## Decision

Each policy is a record, `docs/policies/POL-NNNN-<slug>.md`, with `Applies to` (its scope),
`Mode` (Warn, reported while the check passes, or Block, which fails it), `Check` (the code that
finds violations), `Status` (Active, or Retired, which does not run), `Rests on` (the decisions
it enforces), and `Date`, and four sections: Rule, Why, What it flags, How to resolve. A check is
named for what it finds and looks at every record; the policy keeps what falls in its scope.

The policies, all set to Warn:

| Policy | Applies to | Check |
| --- | --- | --- |
| POL-0001 Intent names no solution | domain Intent | `solution-terms` |
| POL-0002 Intent stands on its own (was "Intent stands without design") | domain Intent | `refers-only-to-intent` |
| POL-0003 Needs are stated as requirements (was "Design states no need of its own") | domain Decisions; domain Design | `needs-cite-requirements` |
| POL-0004 Decisions hold no implementation (was "Design holds decisions, not implementation") | domain Decisions | `no-code-blocks` |
| POL-0005 Design requirements trace up | domain Design | `design-traces-up` |
| POL-0006 Policies rest on decisions | domain Policies | `rests-on-decision` |

## Alternatives considered

- **Keep a `Domain` field beside the scope**: redundant once a scope can name a domain.
- **Retire POL-0003 and POL-0004 and write new ones**: their rules were sound and always checked
  decision records; only the domain they named was wrong.

## Consequences

- A policy whose decision is superseded or not yet accepted is reported (POL-0006).
- Locked policies, which cannot easily be switched off, are not supported yet.

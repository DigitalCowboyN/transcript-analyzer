# DEC-0007 Decisions and policies state their scope

- **Status:** Accepted
- **Date:** 2026-12-20
- **Decided by:** Owner (2026-12-20: decisions and policies may apply to a domain, chosen items, the trace below or above an item, or a shape)
- **Applies to:** domain Decisions; domain Policies

## Context

Decision records named the requirements they satisfied, which fits only decisions about design,
and policies named a domain. The owner said decisions and policies may apply to a domain, chosen
items, the trace above or below an item, or a shape. The common decision record formats
(Nygard's, MADR) have no field for scope.

## Decision

Both kinds of record carry `Applies to`: one or more terms, separated by semicolons.

| Term | The items it names |
| --- | --- |
| `domain Intent` (or `Design`, `Decisions`, `Policies`) | Every item of that domain |
| `REQ-01.5.1, REQ-01.5.2` | The items listed |
| `trace down from CAP-11` | The item and everything below it |
| `trace up from REQ-01.4.2` | The item and everything above it |
| `neighborhood of REQ-01.4.2 within 2` | Every item within that many links of it, up or down |

Items are linked upward: a use case to its capability, a requirement to its use case, an element
to its parent, an interface to the elements it connects, and a design requirement to its element
or interface and to each requirement it satisfies. What a decision or policy applies to is not
such a link, so no trace passes through one. The checker resolves every scope, reports one that
cannot be read or names an item that does not exist, and shows in each index how many items it
names.

## Alternatives considered

- **`Satisfies` on decisions and `Domain` on policies**, as before: two ways of saying the same
  thing, and neither can name a trace or a neighborhood.
- **Scope as prose**: easy to write, impossible to check.

## Consequences

- A policy's check runs over every record and the policy keeps what falls in its scope, so one
  check can serve several policies (DEC-0008).
- Item counts in the indexes change as intent and design grow; the indexes are regenerated after
  every edit, as before.

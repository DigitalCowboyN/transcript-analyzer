# DEC-0035 A personal change to team material is a layer over it

- **Status:** Accepted
- **Date:** 2026-12-21
- **Decided by:** Owner ("The rest of the decision look good", 2026-12-22)
- **Applies to:** from EL-COMP, EL-CORR, EL-TEAMS follow parts, owns; DA-REMARK

## Context

A person uses a team's conversations in their own project without copying them (REQ-11.3.1), adds
to them without changing the team's version (REQ-11.3.2), and can offer a change back
(REQ-11.3.3).

## Decision

The personal project refers to the team's conversation. The person's corrections, notes, and findings
are stored in their own project and laid over the team's when that project is shown. Offering one
to the team asks for the same correction to be made in the team's layer.

## Alternatives considered

- **A personal copy that is brought up to date now and then**: simple to show. But it falls behind, and
  leaving a team means finding every copy (REQ-11.3.4).
- **Private marks on the team's own records**: one place. But one mistake in a query shows them to
  everyone.

## Consequences

- The analysis is always put together from layers, never read as stored.
- Losing access to the team's material leaves the layer with nothing under it. What becomes of it is
  open (OQ-8).

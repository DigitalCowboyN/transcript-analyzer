# DEC-0012 Units get records where code and tests say too little

- **Status:** Accepted
- **Date:** 2026-12-21
- **Decided by:** Owner (2026-12-21: units are among the design elements needed); when to write one follows the practice cited below
- **Applies to:** domain Design

## Context

DEC-0010 adds the Unit level: the smallest part designed, built, and verified on its own.
A project has many more units than components. IEC 62304 asks for a detailed design of each unit
only for its highest software safety class, and lets lower classes stop at the architecture.
DO-178C's low-level requirements may be the source code itself for simple software. The code
and its tests already say much of what a unit's record would.

## Decision

A unit gets a design record when the code and its tests would not, on their own, tell a reader
what the unit is for and what it guarantees. Examples are an algorithm whose correctness is not evident, a unit with
states, a unit a requirement is allocated to directly, and a unit that others depend on through
an interface of its own. Other units are left to their code and tests, under the component
that holds them.

## Alternatives considered

- **A record for every unit**: complete, as the highest safety classes ask. But most records
  would repeat the code, and nothing keeps the copy true.
- **No unit records**: the design stops at components. But then the cases above have no place
  to state what is required below the architecture.

## Consequences

- The design index shows only the units that have records. Below components, the code and its tests
  are the record.
- A project held to a safety standard that asks for every unit narrows this decision with one
  of its own.

# DEC-0009 Design documents are element and interface specifications

- **Status:** Superseded
- **Date:** 2026-12-21
- **Decided by:** Owner (2026-12-20: there are design requirements, in several kinds of design document, for the system, its software components, and the architectural design); the format follows the practice cited below
- **Applies to:** domain Design
- **Superseded by:** DEC-0010

## Context

When the requirements were first written, the owner said the solution would be worked out in
design: the system, its software components and their requirements, and the architectural
design. Established practice agrees on the pattern. The NASA Systems Engineering Handbook
decomposes requirements level by level, each level's derived and allocated requirements becoming
the next level's. MIL-STD-498 pairs a requirements specification with a design description at
each level and for interfaces. DO-178C keeps high- and low-level requirements apart and has
derived requirements reviewed. ISO/IEC/IEEE 29148 verifies by inspection, analysis,
demonstration, or test.

## Decision

Design documents live in `docs/design/`, one per file, in two kinds:

| Kind | File | Holds |
| --- | --- | --- |
| Element specification | `EL-<CODE>-<slug>.md` | One element at its level: System, Subsystem, or Component. Its parent (none for the System), its responsibility, its design requirements, and free sections for its design and how its requirements are allocated to its parts |
| Interface specification | `IF-<CODE>-<slug>.md` | One interface: the elements it lies between, or an element and something outside, such as the audio project's hand-off (DEC-0003); its responsibility; its design requirements; and, once settled, its definition |

A design requirement is a `## DR-<CODE>-NNN Title` section in its document: a single statement
of what is required, then `Satisfies` (intent requirements, or design requirements of an element
above) or `Derived` (why nothing above asks for it), `Verification` (Inspection, Analysis,
Demonstration, or Test), and `Acceptance`. The generated design index shows the element tree,
the interfaces, every design requirement, the derived ones for review, and the intent
requirements no design requirement meets yet.

## Alternatives considered

- **One document per level of requirement**: fewer files, but an element's requirements and its
  design would sit apart.
- **One flat list of design requirements**: loses the levels that keep each requirement at the
  right altitude.

## Consequences

- Each design requirement traces up or is marked derived; POL-0005 warns on one that does
  neither, or that satisfies a sibling's requirement.
- The likely first design documents are the system's element specification and the interface
  for the hand-off from the audio project.

# Design

This is the solution domain. The [requirements](../requirements/README.md) say what the system
must do and commit to nothing about how; the design says what the chosen solution is: the
elements it divides into at each level, the requirements on each, and the interfaces between
them. Each design requirement traces up to what it satisfies, so every part of the solution
answers to a need.

Choices about the design are not design documents. Each is a
[decision record](../decisions/README.md) that applies to the design items it shapes, and rules
on what design may contain are [policies](../policies/README.md).

Status: the format is set ([DEC-0009](../decisions/DEC-0009-design-documents-are-element-and-interface-specifications.md));
no design documents are written yet. `INDEX.md` appears here with the first one.

## Kinds of design document

| Kind | File | What it holds | In established practice |
| --- | --- | --- | --- |
| Element specification, level System | `EL-<CODE>-<slug>.md` | The system as a whole: its boundary, its responsibility, and the system requirements derived from intent | System requirements specification (ISO/IEC/IEEE 29148); system/subsystem specification (MIL-STD-498) |
| Element specification, level Subsystem | `EL-<CODE>-<slug>.md` | One part of the system that is itself divided further, and the requirements allocated or derived for it | Subsystem specification; a node of the logical or physical architecture (SEBoK) |
| Element specification, level Component | `EL-<CODE>-<slug>.md` | One software component: its responsibility and its requirements | Software requirements specification (MIL-STD-498, 29148); low-level requirements (DO-178C) |
| Interface specification | `IF-<CODE>-<slug>.md` | What passes between two elements, or between an element and something outside: its requirements and, once settled, its definition | Interface requirements and interface design (MIL-STD-498); interface control document (NASA) |

The architecture is the tree of elements with the interfaces among them. The generated index
shows it, with every design requirement, what each satisfies or why it is derived, how each is
verified, and the intent requirements no design requirement meets yet. In an element's own
document, free sections hold its design: an overview, views of its structure, behavior, or
data, and how its requirements are allocated to its parts (ISO/IEC/IEEE 42010 organizes an
architecture description into such views).

## Levels and how requirements flow

```
Intent:   CAP ← UC ← REQ
                      ↑ satisfies
Design:   EL System ── DR-SYS-…
             ↑ parent      ↑ satisfies
          EL Subsystem ─ DR-…
             ↑ parent      ↑ satisfies
          EL Component ─ DR-…        IF ─ DR-… (satisfies a requirement of an element it connects)
```

Requirements flow down a level at a time, as in the NASA Systems Engineering Handbook's logical
decomposition: the System's design requirements satisfy intent requirements; a lower element's
satisfy its parent's (or an ancestor's), or intent requirements directly. A requirement that no
requirement above asks for, but that the decomposition needs, is **derived**: it says why, and
the index lists it for review against intent, as DO-178C has derived requirements reviewed.

## Format

```markdown
# EL-SYS Transcript analyzer

- **Level:** System | Subsystem | Component
- **Parent:** EL-…                 (every level but System)
- **Responsibility:** One sentence: what this element is for.

## Overview                        (free sections: views, allocation, notes)

## DR-SYS-001 Title

The transcript analyzer shall …         (one statement, one "shall")

- **Satisfies:** REQ-…, DR-…       (requirements of intent, or of an element above)
- **Derived:** Why it is needed though nothing above asks for it.   (instead of Satisfies)
- **Rationale:** Why.              (optional)
- **Verification:** Inspection | Analysis | Demonstration | Test
- **Acceptance:** How we would know it is met.
- **Status:** retired              (optional)
```

An interface specification is the same, with `IF-<CODE>` and these fields in place of Level
and Parent:

```markdown
# IF-AUD Audio hand-off

- **Between:** EL-SYS and the audio project
- **Responsibility:** One sentence.
```

The verification methods are those of ISO/IEC/IEEE 29148 and NASA: **Inspection** (examine the
item or its documents), **Analysis** (reason or model from data), **Demonstration** (operate it
and observe, without measuring), **Test** (operate it under set conditions and measure).

## Rules

- **Every element but the System names its parent**; parents form a tree. A design
  requirement's ID carries its document's code (`DR-SYS-001` is in `EL-SYS`), and codes are
  unique across elements and interfaces.
- **Each design requirement traces up or is derived.** It names what it satisfies, or says why
  it is derived; never both ([POL-0005](../policies/POL-0005-design-requirements-trace-up.md)
  warns on one that does neither, or that satisfies a sibling's requirement).
- **One requirement, one statement**, with a verification method and acceptance.
- **Needs are stated as requirements**, not in the free sections around them
  ([POL-0003](../policies/POL-0003-needs-are-stated-as-requirements.md)).
- **IDs are permanent.** Retire a design requirement with `Status: retired`; never renumber.
- **Design may name technologies**; intent may not. A choice among them gets a decision record.

`python -m tools.requirements check` checks the design documents with everything else: fields,
levels, parents, interfaces, design requirement IDs, statements, what each satisfies, methods,
file names, and the index. `python -m tools.requirements index` regenerates the index.

## Sources

- ISO/IEC/IEEE 15288 (architecture and design definition as separate processes):
  <https://en.wikipedia.org/wiki/ISO/IEC_15288>
- NASA Systems Engineering Handbook, logical decomposition and interface management:
  <https://www.nasa.gov/seh/4-3-logical-decomposition>, <https://www.nasa.gov/seh/6-3-interface-management>
- ISO/IEC/IEEE 42010 (views, viewpoints, decisions in an architecture description):
  <https://en.wikipedia.org/wiki/IEEE_1471>
- ISO/IEC/IEEE 29148 (requirements specifications, verification methods):
  <https://reqview-homepage.netlify.app/doc/iso-iec-ieee-29148-templates>
- MIL-STD-498 (paired specifications and design descriptions): <https://en.wikipedia.org/wiki/MIL-STD-498>
- DO-178C and CAST-15 (high- and low-level requirements, derived requirements):
  <https://en.wikipedia.org/wiki/DO-178C>, <https://en.wikipedia.org/wiki/CAST-15>
- SEBoK, logical and physical architecture: <https://sebokwiki.org/wiki/Logical_Architecture>,
  <https://sebokwiki.org/wiki/Physical_Architecture>

# Design

This is the solution-specific layer. The [requirements](../requirements/README.md) say what the
system must do and commit to nothing about how; everything that names a technology, a language,
a product, a storage or format choice, an interface, or an algorithm lives here and nowhere in
the requirements. Every item here names the requirements it satisfies, so each choice traces
back to a need.

## Decision records

One file per decision, in [`decisions/`](decisions/INDEX.md), named `DEC-NNNN-<slug>.md`. A
record captures one choice about any of these kinds:

| Kind | What it decides |
| --- | --- |
| Architecture | How the system is divided and how its parts work together |
| Design element | How one part works inside |
| Component | A software component: what it is responsible for and what it is not |
| Interface | How the system, or two of its parts, meet something else, and what passes between them |
| Technology | A language, product, library, or service the system uses |
| Constraint | A choice made outside the design that the design must follow, such as the owner's direction on how testing reaches outside services |

```markdown
# DEC-0001 Language support as plugins with English built in

- **Kind:** Architecture | Design element | Component | Interface | Technology | Constraint
- **Status:** Proposed | Accepted | Superseded | Withdrawn
- **Date:** YYYY-MM-DD                (when the status last changed)
- **Decided by:** Who made the choice, or "Not yet decided" while proposed
- **Satisfies:** REQ-…, UC-…, CAP-…   (at least one, all defined)
- **Supersedes:** DEC-…                (optional)
- **Superseded by:** DEC-…             (optional; goes with status Superseded)

## Context
What need and what facts led here.

## Decision
The choice, stated so someone could build to it.

## Alternatives considered
What else was weighed and why it lost. If the owner chose directly and nothing was weighed,
say so rather than invent a comparison.

## Consequences
What follows, good and bad, including the decisions it now calls for.
```

## Rules

- **One decision per record.** A record that needs "and" in its title is probably two.
- **Never rewrite an accepted choice.** Write a new record that supersedes it, and record the
  link on both sides. Clarifying wording is fine; changing what was decided is not.
- **Proposed is not decided.** A proposed record is a recommendation waiting for its decider.
- **Requirements stay abstract, and still exist.** When an answer from the owner names a
  solution, the requirement says what is needed and a decision record says what was chosen. A
  decision never stands in for a requirement: a sentence here that says what must or shall be
  cites the requirement it comes from ([POL-0003](../policies/POL-0003-design-states-no-need-of-its-own.md)).
- **No implementation.** Code and build plans live in the project and in plans the record links
  to ([POL-0004](../policies/POL-0004-design-holds-decisions-not-implementation.md)).
- **Record decisions as they are made**, not at the end of a design phase.

`python -m tools.requirements check` checks the decision records along with the requirements and
runs the [policies](../policies/README.md):
fields, kinds, statuses, dates, that each requirement named exists, the four sections, supersede
links on both sides, file names, and the index. `python -m tools.requirements index` regenerates
both indexes.

## Later levels

Once the architecture settles, the design will also hold system requirements (`SR-NNN`: what
the chosen system must do, in its own terms) and software component requirements
(`CR-<component>-NNN`: what one component must do), each naming what it satisfies.

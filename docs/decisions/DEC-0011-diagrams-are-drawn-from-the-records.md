# DEC-0011 Diagrams are drawn from the records

- **Status:** Superseded
- **Date:** 2026-12-21
- **Decided by:** Owner (2026-12-21: asked what the design's diagrams should be); the approach follows the practice cited below
- **Applies to:** domain Design
- **Superseded by:** DEC-0013

## Context

A design is read through diagrams: context, structure, data, behavior, deployment, and the
trace from need to design requirement. A diagram drawn by hand is a second copy of
facts the records already hold. When the records change, the drawing does not, and nothing
says it is wrong.

- Structurizr and the C4 community separate the model from its views: the elements and
  relationships are defined once, and each diagram is a view of that model, so diagrams stay
  consistent with one another.
- ISO/IEC/IEEE 42010 makes the same split: a view is governed by a viewpoint and may draw on
  models shared with other views.
- Text-based notations such as Mermaid keep diagrams under version control beside the
  records. Mermaid renders in common code-hosting sites and editors with nothing installed.

## Decision

Diagrams are drawn by `python -m tools.requirements index` from the design records, in Mermaid.
Each one goes in its record between two markers, and `check` reports one that is missing or out
of date.

| Record | Diagram | Draws |
| --- | --- | --- |
| View, viewpoint Context | Flowchart | The elements in scope as black boxes, the parties outside them, and the interfaces that cross the boundary |
| View, viewpoint Structure | Flowchart with nesting | The elements in scope inside their parents, the externals in scope, and interfaces drawn from user to provider |
| View, viewpoint Data | Flowchart | The data items in scope, grouped by the element that owns them, and their relations |
| View, viewpoint Deployment | Flowchart with nesting | The nodes in scope inside their parents, and the elements each hosts |
| View, viewpoint Traceability | Flowchart | The requirements of intent and design requirements in scope, and what satisfies what |
| Scenario | Sequence diagram | Its steps in order; a step that names no interface is drawn dashed |
| State machine | State diagram | Its transitions |

A view's scope uses the terms decisions and policies use (DEC-0007). A diagram drawn by hand in
a design record is flagged by POL-0007.

## Alternatives considered

- **Hand-drawn diagrams, as images or diagram source, checked only for the identifiers they
  name**: free to draw anything. But a drawing that names only real items can still show links
  that do not exist, and leave out ones that do.
- **Structurizr DSL as the model**: purpose-built for model and views. But the records would
  then be a second model, or the records would move into the DSL and leave the format every
  other domain uses.
- **Graphviz or D2**: good layout. Neither renders in place on common hosting sites, and both
  add a tool.

## Consequences

- Diagrams can always be trusted to match the records, and are rewritten whenever the records
  change. The cost is that a diagram shows only what the records hold.
- Layout is Mermaid's. Large scopes give crowded diagrams, so views should be scoped to a
  concern rather than drawn of the whole design.
- Diagram kinds that no record kind feeds, such as timing or activity diagrams, are not drawn.
  POL-0007 warns on any drawn by hand, and a project can narrow that policy's scope where one
  is worth the drift.

## Revisions

- 2026-12-21, at the owner's direction: one alternative was taken out. The same day the owner
  chose maps over diagrams, and DEC-0013 superseded this decision.

# DEC-0013 Views are YAML maps written from the records

- **Status:** Accepted
- **Date:** 2026-12-21
- **Decided by:** Owner (2026-12-21: prefers plain YAML maps to Mermaid diagrams)
- **Applies to:** domain Design
- **Supersedes:** DEC-0011

## Context

A design is read through views: context, structure, data, deployment, and the trace from need
to design requirement. DEC-0011 drew them, and drew scenarios and state machines
too, as Mermaid diagrams written from the records. Its principle holds: a view produced from the
records cannot drift from them, and a picture made by hand can. The
owner prefers plain YAML maps to diagrams.

A map suits this project in several ways:

- It is data. A person reads it, and an assistant or a script loads it with any YAML parser,
  with nothing to render and no diagram syntax to parse back.
- It nests the way the records do: parts inside their parents, nodes inside nodes, design
  requirements under what they satisfy.
- A change to the design shows in a diff of the map line by line, with no layout to shift.
- Nothing is hidden by layout, and a large scope gets longer rather than crowded.

## Decision

Each view carries a YAML map that `python -m tools.requirements index` writes from the records,
under `## Map` in the view's record, between two markers. `check` reports a map that is missing
or out of date.

| Viewpoint | Top-level keys | Holds |
| --- | --- | --- |
| Context | `inside`, `outside`, `crossings` | The elements in scope as black boxes, the parties beyond them, and each interface across the boundary with its provider and users |
| Structure | `elements`, `externals`, `interfaces` | The elements in scope with their `parts`, the externals in scope, and the interfaces between them |
| Data | `owners` | Each owning element, with its data items and what each relates to |
| Deployment | `nodes` | The nodes in scope with the nodes inside them and the elements each hosts |
| Traceability | `intent`, `standalone` | Each requirement of intent in scope with what satisfies it, in turn; then design requirements that satisfy nothing in scope |

Identifiers are the keys. Titles, levels, and kinds are values, quoted only where YAML would
otherwise read them as something else. A list of identifiers sits on one line.

Scenarios and state machines carry no map. Their steps and transitions are already ordered lists
that read as one, and `check` reports a map in any record but a view. A view's scope uses the
terms decisions and policies use (DEC-0007). A drawing in a design record, as diagram source or
an image, is flagged by POL-0007.

## Alternatives considered

- **Mermaid diagrams** (DEC-0011): pictures that common hosting sites render in place. But a
  picture is hard to read back as data, its layout is not ours to control, large scopes crowd,
  and the owner prefers maps.
- **JSON**: the same data, parsed by more tools. But it is noisier to read and to diff by eye.
- **A map and a diagram from the same records**: both audiences served. But it is two outputs
  to keep for one need. A picture can be drawn from a map later, outside the records, if one is
  wanted.

## Consequences

- Views read the same to people and to tools, so tools and assistants can take a map as input
  directly.
- There is no picture in the records. A reader who wants one draws it from a map with any tool,
  outside the design.
- The keys of each map are part of the format. Changing them is a change to this decision.

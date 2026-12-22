# EL-WLENS Lens editor

- **Level:** Component
- **Parent:** EL-WEB
- **Responsibility:** Let a researcher write a lens or another analysis, try it, and apply it.

## DR-WLENS-001 Write a lens without code

The lens editor shall let a researcher describe a lens and its finding types, and point out any type that lacks a definition, an example, or what tells it from a type close to it.

- **Satisfies:** REQ-03.5.1, REQ-03.5.2
- **Acceptance:** A lens with an incomplete type cannot be saved, and the type is marked.

## DR-WLENS-002 Try before keeping

The lens editor shall apply an unsaved lens to one conversation and show its findings and cost.

- **Satisfies:** REQ-03.5.5
- **Acceptance:** A draft lens gives findings on one reference conversation and leaves nothing in the project.

## DR-WLENS-003 Apply it to what is there

The lens editor shall offer to run a new analysis on everything already there that it looks at, showing first what that costs, where it is likely to find something, and what would be passed over.

- **Satisfies:** REQ-13.4.5
- **Acceptance:** For an analysis written today, the cost over the reference project and the likely conversations are shown, and after a yes it runs.

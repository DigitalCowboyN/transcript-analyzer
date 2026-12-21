# EL-WLENS Lens editor

- **Level:** Component
- **Parent:** EL-WEB
- **Responsibility:** Let a researcher write a lens, try it, and apply it.

## DR-WLENS-001 Write a lens without code

The lens editor shall let a researcher describe a lens and its finding types, and point out any type that lacks a definition or example.

- **Satisfies:** REQ-03.5.1, REQ-03.5.2
- **Verification:** Test
- **Acceptance:** A lens with an incomplete type cannot be saved, and the type is marked.

## DR-WLENS-002 Try before keeping

The lens editor shall apply an unsaved lens to one conversation and show its findings and cost.

- **Derived:** A lens is only as good as its definitions, and one trial shows that sooner than a project does.
- **Verification:** Demonstration
- **Acceptance:** A draft lens gives findings on one reference conversation and leaves nothing in the project.

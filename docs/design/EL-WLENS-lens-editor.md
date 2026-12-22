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

## DR-WLENS-003 Choose past conversations

The lens editor shall let a person choose all past conversations an analysis can look at, or a part by project, date, kind, participant, likely content, or by hand, and show with each choice how many that is, what it costs, how long it takes, where it is likely to find something, and what is left out and why.

- **Satisfies:** REQ-13.5.1, REQ-13.5.2, REQ-13.5.3
- **Acceptance:** For an analysis written today, all five are shown for the whole reference project and for its interviews alone, and it starts only after a yes.

## DR-WLENS-004 Begin at a passage

The lens editor shall let a person mark passages while reading and begin an analysis from them, with a proposed description and what already looks for the same.

- **Satisfies:** REQ-13.4.6, REQ-13.4.7
- **Acceptance:** From three marked passages, a person has a description they can try without writing one from scratch.

## DR-WLENS-005 Have the first results judged

The lens editor shall let a person mark each result of the first conversations as right or wrong and point out what was missed, and show both counts beside the offer to go on to more.

- **Satisfies:** REQ-13.5.4
- **Acceptance:** After twelve results of five conversations are marked, "10 of 12 right, 1 missed" stands beside the offer to look through the other 35.

## DR-WLENS-006 Show where it has looked

The lens editor shall show for each analysis how many conversations it looked through, passed over, left out, and was never asked about, by version, with the list behind each number.

- **Satisfies:** REQ-13.5.5, REQ-13.5.10
- **Acceptance:** The numbers add up to the conversations of the project, and one action begins on any of the lists.

# EL-LENS Lens library

- **Level:** Component
- **Parent:** EL-PIPE
- **Responsibility:** Keep every lens, in every version, and say which apply by default.

## Standard lenses

| Lens | Finding types |
| --- | --- |
| Meeting minutes | decision, action item, objective, follow-up |
| Participant profile | goal, pain point, request, notable quote, lasting trait |
| Mentions | organization, product, person |
| Claims | claim |
| Personal notes | action item, idea, open question |
Each type has a one-line definition, at least one example, and the fields it carries beyond text
and evidence. An action item, for example, carries owner and due date.

## DR-LENS-001 Define lenses as data

The lens library shall take a new lens as a description of its finding types, with no change to the service.

- **Satisfies:** REQ-03.5.1
- **Verification:** Test
- **Acceptance:** A lens entered through the web app gives grounded findings on a reference conversation.

## DR-LENS-002 Refuse vague finding types

The lens library shall refuse a lens in which any finding type lacks a one-line definition or an example, naming the type.

- **Satisfies:** REQ-03.5.2
- **Verification:** Test
- **Acceptance:** Lenses missing each are refused with the type named.

## DR-LENS-003 Keep every version

The lens library shall store each change to a lens as a new version and never alter an earlier one.

- **Satisfies:** REQ-03.5.4
- **Verification:** Test
- **Acceptance:** After two changes, all three versions can be read, and findings name the one that made them.

## DR-LENS-004 Provide meeting minutes

The lens library shall provide a meeting minutes lens with decisions, action items, objectives, and follow-ups.

- **Satisfies:** REQ-03.1.1, REQ-03.1.2, REQ-03.1.4, REQ-03.1.5
- **Verification:** Test
- **Acceptance:** Applied to the team meeting, it finds both decisions, all four action items, and both committed objectives.

## DR-LENS-005 Provide the participant profile

The lens library shall provide a participant profile lens with goals, pain points, requests, notable quotes, and lasting traits as separate types.

- **Satisfies:** REQ-03.2.1, REQ-03.2.2, REQ-03.2.3, REQ-03.2.4, REQ-03.2.6
- **Verification:** Test
- **Acceptance:** Applied to both reference interviews, recall and precision meet the target for each type that has reference answers.

## DR-LENS-006 Provide mentions and claims

The lens library shall provide a lens for organizations, products, and people mentioned, and one for claims.

- **Satisfies:** REQ-03.3.1, REQ-03.4.1
- **Verification:** Test
- **Acceptance:** Applied to every reference conversation, mentions finds each required organization and product.

## DR-LENS-007 Provide personal notes

The lens library shall provide a personal notes lens with the author's action items, ideas, and open questions.

- **Satisfies:** REQ-11.2.3
- **Verification:** Test
- **Acceptance:** Applied to a reference note, it finds the required items (needs a reference note).

## DR-LENS-008 Choose defaults by kind

The lens library shall name default lenses for each kind of conversation, which each team can replace for its own space.

- **Satisfies:** REQ-11.2.1, REQ-11.2.2
- **Verification:** Test
- **Acceptance:** The team meeting gets minutes and the interviews the profile unasked; one team's change leaves other teams' defaults alone.

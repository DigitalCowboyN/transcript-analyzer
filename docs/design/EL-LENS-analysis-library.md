# EL-LENS Analysis library

- **Level:** Component
- **Parent:** EL-PIPE
- **Uses:** IF-GROUPS, IF-OUTSIDE
- **Responsibility:** Keep the description of every analysis and of every kind of content, in every version, and say which apply by default. One that looks at a single conversation is called a lens.

## Standard lenses

| Lens | Finding types |
| --- | --- |
| Meeting minutes | decision, action item, objective, follow-up |
| Participant profile | goal, pain point, request, notable quote, lasting trait |
| Mentions | organization, product, person |
| Claims | claim |
| Personal notes | action item, idea, open question |
## Standard analyses beyond one lens

| Analysis | Looks at | Builds on |
| --- | --- | --- |
| Positions and arguments | one conversation | statements' context |
| Loose ends and contradictions | one conversation | statements' context |
| Strength of feeling | one conversation | |
| Conduct of an interview | one conversation, and its plan | statements' context |
| Course of promises, of decisions | a project over time | meeting minutes |
| Changes of mind | a project over time | claims, participant profile |
| Groups compared, joint profile, needs in order | a project | participant profile, themes |
| An assumption weighed | a project | |
| An experience step by step | a project | participant profile |
| Minutes, feedback, decisions, promises, as artifacts | conversations as they arrive | the above |

Why these, and which others were considered, is in the
[kinds of analysis](../requirements/reviews/2026-12-22-kinds-of-analysis.md).

Each type has a one-line definition, at least one example, and the fields it carries beyond text
and evidence. An action item, for example, carries owner and due date.

## DR-LENS-001 Define lenses as data

The analysis library shall take a new lens as a description of its finding types, with no change to the service.

- **Satisfies:** REQ-03.5.1
- **Acceptance:** A lens entered through the web app gives grounded findings on a reference conversation.

## DR-LENS-002 Refuse vague finding types

The analysis library shall refuse a lens in which any finding type lacks a one-line definition, an example, or what tells it from a type of the same lens it is easily taken for, naming the type.

- **Satisfies:** REQ-03.5.2
- **Acceptance:** Lenses missing each are refused with the type named. In the participant profile, goal, pain point, and request each say what tells them from the other two.

## DR-LENS-003 Keep every version

The analysis library shall store each change to a lens as a new version and never alter an earlier one.

- **Satisfies:** REQ-03.5.4
- **Acceptance:** After two changes, all three versions can be read, and findings name the one that made them.

## DR-LENS-004 Provide meeting minutes

The analysis library shall provide a meeting minutes lens with decisions, action items, objectives, and follow-ups.

- **Satisfies:** REQ-03.1.1, REQ-03.1.2, REQ-03.1.4, REQ-03.1.5
- **Acceptance:** Applied to the team meeting, it finds both decisions, all four action items, and both committed objectives.

## DR-LENS-005 Provide the participant profile

The analysis library shall provide a participant profile lens with goals, pain points, requests, notable quotes, and lasting traits as separate types.

- **Satisfies:** REQ-03.2.1, REQ-03.2.2, REQ-03.2.3, REQ-03.2.4, REQ-03.2.6
- **Acceptance:** Applied to both reference interviews, recall and precision meet the target for each type that has reference answers.

## DR-LENS-006 Provide mentions and claims

The analysis library shall provide a lens for organizations, products, and people mentioned, and one for claims.

- **Satisfies:** REQ-03.3.1, REQ-03.4.1
- **Acceptance:** Applied to every reference conversation, mentions finds each required organization and product.

## DR-LENS-007 Provide personal notes

The analysis library shall provide a personal notes lens with the author's action items, ideas, and open questions.

- **Satisfies:** REQ-11.2.3
- **Acceptance:** Applied to a reference note, it finds the required items (needs a reference note).

## DR-LENS-008 Choose defaults by kind

The analysis library shall name default lenses for each kind of conversation, stated or found, which each team can replace for its own space.

- **Satisfies:** REQ-11.2.1, REQ-11.2.2
- **Acceptance:** The team meeting gets minutes and the interviews the profile unasked; one team's change leaves other teams' defaults alone.

## DR-LENS-009 Describe an analysis at any level

The analysis library shall take an analysis as a description of what it looks at, what it builds on, what it looks for, what is counted, and when it runs.

- **Satisfies:** REQ-13.4.1, REQ-13.4.3
- **Acceptance:** One description for each of a statement, a conversation, a project, a span of time, and the company is taken, and each can be run.

## DR-LENS-010 Refuse a circle

The analysis library shall refuse an analysis that builds on itself, directly or through others, naming the way around.

- **Derived:** Such an analysis would never be finished.
- **Acceptance:** Three descriptions that build on one another in a ring are refused at the third.

## DR-LENS-011 Provide what shows how people dealt with one another

The analysis library shall provide analyses of positions and arguments, of loose ends and contradictions, of strength of feeling, and of the conduct of an interview.

- **Satisfies:** REQ-13.1.1, REQ-13.1.2, REQ-13.1.3, REQ-13.1.4, REQ-13.1.6
- **Acceptance:** On the reference meeting, the decision on categorization shows one maker, one supporter, and nothing from the others, and the two days given for one call are found.

## DR-LENS-012 Provide what follows things over time

The analysis library shall provide analyses of the course of promises, of the course of decisions, and of changes of mind.

- **Satisfies:** REQ-13.2.1, REQ-13.2.2, REQ-13.2.4
- **Acceptance:** On the reference series, each action item shows its latest state, the reversed decision stands as reversed, and the changed view shows both statements.

## DR-LENS-013 Provide what compares and weighs

The analysis library shall provide analyses that compare groups, draw a joint profile, put needs in order, weigh an assumption, and lay out an experience step by step.

- **Satisfies:** REQ-13.3.1, REQ-13.3.2, REQ-13.3.3, REQ-13.3.4, REQ-13.3.5
- **Acceptance:** On the reference project, every trait of the joint profile names who supports it, and the steps of the weekly review come in order.

## DR-LENS-014 Provide the first artifacts

The analysis library shall provide minutes, a body of feedback on one subject, a record of decisions, and a record of promises, each with its order of parts.

- **Satisfies:** REQ-12.1.1, REQ-12.3.1
- **Acceptance:** The reference meeting fills all four, each with the statements that belong there and no others.

## DR-LENS-015 Keep kinds of content as data

The analysis library shall take a new kind of conversation or of content as a description (DA-CONTENT), with no change to the service, and provide the standard ones.

- **Satisfies:** REQ-17.5.4
- **Acceptance:** A kind described in the web app is found with places in a reference conversation that was there before.

## DR-LENS-016 Say which analyses would find something

The analysis library shall have each analysis name the kinds of content it needs, and give for a map the analyses that would find something, each with the kinds that say so and how likely.

- **Satisfies:** REQ-17.3.2
- **Acceptance:** For the map of the reference meeting it gives minutes for decisions and promises, and feedback for experiences and wishes, and not the conduct of an interview.

## DR-LENS-017 Draw up a description from passages

The analysis library shall propose from passages a person marked a description with a type, its definition, its examples, its fields, and a near miss, as a draft that nothing uses until the person keeps it.

- **Satisfies:** REQ-13.4.6
- **Acceptance:** From three passages about price, the draft is complete by the rules of the library, and its examples are the passages.

## DR-LENS-018 Name what comes close

The analysis library shall name for a draft the types and kinds of content that come closest to it, each with what sets it apart, or say that there are none.

- **Satisfies:** REQ-13.4.7
- **Acceptance:** A draft for "tasks people took on" is met with the action item of the minutes; one for "talk about price" with nothing.

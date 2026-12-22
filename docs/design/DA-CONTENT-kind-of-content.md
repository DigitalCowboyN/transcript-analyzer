# DA-CONTENT Kind of content

- **Kind:** Entity
- **Owner:** EL-LENS
- **Relates to:** DA-LENSDEF, DA-POINT, DA-CTX
- **Meaning:** Something a part of a conversation can hold, described so that it can be looked for.

## Fields

| Field | Holds |
| --- | --- |
| Name, definition | a line each |
| Examples | at least one that is it, and one that looks like it and is not |
| Follows from | the rule by which it can be told from what statements do and how points stand, if there is one |
| Often needs closing | yes or no |
| Version, belongs to | as for an analysis (DA-LENSDEF) |

A conversation kind is described the same way, without a rule.

## The standard kinds

| Kind | A part holds it when | Follows from |
| --- | --- | --- |
| Decision | something is settled for a group, or for oneself | a point that comes to stand decided |
| Promise | someone takes something on | a point that comes to stand promised |
| Aim | someone says what they or a group want to reach | a point that is an objective |
| Open question | something was asked, and nobody answered | a question that still stands open at the end |
| Experience | someone tells what they do, or what happened to them | |
| Problem | something gets in someone's way | a point that is a problem |
| Wish | someone says what they want something to do | |
| Argument | reasons are given for or against something | a point both supported and objected to |
| Claim | someone says how something is, in a way that could be checked | |
| Explanation | someone shows how something works or is done | |
| Progress | someone reports what was done since last time | |
| Idea | someone thinks of something new, without proposing to do it | |
| Strong feeling | someone is visibly moved, for or against | |
| Background | someone tells of their life, work, or habits | |
| Running the talk | who speaks, what comes next, who takes notes, can you hear me | statements that only run the talk or keep in touch |
| Personal talk | something outside the purpose of the conversation | |

And those that often need closing (EL-CUSTODY):

| Kind | A part holds it when | Follows from |
| --- | --- | --- |
| About someone absent | a person who is not there is judged, or something is decided about them | |
| Pay and terms | what somebody earns, is offered, or is owed | |
| Health and private life | illness, family, beliefs, or anything of the kind, of anybody | |
| Legal advice | a lawyer advises, or their advice is told | |
| Not announced | a plan that people it concerns do not know of yet | |
| Meant to stay | a speaker asks that it is not repeated | |


It is a first list, made from what the [36 kinds of analysis](../requirements/reviews/2026-12-22-kinds-of-analysis.md) look for. More are added by describing them.

## DR-CONTENT-001 Say what it is not

A kind of content shall have a definition, an example, and a near miss with what tells the two apart.

- **Satisfies:** REQ-17.5.4
- **Rationale:** "I would love a list I can sort" is a wish, and "I never find anything in that list" a problem. Without a near miss each reader draws the line elsewhere.
- **Acceptance:** A kind without any of the three is refused, naming what is missing.

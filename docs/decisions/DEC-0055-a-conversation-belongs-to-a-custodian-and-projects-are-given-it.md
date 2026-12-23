# DEC-0055 A conversation belongs to a custodian, and projects are given it

- **Status:** Accepted
- **Date:** 2026-12-22
- **Decided by:** Owner ("The rest of the decisions we'll accept", 2026-12-23), who had asked for it: "the idea of the custody of the transcript (who it belongs to and who can see it) and the inclusion of it in a project (analysis)"
- **Applies to:** trace down from UC-18.1; trace down from UC-18.2; trace down from UC-18.5; trace down from UC-18.6; EL-CUSTODY; from EL-CUSTODY follow parts, provides, owns

## Context

So far a conversation lived in one project, and whoever was in the project saw it. That answered three questions with one: whose it is, who may see it, and what it is
being studied for. A board meeting shows why that fails. The board answers for it, two teams need a piece of it each, and nobody but the board may see the whole.

## Decision

| | Is | Changes |
| --- | --- | --- |
| **Transcript** | what arrived | never |
| **Enriched version** | what is understood about it | with every correction, and as more becomes known |
| **What a project makes** | findings, corrections, notes, artifacts | with the project's work |

- **Custody is over the first two**, and lies with one person or one team. The conversation is kept in that one's space.
- **Projects are given it.** A project holds a reference and the opening it rests on: which part, in which form, for what, how long. A conversation can be in any number of
  projects.
- **What a project makes is the project's**, and stays within what it was given. When the opening ends, so does everything that rests on it.
- **A correction made in a project** goes into the conversation itself where the opening says that the project may correct. Otherwise it is a layer over it that can be offered to the custodian, as
  in DEC-0035.
- **Everything about custody is an entry in the conversation's own log**: who had it, what was opened to whom, what was released, and when each ended. So who could see what on any day can be worked out, and
  is not kept as a second record that might say something else.
- **Whoever runs the system is not a custodian.** They see that a conversation exists, how large it is, and whose, and name a new custodian where one is gone.

## Alternatives considered

- **Keep the project as the owner, and share between projects**: nothing to change. But then the first project to receive a transcript answers for it, for no better reason than that it was first.
- **Several custodians**: no single person to wait for. But when two disagree nobody answers. A team as custodian covers the need.
- **A copy for each project**: simple, and each team has its own. But nothing could be corrected, closed, or removed in one place, and nobody would know how many there are.
- **A right on each finding**: precise. But people would have to set it on every finding, again after each analysis. Here rights are on what was said, and findings follow (DEC-0056).

## Consequences

- DEC-0017 stands: a conversation is still a folder. It lies in its custodian's space now, and not in a project's.
- Someone has to open a conversation before others can work with it. A default for each kind of conversation in a team's space takes that away for ordinary meetings (REQ-11.2.2). Defaults act on a kind
  that a person stated, never on one that was only found.
- A project can lose material that its results rest on. It is told which.

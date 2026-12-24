# DEC-0060 What makes an insight's scope grow a lot

- **Status:** Accepted
- **Date:** 2026-12-23
- **Decided by:** Owner ("Accept all six", 2026-12-24). That growth of a major kind needs a person is the owner's too (DEC-0058)
- **Applies to:** trace down from REQ-18.4.7; trace down from REQ-18.4.10; from EL-RELEASE follow owns

## Context

DEC-0058 lets an insight go by itself when its scope grows a little, and has it wait for a person when it grows a lot. Something has to tell the two apart, the same way each time, and in a way a
custodian can foresee.

## Decision

It grows a lot when any of these holds:

| | Known by |
| --- | --- |
| It reaches people outside the company | rule |
| It reaches a team or project to which nothing of that conversation was ever opened | rule |
| Its custodian asked to be asked, for this conversation or for statements it rests on | rule |
| It repeats words of a statement that is closed to its readers | rule, by the quote lookup |
| It probably tells what such a statement tells, or that cannot be told | weighed: one question for each closed statement in reach, each with a share (DEC-0051) |

Otherwise it grows a little.

**A share can hold an insight back. It never lets one out** that a rule holds.

## Alternatives considered

- **Count the people it reaches**: simple. But one wrong reader is worse than thirty harmless ones, and the number says nothing about what is told.
- **Leave it to the custodian for each conversation**: the most exact. But then somebody has to think about every conversation, and most would never be set. They can be stricter where they want to.
- **The share alone**: no rules to write. But a share is a likelihood, and going outside the company is a fact.

## Consequences

- An insight from the board meeting reaches the product project by itself, since a part of that meeting is open to it. For the support team, which was given nothing, it waits.
- The table is what a company starts with. DEC-0063, if accepted, makes it a setting.
- From which share on it "probably tells" is not set. It is learned from what custodians end or change, and starts low, so that more waits than needs to.

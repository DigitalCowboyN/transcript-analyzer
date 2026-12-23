# DEC-0056 What may be seen is settled statement by statement, before anything is read

- **Status:** Accepted
- **Date:** 2026-12-22
- **Decided by:** Owner ("The rest of the decisions we'll accept", 2026-12-23), who had asked for the need: "people might have access to certain insights about a tool from a board meeting but should not have insight into the corporate leadership conversations in that same meeting"
- **Applies to:** EL-PERMS; from EL-PERMS follow owns; CC-CLOSED; trace down from UC-18.3

## Context

One meeting holds things for different people. A right on the whole meeting is too coarse. And a language model that was given everything cannot be trusted to keep part of it
to itself, whatever it is told.

## Decision

- **The statement is the unit.** It is the smallest thing the system keeps (DEC-0043), and its number never changes. A line drawn by topic would move whenever topics are drawn again.
- **Every request gets a sight first**: which statements, in which form, as of when. The permission check works it out from the openings in force at that moment.
- **The store answers within the sight.** What lies beyond it is never searched, counted, linked, or handed over. One place enforces it, for people, programs, and assistants alike.
- **Before, never after.** A model that writes for someone is given what that someone may see. Nothing that it wrote is cleaned up afterward.
- **What is made follows what it is made from.** A finding, theme, or artifact part names what it rests on already (DEC-0048). It is as open as the least open of these.
- **A likelihood closes nothing and opens nothing.** The system says where a line may be needed and how likely that is. A person draws it.

## Alternatives considered

- **A right on the whole conversation**: what there was. A team gets everything or nothing.
- **Have a model leave out what the reader may not see**: no lines to draw. But it fails now and then, and nobody notices when it does.
- **Cut the transcript in two**: no new rules. But the parts explain each other for those who may see both, and there would be two originals that are neither what arrived.
- **A right on each kind of content**: "the product team sees everything about the product, in every meeting". Short to say. But what a statement is about is only likely, and can be
  understood differently tomorrow. It is offered as a way to choose statements, and what is chosen is then fixed.

## Consequences

- What a finding rests on has to be complete. A model that read everything can be led by a statement it does not name. So this rule alone is not enough for people who see a part (DEC-0057), nor for texts
  that go further than their sources (DEC-0058).
- A part's length can be worked out from the numbers that are missing. Hiding that would take a second set of numbers, and an address would no longer mean the same to two people.
- Two people can get different answers to one question. Each answer says that it is not everything, where it is not.

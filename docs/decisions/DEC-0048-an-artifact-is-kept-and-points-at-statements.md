# DEC-0048 An artifact is kept, and points at statements

- **Status:** Accepted
- **Date:** 2026-12-22
- **Decided by:** Owner ("The rest of the decision look good", 2026-12-22), who sees that more has to be kept than the interviews, and that it grows
- **Applies to:** trace down from CAP-12; from EL-ARTIF follow parts, owns

## Context

One meeting can hold decisions, user feedback, and promises, and each belongs somewhere else. So the same statement is part of several things that live longer than the
analysis that made them. If each holds a copy of the words, a correction reaches none of them. If none is kept, nobody can say what the minutes of
March said.

## Decision

An artifact is a folder, like a conversation: a history, and a copy to read that is written anew from it.

- **It points.** Each part names the statements it rests on by address and by the history entry they stood at: `ledgerline-team/2026-03-18-weekly-planning s17 at 82`. The words are fetched
  when the enriched copy is written.
- **What goes in is an entry**: this statement, into this part, for this reason, by this person or analysis. So is leaving one out.
- **When a statement changes** after the entry named, the parts that rest on it are marked for another look. Nothing else is.
- **What was given out is kept whole**, with its words, as it was. That is the one copy.
- **It lives in one project** and points at conversations that project was given, and at what was released to it. When one is taken back, the parts that rest on it are closed and say so.

A statement does not hold a list of its uses. The graph finds them, since it keeps every link from both ends. For artifacts in projects that are not open, the overviews say which
conversations each draws on (DEC-0049).

## Alternatives considered

- **Copy the words into each artifact**: simple to read and to pass on. But a correction or a removal then has to find every copy.
- **Make every artifact again whenever it is opened**: never out of date. But a person's own wording has no place, and it differs each time.
- **Write into each statement where it is used**: found at once. But one change is then made in two places, and a statement tells whoever reads it about projects
  they may not see.

## Consequences

- An artifact is read, corrected, removed, and shown to assistants in the same way as a conversation.
- A standing artifact such as a feedback record grows by entries, so what is new since a given day is known.
- Taking a person's words out has to reach the copies that were given out and are still kept (REQ-12.4.2).

## Revisions

- 2026-12-22: said that it may point into other projects, each reader seeing the words they may see there. Changed for custody (DEC-0059, proposed): it stays with what its project was given.

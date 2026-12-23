# DEC-0057 An opened part is understood again, from itself alone

- **Status:** Accepted
- **Date:** 2026-12-22
- **Decided by:** Owner ("The rest of the decisions we'll accept", 2026-12-23)
- **Applies to:** trace down from REQ-18.3.3; DR-COPIES-007; DR-MEANING-016

## Context

The enriched version says of each statement what was meant, with the names and things it is about in place of words that point to them (DEC-0044). That is its value, and here it is the danger. In
[the worked example](../../data/examples/board-meeting/README.md) someone asks "Does that move the importer?" The words are harmless. Their meaning reads "Asks whether dismissing Martin delays the fix to
the importer."

## Decision

**An opened part gets an enriched version of its own.** It is made by the same steps, from the opened statements and nothing else. What it cannot know it says it cannot know: "something said in a part
that is not shown".

- **Corrections to words and speakers carry over**, since they are about the opened statements themselves. A correction to a meaning carries over only when everything it rests on is open.
- **It has a title of its own**, a list only of the people who speak or are named in it, and a history of its own. None of the three is taken from the whole.
- **The same part is made once.** It is a result under a recipe key (DEC-0031), and the key takes in which statements are open. Two projects given the same part share it.
- **Findings, themes, and answers for its readers are made from it.**

## Alternatives considered

- **Leave out the closed statements and keep the rest as it is**: costs nothing. But the example shows what it lets through.
- **Search the open meanings for words from the closed part**: cheap. But "engineering gets a new head" shares no word with "I want to let Martin go".
- **Have a model rewrite each meaning so that it gives nothing away**: it has to be shown the secret to do that, and what it misses nobody sees.

## Consequences

- One more reading for each different part. The steps and prices are those of a conversation of the length of the part, so a third of an hour costs about a third of what the hour did.
- The reading is less sure where the closed part would have explained something. It says so, statement by statement, like any other doubt.
- What the words themselves tell still stands. "By a month, I would think" says that something delays the work. Only the custodian can judge whether that is too much.
- The first look at whether this holds is part of VER-SIGHT, with secrets planted in the closed part.

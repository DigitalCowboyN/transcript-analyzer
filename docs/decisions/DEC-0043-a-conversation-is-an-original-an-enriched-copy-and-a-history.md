# DEC-0043 A conversation is an original, an enriched copy, and a history

- **Status:** Accepted
- **Date:** 2026-12-22
- **Decided by:** Owner ("the same file with an original then a copy that is enriched (who, when, context, sequence, etc)", with "history for each sentence as the context gets added, changed and removed", 2026-12-22)
- **Applies to:** trace down from UC-02.4; trace down from UC-05.5; from EL-STORE follow parts

## Context

A transcript arrives with words and, at best, names. What it is worth lies in what surrounds each statement: an "okay" can be a yes to a
proposal, a sign of listening, or the start of a new point. The previous project cut transcripts into sentences to hold on to
this. It gave each a purpose out of 24, "Answer" for one, and never recorded what was answered.

## Decision

A conversation is a folder with three things in it.

| Thing | Holds | Changes |
| --- | --- | --- |
| **Original** | the text as it arrived | never |
| **Enriched copy** | the same words in the same order, cut into numbered statements, each with its context: who, when, to whom, about what, what it does, what it responds to, what its words stand for, and any doubt | written anew after every change |
| **History** | every addition to, change of, and removal from any statement's context, by a person or a method, one entry each | only added to |

The enriched copy is what models, assistants, and people read. It can always be made again from the other two and the results kept beside them, so
it is never edited by hand, and nothing is lost with it. It names the last entry it includes.

`data/examples/one-meeting/` shows one.

## What was measured

A made-up project of 1,000 hour-long conversations with context on each of its 560,000 statements was read from its enriched copies and linked in
memory in 0.27 seconds, and took 164 MB. Writing one enriched copy anew and forcing it to the disk took 0.4 milliseconds, and less than 0.7 in 95 of 100
tries.

## Alternatives considered

- **Context in a file of its own beside the text**: the text stays bare. But whoever reads one always needs the other, and a model would have to match them by
  number, which is where it makes mistakes.
- **One record for each statement**, as the previous project had: easy to change one. But a conversation is then put together from hundreds of pieces before anyone can
  read it, and a model sees statements without what surrounds them.
- **Only the history, and everything else worked out when asked**: nothing twice. But then there is no file a model can simply open.

## Consequences

- What a method made of a statement now has a history as well. DEC-0015 said nobody needs that. For statements it was wrong.
- A better method that reads a conversation again adds an entry for each statement it understands differently, and none for the rest.
- The enriched copy is one more place that holds a person's words, so a removal has to reach it. Writing it anew does that.

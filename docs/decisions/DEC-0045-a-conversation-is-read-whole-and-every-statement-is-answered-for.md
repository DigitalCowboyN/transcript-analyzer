# DEC-0045 A conversation is read whole, and every statement is answered for

- **Status:** Proposed
- **Date:** 2026-12-22
- **Decided by:** Not yet decided. The owner agrees to one reading of the whole, and worries that single statements get lost in it
- **Applies to:** from EL-MEANING, EL-SPLIT follow parts

## Context

What a short reply means depends on what came before. [An older study](https://arxiv.org/pdf/1806.11420) shows two replies "Yeah." that a reader without
context labels alike, and one with context tells apart. So the conversation has to be read whole. But a reader that answers for hundreds of
statements at once can do each a little less carefully. [One study](https://arxiv.org/pdf/2610.40241) found that judging fifty things in one request changes
12 to 23% of the verdicts, while the total score hides it. No study was found that compares the two for current models on this
task.

## Decision

1. **A rule cuts the statements**, not the model, and numbers them. Nothing can be left out without its number being missed.
2. **One reading** of the whole conversation, or of a part of it (DEC-0020), returns the context of every number.
3. **A count.** Any number without an answer is asked for again, with the talk around it. If it still has none, the enriched copy says so.
4. **A second look** at those that matter most or are most easily misread: each reply of a few words, each statement marked as doubtful, and each that a decision, promise, or
   agreement rests on. It reads the statement and what came before it, and does not see the first answer. Where the two differ, the
   statement is marked as doubtful, with both.

## What was tried

One reading of the reference meeting by hand of a model gave context for all 81 statements. Its 17 shortest do eight different things. It is
[shown whole](../../data/examples/one-meeting/enriched.txt). One meeting of a quarter of an hour, not checked by a person, shows that
it can be done, and not how well.

## Alternatives considered

- **Sentence by sentence, each with a window around it**, as the previous project did: every sentence gets full attention. But one
  interview took more than a thousand requests, and what a reply answers can lie outside the window.
- **Read whole and trust it**: one request. But then nobody would know what was passed over.
- **Read everything twice**: finds more differences. But it doubles the cost for statements that nothing depends on. It can be switched on.

## Consequences

- The second look costs about as much again as the first for a talkative meeting. How much it finds is measured, and it is dropped if that is little.
- A set of short replies that people have marked is needed before any of this can be scored (REF-SHORT).

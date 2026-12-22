# DEC-0051 How meaning is judged is settled by a trial

- **Status:** Accepted
- **Date:** 2026-12-22
- **Decided by:** Owner ("The rest of the decision look good", 2026-12-22), who had said: "Leave whatever touches judgment open as the very next step to figure out. I want to test this yes, and I want to try using a decision model as part of that test. This is perhaps the most important step"
- **Applies to:** from EL-MEANING, EL-JUDGE follow parts, provides; trace down from UC-16.1; trace down from UC-16.3; trace down from UC-17.2

## Context

The system finds out what people mean and checks that it did. Everything else rests on that (CAP-16). So how it is done is not chosen by argument.

**This record decides nothing about who or what judges.** It says what is open, what will be compared, and what will settle it.

## Decision

How meaning is judged stays open until a trial has compared the ways below on the same questions. Until then the design asks its closed questions in one place
(EL-JUDGE) and assumes nothing about who answers.

## What is open

1. What is asked about each statement, and in what order. IF-CHOOSE holds a first list.
2. Who or what answers each kind of question.
3. What is in view when it answers: the whole conversation, the points open at that moment, an earlier answer or not.
4. When it should say that it cannot tell.
5. What is done with an answer that is unsure: let it stand, look again with more in view, pass it to another judge, ask a person, or leave it open, and at which shares.
6. Whether the next judge is told the shares of the first. They are one more thing to go by, and may also pull it along.
7. What counts as right where careful people differ. In [one study](https://arxiv.org/pdf/2104.04470) people mostly agreed on what a reply does, and differed on
   what it was meant to do in more than half of the cases.

Wherever the design judges meaning, it waits for this:

| Judgment | Where |
| --- | --- |
| What a statement does, to what, to whom, and what its words stand for | EL-MEANING |
| Whether the words say what was meant | EL-MEANING |
| Whether two statements speak of the same point | EL-MEANING |
| Whether quoted words support a finding | EL-SECOND (DEC-0029) |
| How sure any of it is | EL-JUDGE, EL-CONF (DEC-0030) |
| Whether two names are one person, or two findings one theme | EL-IDENT, EL-THEME (DEC-0033) |
| What a conversation is, which kinds of content it holds, and where | EL-SURVEY (DEC-0053) |

Where a point stands, what was left out of a read-back, and what rests on what are not on the list. They follow by rule.

## What a decision model is

A kind of model that came out in the autumn of 2026. It writes no text. It takes material and a closed question, and returns a share for each answer allowed: yes or no, one of a list, or a
score. That is what most of the questions in IF-CHOOSE ask for.

**The shares are the point of it, more than the answer.** The owner: "Even a false positive can be routed if it comes with a probability", so that "we spend additional effort in places where it is needed and not where it isn't."
A judge that is right less often but knows when it is unsure can be worth more than one that is right more often and never says so.

| | A language model | A decision model |
| --- | --- | --- |
| Finds what is not on a list, such as a new point or what was meant in full | yes | no, it chooses among answers it is given |
| Follows several steps, such as "that" leading to s17, and s17 to s8 | yes | weak at it: on hard questions nobody could look up, [an outside benchmark](../design/reviews/2026-12-22-which-decision-model.md#what-there-is) has every one of them, Jev included, close to guessing |
| Many questions about the same material | one long reply, less careful the longer it is | read once, each question by itself |
| Says how sure it is | in words or numbers that it writes like any other text, and that no measurement stands behind. They may hold all the same: [the outside benchmark](https://github.com/fstandhartinger/jevbench/tree/main/results/v1.4.2.2) gives the written numbers of one, DeepSeek V4.1 Flash, 96 of 100 for holding, and the shares of Jev 76. So the trial asks for them too | as a share, which still has to be checked. [NVIDIA says of its own](https://www.techtimes.com/articles/332658/20261216/nvidia-nemotron-35-decision-ships-model-card-warns-confidence-not-probability-correctness.htm) that it is not the chance of being right |
| Cost and time for each question | higher | far lower |

There are many, and the open ones of a few gigabytes are [level with Jev](../design/reviews/2026-12-22-which-decision-model.md), which was the first. An open one is tried first: it runs on one's own
machine, so no word leaves it and no account is needed. Being small and open is no proof that it works, so a model has to pass
[a check on real meetings that people have marked](../design/reviews/2026-12-22-which-decision-model.md#the-check) before the trial uses it. The first, decider 4B,
[passed for one kind of question of three](../design/reviews/2026-12-22-which-decision-model.md#results): what a statement does. Whether an "okay" agrees or only listens it cannot tell, and says so. [Jev](https://spice.ai/learn/typesafe-jev), a service, and
[Nemotron 3.5 Decision](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16), open but larger, stay in reserve.

## What will be compared

| | Way | What speaks for it | What speaks against it |
| --- | --- | --- | --- |
| A | A language model reads the whole and judges everything in one go | sees everything, one request | careful about hundreds of things at once? how sure is it? |
| B | A decision model judges statement by statement, with the points open at that moment | each question gets full attention; shares | who names the points? several steps at once |
| C | A language model names the points, says each meaning, and proposes the readings. A decision model weighs them without knowing which was preferred | one discovers, the other validates | two models, and a reading that nobody proposes is never weighed |
| D | As C, and where the shares are close, a language model or a person is asked once more | effort goes where the doubt is | more steps |
| E | People | the measure for all the others | slow |
| F | A decision model goes first over every statement. What it is sure of stands, and the rest goes to a language model with more of the conversation in view, with or without the shares | the costly judge reads only what needs it, and has one more thing to go by | what it gets wrong while sure is never looked at again |
| G | A decision model taught beforehand on meetings that people have marked, in the place it has in B, C, or F | what little teaching there was so far [did more than size](../design/reviews/2026-12-22-which-decision-model.md#what-teaching-does) | marked examples of our own kind are needed; may not carry over to other talk |

C is how the owner's own words can be read: "it discovers and validates". That makes it worth trying and settles nothing.

## What settles it

For each kind of question by itself, on statements that two people have marked apart: how often it is right, how well its shares hold, how many of its mistakes they point to, how often it agrees with itself, time, and cost, beside how
often the two people agree (REQ-16.5.1, REQ-16.5.2). A yes that nobody said and a no that was missed weigh more than a doubt too many (REQ-16.5.3). Different kinds of question may go to different judges.

The [plan of the trial](../design/reviews/2026-12-22-what-people-mean.md#the-trial) says what is needed to begin.

## Alternatives considered

- **Choose now, by argument**: quicker. But no study was found that compares these ways on this task, and a mistake here is a mistake in everything.
- **Give all judging to the strongest language model and move on**: the simplest to build. It is way A, and wins if it does best.
- **Leave judging to each analysis**: nothing in common to build. But then each finds its own meaning in the same "okay".

## Consequences

- One part answers all such questions (EL-JUDGE), so the rest can be designed without the answer.
- A service that is new here has to be approved by the owner before it gets anything but made-up conversations (DEC-0021).
- Marked statements come first. Without them no result means anything. For three kinds of question, whether a reply is more than listening, what it does, and what it responds to, people have
  marked enough already (REF-MEETINGS). What was meant, and which point it acts on, still has to be marked (REF-SHORT).

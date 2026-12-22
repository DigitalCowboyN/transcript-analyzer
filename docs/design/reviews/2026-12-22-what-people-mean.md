# What people mean

What the owner's answer of 2026-12-22 changed, why, and what the next step needs. Where this note and a record disagree, the record holds.

## What the owner said

> The enriched copy is plain text and you consider this AI first? Just text only and each time the agent has to figure out what the whole blob means?

> Leave whatever touches judgment open as the very next step to figure out. I want to test this yes, and I want to try using a decision model as part of that test. [...] it discovers and
> validates what [...] people are actually saying not what is written in text. It is the beating heart of the project.

## What was wrong

The first form was a text with a line of context above each statement. It was easy for a model to read, and that was taken for AI first. Three things were missing.

1. **What was meant.** It said `accepts s23, s24`, and not what that came to.
2. **What the talk was about.** Nothing named the promise that was accepted, so nothing could say where it stood.
3. **An answer.** Every agent had to read everything and add it up, each time, and each in its own way.

## What changed

| | Before | Now | Record |
| --- | --- | --- | --- |
| Intent | what a statement does, as part of cutting up a transcript | a capability of its own, on which the others rest | CAP-16 |
| What is kept | text with context | each statement's meaning in full, and the points it acts on, as records beside the words | DEC-0043, DEC-0044 |
| What an "okay" is | a link to an earlier statement | what it does to a point on the table | DEC-0052 |
| Where things stand | for each agent to work out | worked out by rule, at any moment, and new at once after a correction | EL-POINTS, SM-COURSE |
| What an agent gets | a conversation to read | an answer of a few lines, with the words at hand | EL-AGENT, SC-STANDS |
| Who judges | one reading, with a second look at what matters | open | DEC-0051, EL-JUDGE |

[The example](../../../data/examples/one-meeting/asked.txt) shows requests and replies.

## What this does not show

- One made-up meeting, tidy, a quarter of an hour long, worked through by hand by a model that knew what the design wanted to show. That the records can hold what was
  meant is shown. That a system can fill them rightly is not.
- The studies named in the decisions were read as summaries.
- Real talk is less orderly. Points overlap, are never named, and are dropped without a word.

## The trial

The next step. It settles DEC-0051, and nothing is built on an answer before that.

**The question.** For each kind of question in [IF-CHOOSE](../IF-CHOOSE-questions-of-judgment.md): who or what finds out best what was meant, and who knows best when it does not know?

**The material.** The five sample conversations, which are made up, so they may go to any service. They hold about 600 sentences, of which about 170 have six words or fewer. Statements
whose words say something else than what was meant are too few in them, and have to be written or found.

It holds the questions of the [map of a conversation](2026-12-22-what-a-conversation-is-about.md) too: they are closed questions about the same words, and marking them costs little once a conversation has been read closely.

**The measure.** For whether a reply is more than listening, what it does, and what it responds to, real meetings marked by people are at hand (REF-MEETINGS), so these three can begin at once.
For the rest, two people mark the same statements apart from each other, without seeing what any model said: what it does, to which point, whether it is more than listening, whether the
words say what was meant, and how sure they are. "Cannot tell" is an answer. The hand-made records of the reference meeting are not used, since a model wrote them. A model cannot be the measure of models.

**Who judges.** The ways A to D and F of DEC-0051. A is Claude, run headless under the owner's licence. For B, C, D, and F a decision model joins it. An open one is tried first, on the
machine at hand, so that no word leaves. Which one, and whether it is good enough to be worth trying at all, is settled by [a check of its own](2026-12-22-which-decision-model.md).

**In what order.**

1. Check the decision model on REF-MEETINGS. One that fails a kind of question there is not asked it here.
2. Agree on the questions and write one page on how to mark. Mark twenty statements together, and change what was unclear.
3. Each marks the rest apart. How often the two agree is the first result, and shows which questions make sense at all.
4. Put the questions to each way of judging, three times each.
5. Look at each kind of question by itself: right, sure when right, the same each time, time, cost. Draw how many mistakes are caught for how many answers passed on, and compare the ways at the same effort. Read every yes that nobody said, and every no that was missed.
6. Choose for each kind of question, write it into DEC-0051, and then try real conversations.

**What would be a surprise worth having.** A decision model that does as well as a language model at "is this more than listening?" and "which open point?" could judge every statement by itself, at
little cost, and run where nothing leaves. One that is always sure of itself is of no use here, however often it is right.

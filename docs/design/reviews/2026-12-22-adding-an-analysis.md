# Adding an analysis, and running it over the past

Written on 2026-12-22. Where this note and a record disagree, the record holds.

## What the owner asked for

> In the transcript analyzer, at some point I will want to add a new analysis, when I do I want this to be smooth and have the option to scan all or a subset of past transcripts for that content. Determine if this is a subset of existing capabilities or a new one and chart it out.

## A new capability, or part of one?

**Part of one.** It belongs to [CAP-13](../../requirements/CAP-13-answer-new-kinds-of-questions.md), whose intent is that new kinds of analysis can be added. No new kind of result comes out of it, and nobody would want it without that capability.
But it is a goal of its own, with its own beginning and end, and only one requirement spoke of it. So it is a use case now, UC-13.5, "Look through past conversations". Five other capabilities take part in it, as the chart shows.

What was missing:

| Missing | Why it matters | Now |
| --- | --- | --- |
| Choosing a part | It was everything or one at a time | REQ-13.5.1 |
| Past, coming, or both | It was not said what happens to those that arrive meanwhile | REQ-13.5.3 |
| Beginning with a few | A bad description was paid for two hundred times | REQ-13.5.4 |
| Knowing where nobody looked | "Nothing found" and "nobody looked" were the same | REQ-13.5.5, REQ-13.5.6 |
| Stopping, bringing up to a new version, taking back | Two hundred runs had nothing in common | REQ-13.5.7, REQ-13.5.10, REQ-13.5.11 |
| Not getting in the way | New conversations would have waited, artifacts changed overnight, and two hundred messages gone out | REQ-13.5.8, REQ-13.5.9, DR-NOTICE-006 |
| An easy beginning | One had to write definitions from nothing, and could write one that was there already | REQ-13.4.6, REQ-13.4.7 |

## The chart

Each step: what a person does or sees, the need behind it, and the part that does it. Those marked "new" came with this review.

```yaml
add an analysis:
  1 say what you are after:
    you: mark a few passages, or describe it
    needs: [REQ-13.4.6 new, REQ-13.4.1, REQ-03.5.2]
    done by: [EL-WLENS, EL-LENS]
  2 see whether something finds it already:
    you: use that one, or go on
    needs: [REQ-13.4.7 new]
    done by: [EL-LENS]
  3 try it on one, keeping nothing:
    you: change the description until it fits
    needs: [REQ-03.5.5]
    done by: [EL-WLENS, EL-EXT]

look through the past:
  4 begin with a few:
    you: mark results right, wrong, or missed
    needs: [REQ-13.5.4 new]
    done by: [EL-WLENS, EL-STEPS]
    if it is not good enough: back to 1
  5 choose:
    you: all | by project, date, kind, participant, likely content | by hand
    and: past | coming | both
    needs: [REQ-13.5.1 new, REQ-13.5.3 new, REQ-17.4.1]
    done by: [EL-WLENS, EL-SEARCH]
  6 see what it takes:
    you: see how many, what cost, how long, what is left out; then yes or no
    needs: [REQ-13.5.2 new, REQ-10.4.2, REQ-10.4.3, REQ-09.5.2]
    done by: [EL-COST, EL-USES]
  7 it runs behind the day's work:
    already there for each conversation: [speakers, what statements mean, points, map]
    new for each conversation: [find, prove, rate]
    needs: [REQ-13.5.8 new, REQ-17.3.1, REQ-10.2.2]
    done by: [EL-STEPS, EL-QUEUE, EL-PIPE]
  8 use it as it comes:
    you: read, correct, stop, or let it go on
    needs: [REQ-13.5.7 new, REQ-13.4.4]
    done by: [EL-STEPS, EL-WFIND]

afterward:
  9 know where it has looked:
    groups: [looked through, passed over, left out, failed, never asked for]
    needs: [REQ-13.5.5 new, REQ-13.5.6 new, REQ-17.3.3]
    done by: [EL-STEPS, EL-COUNT, EL-WLENS]
  10 let artifacts have it:
    you: agree to all or part of one proposal
    needs: [REQ-13.5.9 new, REQ-12.3.3]
    done by: [EL-ARTIF]
  11 go further or go back:
    widen: [REQ-13.5.4 new]
    bring up to a new version: [REQ-13.5.10 new]
    take it all back: [REQ-13.5.11 new]
    done by: [EL-STEPS, EL-CORR]
```

The same as a scenario is [SC-PAST](../SC-PAST-look-through-past-conversations.md), its states are in [SM-THROUGH](../SM-THROUGH-life-of-a-look-through.md), the choices behind it are in
[DEC-0054](../../decisions/DEC-0054-past-conversations-are-looked-through-as-one-piece-of-work.md) (proposed), and every design requirement by need is in [VW-T13](../VW-T13-from-intent-to-design-cap-13.md).

## Why it can be smooth

What takes long about a conversation is done when it arrives: who speaks, what each statement means, and what it holds. A new analysis builds on that, and only looks for what is new. By arithmetic, two hundred conversations of an hour
cost between 8 and 80 dollars to look through (DEC-0054). The scarce thing is a person's attention, which is why it begins with a few.

## What is not known

- Whether a description drawn up from three passages is any good. It rests on the same models as the rest, and nothing has been tried.
- Whether five conversations are enough to judge one. For something that comes up in one of ten, they are not, and likely ones have to be picked (REQ-17.4.1).
- The cost and time in practice.

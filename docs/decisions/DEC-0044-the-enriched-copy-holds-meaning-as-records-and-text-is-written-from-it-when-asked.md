# DEC-0044 The enriched copy holds meaning as records, and text is written from it when asked

- **Status:** Accepted
- **Date:** 2026-12-22
- **Decided by:** Owner ("The rest of the decision look good", 2026-12-22), who had turned down the first proposal, text alone, and agreed with the approach "if we use more than just plain text, or modify the idea a bit"
- **Applies to:** from EL-COPIES follow parts, provides

## Context

The first proposal was a text: each statement with a line of context above it. The owner asked: "Just text only and each time the agent has to figure out what the
whole blob means?" That was right. The text said `accepts s23, s24`. Nothing said what had been accepted, that it was a promise with a date, or
whether it held to the end. Every agent would have to read the whole and work that out, and not twice the same way.

What an agent works best with is not a text that is easy to read. It is the answer, already understood, with the way back to the words.

## Decision

Three layers, each made from the one before.

| Layer | Holds | Made by |
| --- | --- | --- |
| **Words** | what was said, as it arrived | nobody; it never changes |
| **Meaning** | for each statement: what was meant, in a sentence that stands alone; what it does, and to which statements and points; to whom; what its words stand for; any other reading | judgment (DEC-0051), or a person |
| **Standing** | for each point: how it went, where it stands, who said nothing | a rule, whenever asked (DEC-0052) |

The enriched copy keeps the first two as records, one on a line, in JSON. [One meeting](../../data/examples/one-meeting/enriched.jsonl) shows them.

**Text is written from the records when someone asks**, by a rule that adds nothing. [Some requests and their replies](../../data/examples/one-meeting/asked.txt) show it.
A language model still takes in text, so it gets some at that moment: the few lines that answer. Programs, the graph, and a decision model get the records.

**An agent asks by meaning**: where does this stand, what did Sam take on, what was settled and left out of the read-back? It seldom needs a whole conversation.

**When nothing kept answers**, the words are read again with the question in mind (DR-ASK-006).

A statement keeps its number for good. One that is split keeps its number and adds a letter to each part, and one that is joined keeps the first. The shape has a version, which the file names.

## What was measured

The reference meeting has 81 statements and 23 points. The records were made by hand by a model, and no person has checked them.

| | Words alone | Words with a line of context, as first proposed | Records |
| --- | --- | --- | --- |
| Size of the whole, in characters | 5,600 | 11,900 | 30,200 |
| What an agent takes in for one of ten usual questions | all of it, or whatever a search turns up, and works out the answer | the same | 230 to 440, 360 on average, and nothing to work out |
| Statements about the design document that a search for its subject finds, of 6 | 1 | 1 | 4 |
| Statements about budgets as a range, of 7 | 1 | 3 | 5 |
| Finds what was settled and left out of the read-back | if the agent notices | if the agent notices | by rule: two points |

The records are larger, and that is of no matter, because nobody reads them from end to end.

## What others found

These were read as summaries of the studies and not in full.

- For: explicit state [helps agents that work with meetings](https://aclanthology.org/2026.emnlp-main.1377.pdf), and memory that is organized
  [keeps track of things that change](https://arxiv.org/html/2602.11243v4) where a search over raw text loses them.
- Against relying on it alone: [one study](https://arxiv.org/pdf/2609.36059) kept only raw records and judged them when asked, and got 91.7% where a graph written beforehand
  got 84.4%, since whatever is written beforehand can leave out what a later question needs. [Another](https://arxiv.org/html/2603.02473v2) has raw passages ahead of extracted facts.

So meaning is kept and the words are kept with it, and neither stands in for the other.

## Alternatives considered

- **Text alone**: the first proposal. Small, and read by anything. But it is worked out anew by every reader.
- **Markdown**: the same, with headings.
- **Raw words, and judging only when asked**: nothing is ever out of date, and the evidence above speaks for it. But then the same "Perfect." is judged again with every question, may
  come out differently each time, and nobody can correct it once for all. It is kept as the way for questions that nothing kept answers.
- **A graph database**: the same records and links, in a program of its own. DEC-0017 weighed it.
- **Search by numbers that stand for meaning (embeddings)**: finds what is worded differently. It cannot say who agreed to what, or show why something was found. With meanings written in full, plain word
  search already finds much more. It can be added later as an index made from the meanings.
- **Knowledge prepared inside a model ([one form](https://arxiv.org/pdf/2506.06266))**: the closest to a model's own form. But it is tied to one model, nobody can see or correct
  what is in it, and removing a person's words from it cannot be shown.

## What would change it

- The comparison of forms (DR-RUNNER-006) shows that agents do as well with the words alone.
- Too many questions have to go back to the words. Then too little is kept, or the wrong things.

## Consequences

- Everything rests on the meaning being right, so how it is judged matters more than any other choice here (DEC-0051).
- A person's words now also show in the meaning of what others said, so a removal has to reach that (DR-REMOVE-008).
- A meaning is never shown as a quotation (DR-CTX-002).

## Revisions

- 2026-12-22: rewritten. The first proposal was plain text in a fixed shape.

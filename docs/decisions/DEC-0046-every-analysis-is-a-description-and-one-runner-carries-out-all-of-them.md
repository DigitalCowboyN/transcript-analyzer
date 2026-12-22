# DEC-0046 Every analysis is a description, and one runner carries out all of them

- **Status:** Accepted
- **Date:** 2026-12-22
- **Decided by:** Owner ("The rest of the decision look good", 2026-12-22), who expects the demand for new analyses to grow
- **Applies to:** trace down from CAP-13; from EL-STUDY, EL-LENS follow parts

## Context

Thirty-six kinds of analysis were listed (docs/requirements/reviews/2026-12-22-kinds-of-analysis.md), and more will come. They differ in what they look at, from
a statement to the whole company, and in what they look for. They do not differ in what has to be done: choose the material, read or count, prove, keep, and
make again when something changes.

## Decision

An analysis is a description, kept as data in the library that holds the lenses. It says:

- **what it looks at**: a statement, a conversation, a project, a span of time, or the company;
- **what it builds on**: what statements mean, where points stand, or results of other analyses;
- **what it looks for**: types, each with a definition, an example, and its fields, as in a lens;
- **what the program counts** and what the model reads (DEC-0047);
- **when it runs**: when asked, when something it looks at arrives or changes, or at set times.

One runner carries out all of them. A lens is the analysis that looks at one conversation. Every result has the shape of a finding, so proof, correction,
history, and review work for all of them without knowing which analysis they came from.

## Alternatives considered

- **A program for each analysis**: each fits its task exactly. But each brings its own way of proving, correcting, and keeping, and the thirtieth takes as long as the first.
- **No fixed analyses, only questions to an assistant**: most flexible, and possible too (UC-06.4, CAP-15). But an answer worked out anew each time cannot be compared with last month's.
- **Let an analysis bring its own code**: can do anything. But whoever writes one could then read everything.

## Consequences

- What builds on what is known, so a corrected action item leads to the follow-up of promises that used it, and only that is made again.
- An analysis that needs something the description cannot say needs a change to the runner. The list was read with this in mind, and none of the thirty-six seems to.

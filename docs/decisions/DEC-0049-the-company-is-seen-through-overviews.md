# DEC-0049 The company is seen through overviews

- **Status:** Accepted
- **Date:** 2026-12-22
- **Decided by:** Owner ("The rest of the decision look good", 2026-12-22), who wants company-wide questions, for certain people only
- **Applies to:** trace down from CAP-14; from EL-WIDE, EL-COPIES follow parts

## Context

Files and a graph in memory are good at one project and weak at all of them at once (DEC-0017). Opening every project for each question is slow, and gives one request everything
there is. The model's own limit comes sooner: 100,000 conversations are about 1.5 billion tokens, and it reads one million.

## Decision

**Every level has an overview**, written anew with whatever it stands for: a conversation's, a project's, a team's. A project's overview is a file of lines like
the enriched copy: its themes with their counts by month, its decisions, the names it speaks of, its artifacts, and a line on each conversation. Each line
leads to what it stands for.

**A company-wide question reads overviews first**, and opens projects only to fetch the statements it cites. Which overviews it may read is settled before, by the right of
the asker and what participants agreed to. What a person may see only as patterns is taken from overviews, and nothing is opened.

**Themes are brought together step by step.** A theme that is new in a project is compared with the company's list, which one request holds, and joins one of them or
is added. Nobody ever compares everything with everything.

## What was measured

The overviews of 1,000 made-up projects with 100 conversations each, 80 MB in all, were read into memory in 0.13 seconds and took 90 MB. A question over their 100,000 themes by month took 8
milliseconds.

## Alternatives considered

- **Open every project**: nothing more to keep. Measured, 10,000 conversations took 1.7 seconds and 763 MB, so 100,000 would take some 17 seconds and 8 GB.
- **One company-wide database beside the files**: any question in one place. But it has to be kept in step, and holds every team's words together, which is what
  keeping projects apart is meant to prevent.
- **Search by meaning over every statement**: finds similar words across teams. But it answers from what resembles the question and cannot say how widespread something is. It can be added as an
  index over the overviews if themes are missed.

## Consequences

- What no overview mentions, no company-wide question finds. An asker who may see words can ask the projects themselves, which takes longer.
- An assistant finds its way in the same manner, from the overview down (REQ-15.1.3).
- An overview holds counts from conversations with different agreements, so it is written in two versions, one with only what may leave the team.

# DEC-0044 The enriched copy is lines of text that models and programs both read

- **Status:** Proposed
- **Date:** 2026-12-22
- **Decided by:** Not yet decided
- **Applies to:** from EL-COPIES follow parts, provides

## Context

The enriched copy is read by models first (DEC-0042), by programs that build the graph from it, and by people. Models are paid by
length, and read less well the longer the text is (DEC-0020).

## Decision

Plain text in a fixed shape. A few lines at the top say what the conversation is and how to read the file. Then come its topics, and under each its statements: one line
for the context, and the words on the next, set in. [One meeting](../../data/examples/one-meeting/enriched.txt) shows it.

A statement keeps its number for good. One that is split keeps its number and adds a letter to each part, and one that is joined keeps the first.
The shape has a version, which the file names.

## What was measured

One meeting of 81 statements, with the same content in both forms: 11,300 characters as text, 19,100 as JSON. The words alone are 5,300.

## Alternatives considered

- **JSON**: any program reads it without new code. But it is 70% longer here, and the names of the fields are repeated with each statement.
- **Markdown**: familiar to models, and looks well when shown. But it has no place of its own for what a statement responds to, so a shape would have to be set
  on top of it.
- **A shorter code for each thing a statement does**: shorter still. But a model has to look up every code, and a person cannot read it.

## Consequences

- Outside studies do not settle which form models read best. [One](https://arxiv.org/pdf/2411.19504) found Markdown better than the rest for tables, and
  [another](https://arxiv.org/pdf/2607.19257) that most forms do equally well at recalling things and plain text costs least. Length was measured here and quality was not. The evaluation tool compares forms (DR-RUNNER-006), and the form changes if another does better.
- We write and check the reader for this shape ourselves.

# POL-0004 Decisions hold no implementation

- **Applies to:** domain Decisions
- **Mode:** Warn
- **Check:** no-code-blocks
- **Status:** Active
- **Rests on:** DEC-0006
- **Date:** 2026-12-20

## Rule

A decision record says what was chosen and why. Code, and the step-by-step plan for building
it, live in the project and in work plans that the record links to.

## Why

Decision records are durable; code and plans change much faster than the decisions behind them.
A record that carries code goes stale with the first change to it. The old project kept the same
line: decisions say what and why; specs are disposable.

## What it flags

A block of code in a decision record. A short name in running text, such as a keyword the
decision is about, is not flagged. Design documents are outside this policy: an interface
definition may need an example.

## How to resolve

Move the code to the project or to a work plan, and link to it.

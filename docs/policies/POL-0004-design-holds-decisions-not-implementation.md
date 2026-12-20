# POL-0004 Design holds decisions, not implementation

- **Domain:** Design
- **Applies to:** Decision records
- **Mode:** Warn
- **Check:** design-holds-no-code
- **Decided by:** Owner
- **Date:** 2026-12-20

## Rule

A decision record says what was chosen and why. Code, and the step-by-step plan for building
it, live in the project and in design documents that the record links to.

## Why

Decision records are durable; code and plans change much faster than the decisions behind them.
A record that carries code goes stale with the first change to it. The old project kept the same
line: decisions say what and why; specs are disposable.

## What it flags

A block of code in a decision record. A short name in running text, such as a keyword the
decision is about, is not flagged.

## How to resolve

Move the code to the project or to a plan, and link to it.

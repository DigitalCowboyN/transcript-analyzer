# POL-0001 Intent names no solution

- **Applies to:** domain Intent
- **Mode:** Warn
- **Check:** solution-terms
- **Status:** Active
- **Rests on:** DEC-0006
- **Date:** 2026-12-20

## Rule

Capabilities, use cases, and requirements name no technology, language, product, storage,
format, interface, or algorithm, and hold no code. Solution-specific content belongs in design
documents and decision records, never in intent.

## Why

The owner's rule (2026-12-20): requirements, use cases, and capabilities remain abstract.
Intent that names a solution decides before design has weighed the alternatives, and goes stale
when the solution changes.

## What it flags

Any term from the checker's default list or from `docs/requirements/solution-terms.txt`, if the
project adds one, and any code, anywhere in a capability file, Source lines included. Only the names of the old project's
records, such as `CAP:<slug>`, are skipped.

## How to resolve

State the need the term stood for. If the term records a choice, put the choice in a decision
record that applies to the requirement, and keep the requirement abstract. If a word is
solution-specific for this project only, add it to `solution-terms.txt`.

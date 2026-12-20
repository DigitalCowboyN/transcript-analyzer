# POL-0001 Intent names no solution

- **Domain:** Intent
- **Applies to:** Capabilities, use cases, and requirements, in every line of their files, Source lines included
- **Mode:** Warn
- **Check:** intent-solution-terms
- **Decided by:** Owner
- **Date:** 2026-12-20

## Rule

Capabilities, use cases, and requirements name no technology, language, product, storage,
format, interface, or algorithm, and hold no code. Solution-specific content belongs only in the
design domain.

## Why

The owner's rule (2026-12-20): requirements, use cases, and capabilities remain abstract, and
only records in the design domain hold solution-specific content. Intent that names a solution
decides before design has weighed the alternatives, and goes stale when the solution changes.

## What it flags

Any term from the checker's default list or from `docs/requirements/solution-terms.txt`, and any
code, anywhere in a capability file. Only the names of the old project's records, such as
`CAP:<slug>`, are skipped.

## How to resolve

State the need the term stood for. If the term records a choice, put the choice in a decision
record and keep the requirement abstract. If a word is solution-specific for this project only,
add it to `solution-terms.txt`.

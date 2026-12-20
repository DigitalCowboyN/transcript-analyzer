# POL-0003 Design states no need of its own

- **Domain:** Design
- **Applies to:** Decision records
- **Mode:** Warn
- **Check:** design-needs-cite-requirements
- **Decided by:** Owner
- **Date:** 2026-12-20

## Rule

Every need belongs in intent. A decision record says what was chosen and why. A sentence in it
that says what must or shall be names the requirement, use case, or capability it comes from,
and every record satisfies at least one requirement, not only use cases or capabilities.

## Why

The owner (2026-12-20): having decisions does not mean requirements can be left out. A need
written only in a decision is lost when the decision is superseded, and nothing measures it.

## What it flags

A sentence in a decision record's sections that contains "must" or "shall" and cites no
capability, use case, or requirement; and a record whose `Satisfies` names no requirement.

## How to resolve

Add the requirement to the intent domain and cite it in the sentence. If the sentence states a
consequence rather than a need, reword it.

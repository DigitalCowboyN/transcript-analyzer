# POL-0003 Needs are stated as requirements

- **Applies to:** domain Decisions; domain Design
- **Mode:** Warn
- **Check:** needs-cite-requirements
- **Status:** Active
- **Rests on:** DEC-0006
- **Date:** 2026-12-20

## Rule

A need is stated as a requirement: in intent, or as a design requirement on an element or
interface. A decision record says what was chosen and why, and the narrative of a design
document says how the element works; a sentence in either that says what must or shall be names
the requirement it comes from.

## Why

The owner (2026-12-20): having decisions does not mean requirements can be left out. A need
written only in a decision, or only in the prose around design requirements, is lost when the
decision is superseded or the prose rewritten, and nothing verifies it.

## What it flags

A sentence in a decision record's sections, or in a design document outside its design
requirements, that contains "must" or "shall" and cites no requirement or design requirement.
Design requirements themselves are not flagged: stating needs is what they do.

## How to resolve

Add the requirement, to intent or as a design requirement, and cite it in the sentence. If the
sentence states a consequence rather than a need, reword it.

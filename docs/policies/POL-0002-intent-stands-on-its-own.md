# POL-0002 Intent stands on its own

- **Applies to:** domain Intent
- **Mode:** Warn
- **Check:** refers-only-to-intent
- **Status:** Active
- **Rests on:** DEC-0006
- **Date:** 2026-12-20

## Rule

Capabilities, use cases, and requirements refer to nothing outside intent: no design document
or design requirement, no decision, no policy. Intent states each need in its own words. Design
points up to intent, and decisions and policies say what they apply to; intent never points
back.

## Why

The owner (2026-12-20): having decisions does not mean requirements can be left out. A
requirement that leans on a decision, such as "the languages chosen as its first", says nothing
by itself and changes whenever the decision does.

## What it flags

Any identifier of a design document, design requirement, decision, or policy in a capability
file. The requirements README, which points to the decisions that answered its open questions,
is not a capability file.

## How to resolve

Replace the reference with the need itself. If a decision shaped the requirement, say so in the
decision's `Applies to`, not in the requirement.

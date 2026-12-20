# POL-0005 Design requirements trace up

- **Applies to:** domain Design
- **Mode:** Warn
- **Check:** design-traces-up
- **Status:** Active
- **Rests on:** DEC-0009
- **Date:** 2026-12-20

## Rule

Every design requirement names what it satisfies, or is marked derived with the reason. What it
satisfies is a requirement of intent, or a design requirement of an element above its own; for
an interface, of an element it connects or one above that.

## Why

Requirements flow down a decomposition level by level, and each level's requirements answer to
the level above. A design requirement that traces to nothing cannot be checked against any
need, and one that satisfies a sibling's requirement hides a dependency the decomposition does
not show.

## What it flags

A design requirement with neither `Satisfies` nor `Derived`; and one that satisfies a design
requirement belonging to an element that is not above its own (or, for an interface, not one it
connects or above one). Retired design requirements are skipped.

## How to resolve

Name the requirement it serves. If nothing above asks for it, mark it `Derived` and say why, and
check whether intent is missing a need. If it serves a sibling's requirement, trace both to the
requirement of their common parent, or record the interface between them.

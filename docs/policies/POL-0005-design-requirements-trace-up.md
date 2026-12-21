# POL-0005 Design requirements trace up

- **Applies to:** domain Design
- **Mode:** Warn
- **Check:** design-traces-up
- **Status:** Active
- **Rests on:** DEC-0010
- **Date:** 2026-12-21

## Rule

Every design requirement names what it satisfies, or is marked derived with the reason. What it
satisfies is a requirement of intent, or a design requirement of a record that covers its own.

A record covers another when it is about an element the other is about or sits inside. An
element is about itself; an interface, about the elements it joins; a data item, about its
owner; a scenario, about the elements its steps pass between; a state machine, about its
element; a deployment node, about the elements it hosts. A crosscutting concept covers the
records in its scope, and a deployment node covers the nodes inside it.

## Why

Requirements flow down a decomposition level by level, and each level's requirements answer to
the level above. A design requirement that traces to nothing cannot be checked against any
need, and one that satisfies a sibling's requirement hides a dependency the decomposition does
not show.

## What it flags

A design requirement with neither `Satisfies` nor `Derived`; and one that satisfies a design
requirement of a record that does not cover its own, such as a sibling element, an interface
its element is not on, or a crosscutting concept whose scope leaves it out. Retired design
requirements are skipped.

## How to resolve

Name the requirement it serves. If nothing above asks for it, mark it `Derived` and say why, and
check whether intent is missing a need. If it serves a sibling's requirement, trace both to the
requirement of their common parent, or record the interface between them.

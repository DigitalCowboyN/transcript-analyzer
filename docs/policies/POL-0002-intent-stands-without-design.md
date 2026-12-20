# POL-0002 Intent stands without design

- **Domain:** Intent
- **Applies to:** Capabilities, use cases, and requirements
- **Mode:** Warn
- **Check:** intent-no-design-references
- **Decided by:** Owner
- **Date:** 2026-12-20

## Rule

Capability files never refer to design records, such as decisions or design-level
requirements. Intent states each need in its own words; design points up to intent, never the
reverse.

## Why

The owner (2026-12-20): having decisions does not mean requirements can be left out. A
requirement that leans on a decision, such as "the languages chosen as its first", says nothing
by itself and changes whenever the decision does.

## What it flags

Any decision (`DEC-NNNN`), system requirement (`SR-NNN`), or component requirement
(`CR-<component>-NNN`) identifier in a capability file. The requirements README's table of the
owner's answers, which maps each answer to its records, is not a capability file.

## How to resolve

Replace the reference with the need itself, and record the link in the decision's `Satisfies`
field instead.

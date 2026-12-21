# POL-0007 Views are produced from the records

- **Applies to:** domain Design
- **Mode:** Warn
- **Check:** views-from-records
- **Status:** Active
- **Rests on:** DEC-0013
- **Date:** 2026-12-21

## Rule

A view of the design is a map that the index command writes from the records, between the map
markers. No picture of the design is drawn or pasted into a record by hand.

## Why

A drawing made by hand is a second copy of facts the records hold. It drifts when they change,
and nothing reports the drift. A map written from the records cannot disagree with them.

## What it flags

A block of diagram source (Mermaid, Graphviz, or D2) outside the map markers, and an embedded
image, in a record within scope.

## How to resolve

Record what the drawing shows: elements, interfaces, data items, steps, transitions, or nodes.
Then add a view that maps it, or a scenario or state machine that lists it. If the drawing shows
something no record kind holds, such as timing, keep the prose and drop the drawing. If the
drawing is worth its drift, narrow this policy's scope to leave that record out.

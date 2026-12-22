# DEC-0040 The log is also the news

- **Status:** Accepted
- **Date:** 2026-12-22
- **Decided by:** Owner ("The rest of the decision look good", 2026-12-22)
- **Applies to:** from EL-FOLLOW follow parts, provides, owns; from EL-NOTICE, EL-API follow parts

## Context

Viewers see changes within seconds (REQ-07.3.2), tools are told of new and corrected findings
(REQ-07.2.3), and people hear of finished work after they have left (REQ-10.1.2). Changes are made by several
processes, and any of them can stop at any moment.

## Decision

Nobody announces anything. Each change is an entry in a log (DEC-0015), and whoever wants to hear of changes reads the entries in
order, from the last one they saw.

## Alternatives considered

- **The part that makes the change calls the notifier**: direct. But a crash between the two loses the
  news, and every part has to know the notifier.
- **A record of news written along with each change**: what this decision said at first. It works if both are
  written at once. But it says the same thing twice.
- **A message broker**: made for this. But it is one more product to run, and a crash between the change and the
  message loses the news again.

## Consequences

- A change without its news, or news without its change, cannot occur.
- A notice can arrive twice after a crash, never not at all. Receivers can tell by its number.
- Someone who was away for a month can still catch up, since the log is kept.

## Revisions

- 2026-12-22: the separate record of news is gone, since the log already is one (DEC-0017).

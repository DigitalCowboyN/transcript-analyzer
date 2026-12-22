# DEC-0023 The transcript hand-off is one JSON document

- **Status:** Accepted
- **Date:** 2026-12-21
- **Decided by:** Owner ("The rest of the decision look good", 2026-12-22)
- **Applies to:** from IF-HAND follow parts, carries, used by

## Context

DEC-0003 says what the audio project hands over and leaves the format open. The same route
serves any program that submits transcripts (REQ-01.4.4).

## Decision

A hand-off is one JSON document with a format version: the text, its context, a reference to the
recording, and a list of timed passages that point into the text by position. Everything but the
text and the version is optional.

## Alternatives considered

- **A subtitle format**: widely produced. But it has no standard place for confidences,
  participants, or the recording's identity.
- **A shared database**: no format to agree. But it ties the two projects together, which
  DEC-0003 set out to avoid.

## Consequences

- The audio project has to agree before this is accepted; it has not been asked.

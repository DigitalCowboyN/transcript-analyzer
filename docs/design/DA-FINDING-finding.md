# DA-FINDING Finding

- **Kind:** Entity
- **Owner:** EL-EXT
- **Relates to:** DA-LENSDEF, DA-EVID, DA-SPKR, DA-RUN, DA-POINT
- **Meaning:** One thing drawn out of a conversation.

## Fields

| Field | Holds |
| --- | --- |
| Type | from its lens version |
| Text | what was found, in a sentence |
| Fields | those of its type, such as owner, due date, committed, fact or opinion, name forms |
| Belongs to | the speaker it is attributed to |
| Evidence | one or more |
| Rests on | the points and statements, each with the history entry it stood at, and results of other analyses |
| Second reading | supported, partly supported, or not, and what is missing |
| Confidence | from 0 to 1, and whether it is proven |
| Made by | run, method version, lens version, time; or the person who added it |
| Status | see SM-STANDING |
Status is worked out by the composer, not stored with a produced finding.

## DR-FINDING-001 Carry its provenance

A finding shall name its conversation, lens version, method version, and the time it was made.

- **Satisfies:** REQ-04.3.1
- **Acceptance:** All four can be read from any finding, in the app and in an export.

## DR-FINDING-002 Keep the words said for a date

A finding with a date worked out from a relative expression shall hold the expression as said beside it.

- **Satisfies:** REQ-03.1.3
- **Acceptance:** "This Thursday" and 2026-03-19 are both on the action item.

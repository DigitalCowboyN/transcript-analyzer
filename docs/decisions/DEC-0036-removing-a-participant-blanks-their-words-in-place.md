# DEC-0036 Removing a participant blanks their words in place

- **Status:** Proposed
- **Date:** 2026-12-21
- **Decided by:** Not yet decided
- **Applies to:** from EL-REMOVE, EL-LASTING follow parts, provides, owns; from DA-ORIG follow parts

## Context

Everything a participant said can be removed (REQ-09.3.2), while other people's words in the same
conversation, and the findings and corrections on them, stay. Everything points into the original
by position.

## Decision

The participant's words are overwritten with blanks of the same length, in the original and in every log entry that
quotes them. Every other position still holds, and every entry keeps its number. Their
names and handles become "removed participant".

## Alternatives considered

- **Cut the words out**: nothing is left. But every position after the cut moves, and every piece of
  evidence with it.
- **Hide them and keep the original**: REQ-01.1.2 stays whole. But the words are then not removed.
- **Encrypt each speaker's words with their own key, and destroy the key**: reaches backups at once. But
  the same words sit in findings, corrections, and other people's quotes, which a key does not
  reach.

## Consequences

- This changes an original, which REQ-01.1.2 does not allow. The owner has to settle which gives way
  before this is accepted (OQ-7).
- How long the participant spoke can still be seen.

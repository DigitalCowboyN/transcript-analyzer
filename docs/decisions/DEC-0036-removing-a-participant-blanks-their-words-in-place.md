# DEC-0036 Removing a participant blanks their words in place

- **Status:** Accepted
- **Date:** 2026-12-21
- **Decided by:** Owner ("The rest of the decision look good", 2026-12-22)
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

- This changes an original. REQ-01.1.2 now allows that for a removal and nothing else, which answers OQ-7.
- How long the participant spoke can still be seen.

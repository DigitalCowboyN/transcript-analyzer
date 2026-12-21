# DA-GONE Removal record

- **Kind:** Entity
- **Owner:** EL-REMOVE
- **Relates to:** DA-ACCT
- **Meaning:** That something was removed, without what it was.

## Fields

| Field | Holds |
| --- | --- |
| What | conversation, participant, project, or personal space, by identifier |
| Asked by, asked at, finished at | an account, or the retention period, and two times |
| Removed | conversations and findings by identifier, with counts |
| Places blanked | conversations and positions, when a participant was removed, so that the removal can be applied again to a restored copy |
| Already left | exports made, shared readings opened, services that processed it |

## DR-GONE-001 Hold nothing removed

A removal record shall hold no words, names, or titles from what was removed.

- **Satisfies:** REQ-09.3.1, REQ-09.3.2
- **Verification:** Test
- **Acceptance:** A search of removal records for any text or name removed finds nothing.

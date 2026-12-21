# SM-STANDING Finding status

- **Of:** EL-COMP
- **Purpose:** Show how a finding's status follows what people do with it.

## Transitions

- [*] → Produced: a run stores it
- [*] → Held: the second reading finds that its words do not support it
- [*] → Added: a person adds it, with evidence
- Held → Reviewed: a person accepts it all the same
- Held → Corrected: a person changes it so that its words support it
- Held → Rejected: a person rejects it
- Produced → Reviewed: a person accepts it as it is
- Produced → Corrected: a person changes it
- Produced → Rejected: a person rejects it
- Reviewed → Corrected: a person changes it
- Reviewed → Rejected: a person rejects it
- Corrected → Rejected: a person rejects it
- Added → Rejected: a person rejects it
- Reviewed → Produced: the review is undone
- Corrected → Produced: the correction is undone
- Rejected → Produced: the rejection is undone
- Produced → [*]: a later run does not find it
- Held → [*]: a later run does not find it

## DR-STANDING-001 Work status out from corrections

A finding's status shall be worked out from the corrections in force on it, never stored as a fact of its own.

- **Satisfies:** DR-COMP-002
- **Rationale:** A stored status and the corrections could then disagree.
- **Verification:** Test
- **Acceptance:** Undoing the only correction on a finding returns it to produced with nothing else changed.

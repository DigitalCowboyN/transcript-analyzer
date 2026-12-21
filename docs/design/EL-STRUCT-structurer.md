# EL-STRUCT Structurer

- **Level:** Component
- **Parent:** EL-PIPE
- **Responsibility:** Divide a conversation into ordered turns and topics, as layers that point into the text.

## DR-STRUCT-001 Never touch the text

The structurer shall express turns, joined statements, and topics as positions in the original, and never as changed copies of it.

- **Satisfies:** REQ-02.3.2, REQ-02.2.1
- **Verification:** Test
- **Acceptance:** Removing every layer leaves the original and its fingerprint unchanged.

## DR-STRUCT-002 Rejoin interrupted statements

The structurer shall link the parts of a statement split by an interruption, leaving each part where it was said.

- **Satisfies:** REQ-02.2.2
- **Verification:** Test
- **Acceptance:** In a sample with marked interruptions, linked parts read as one statement and the turns keep their order.

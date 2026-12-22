# DA-STMT Statement

- **Kind:** Entity
- **Owner:** EL-SPLIT
- **Relates to:** DA-TRN, DA-PLACE
- **Meaning:** The smallest stretch of a turn that does something in the conversation.

## Fields

| Field | Holds |
| --- | --- |
| Number | its own for good; a letter is added when it is split |
| Turn | the one it belongs to |
| Place | where its words are |
| Came from | the statements it was split from or joined of |

## DR-STMT-001 Lead to its words

A statement shall hold the exact place of its words in the original.

- **Satisfies:** REQ-02.4.1
- **Acceptance:** For every statement, the original cut at its place equals its words.

## DR-STMT-002 Know its place in the sequence

A statement shall hold its speaker, its number among those of the conversation, and the time the transcript gives for it, or that it gives none.

- **Satisfies:** REQ-02.4.9
- **Acceptance:** For the reference conversations, each statement taken alone says who, which of how many, and when or that nobody knows.

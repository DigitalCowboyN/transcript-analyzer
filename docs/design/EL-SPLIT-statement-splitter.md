# EL-SPLIT Statement splitter

- **Level:** Unit
- **Parent:** EL-STRUCT
- **Responsibility:** Cut each turn into statements that together cover all of it, and number them.

## Rules

- A statement ends where a sentence does, by the writing conventions of its language, and at the end of its turn.
- A sentence is cut further only by a person, or when the context reader says that it does two things to two different statements.
- Numbers run through the whole conversation. A number once given is never given to other words: a statement that is split keeps its number and
  adds a letter to each part, and one made by joining keeps the first.

## DR-SPLIT-001 Leave no word out

The statement splitter shall cut every turn into statements that are in order, do not overlap, and leave out no spoken word.

- **Satisfies:** REQ-02.4.1
- **Acceptance:** For each reference conversation, and for generated texts, the statements joined in order reproduce every word of the turns.

## DR-SPLIT-002 Keep numbers for good

The statement splitter shall give each statement a number that never comes to mean other words.

- **Satisfies:** REQ-05.5.4
- **Rationale:** Artifacts, corrections, and people name statements by number.
- **Acceptance:** After any mixture of splits, joins, and new analyses, every number ever given still leads to the words it was given to.

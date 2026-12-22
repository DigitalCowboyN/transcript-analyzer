# EL-GOLD Reference set

- **Level:** Component
- **Parent:** EL-EVAL
- **Technology:** JSON
- **Responsibility:** Hold the conversations and hand-checked answers that methods are measured against.

## In two parts

The public part is in this repository and holds only conversations written for it. A private part
is kept with the running system and holds real conversations promoted from it. Both have the same
shape and are scored the same way.

## DR-GOLD-001 Cover every state and type

The reference set shall hold answers for every labeling state and every finding type of the standard lenses.

- **Satisfies:** REQ-08.1.1
- **Acceptance:** The reference checker's coverage table has no empty cell.

## DR-GOLD-002 Record why an answer changed

The reference set shall keep with each changed answer the reason, stated against the conversation.

- **Satisfies:** REQ-08.1.5
- **Acceptance:** Every change to an answer in the history carries a reason that quotes the conversation.

## DR-GOLD-003 Keep real conversations out of the public part

The reference set shall hold real conversations only in its private part.

- **Satisfies:** REQ-09.1.1, REQ-09.5.2, REQ-08.1.10
- **Rationale:** The repository is public, and what is published cannot be taken back.
- **Acceptance:** Every conversation in the public part is listed in the manifest as written for it.

## DR-GOLD-004 Hold long conversations

The reference set shall hold at least three conversations of two hours to a full day, each written as one.

- **Satisfies:** REQ-08.1.8
- **Rationale:** The five present ones run from six to twenty minutes of talk, so no length problem could show in them.
- **Acceptance:** Each long conversation has a decision reversed hours later, an owner named long after the action, a decision said twice in different words, a statement that crosses a likely cut, and a reference back to something said much earlier.

## DR-GOLD-005 Hold answers for the rest

The reference set shall hold marked statements, marked maps, topics, links between conversations, wordings, a series of conversations, artifacts, and questions across teams, with the answers that people gave.

- **Satisfies:** REQ-08.1.1, REQ-08.1.9, REQ-13.4.4, REQ-17.5.5
- **Acceptance:** Each standard analysis has at least one conversation or series with answers.

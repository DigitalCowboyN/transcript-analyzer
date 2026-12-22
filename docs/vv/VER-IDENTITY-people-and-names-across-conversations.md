# VER-IDENTITY People and names across conversations

- **Verifies:** DR-IDENT-001, DR-IDENT-002, DR-IDENT-003, DR-IDENT-004, DR-IDENT-005, DR-MATCHES-001
- **Method:** Test
- **Level:** Component integration test
- **Relies on:** REF-ANSWERS
- **Purpose:** Show the same person recognized, and different people never merged without a word from someone.

## Procedure

Link identities over the reference project, whose people recur and two of whom share a first name. Decide each match both ways, undo it, and add a conversation after each.

## Pass when

The known recurring people are linked, the two who only look alike stay apart until a person joins them, and no later conversation crosses a decision.

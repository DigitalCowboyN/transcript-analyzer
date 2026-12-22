# VER-INTAKE Conversations are taken in whole

- **Verifies:** DR-INTAKE-001, DR-INTAKE-002, DR-INTAKE-003, DR-INTAKE-004, DR-INTAKE-005, DR-INTAKE-006, DR-INTAKE-007, DR-INTAKE-008, DR-INTAKE-012, DR-INTAKE-013, DR-CONV-001, DR-ORIG-001
- **Method:** Test
- **Level:** Component integration test
- **Relies on:** REF-ANSWERS, REF-FAULTS
- **Purpose:** Show that what arrives is kept exactly, understood as far as it can be, and never half taken.

## Procedure

Submit every reference conversation by hand and by program, one of them twice, and every damaged file. Fail right after storing, and again right after replying. Discard produced results afterward and read the facts kept with each conversation.

## Pass when

Each good file is kept exactly and read as known, the repeat gives the first conversation, each bad file is refused for its true reason, no failure loses or half-stores anything, and the facts kept with a conversation survive.

# VER-PAST A statement keeps its past

- **Verifies:** DR-CTX-001, DR-CORR-010, DR-CORR-011, DR-CORR-012, DR-STEPS-009
- **Method:** Test
- **Level:** Component integration test
- **Relies on:** REF-ANSWERS, REF-REPLIES
- **Purpose:** Show that every change to a statement's context can be seen and undone, whoever made it.

## Procedure

Analyze a conversation, correct single parts of twenty statements, analyze it again with two other methods, split and join corrected statements, and undo at random.

## Pass when

Each part of each context shows who or what made it and everything before, no correction is lost, a method that finds nothing new adds no entry, and the state at every past time can be shown.

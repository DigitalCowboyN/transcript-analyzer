# VER-TURN Turns cover the text

- **Verifies:** DR-TURN-001, DR-TURN-002
- **Method:** Test
- **Level:** Unit test
- **Relies on:** REF-ANSWERS
- **Purpose:** Show that splitting a conversation loses and moves nothing.

## Procedure

Split each reference conversation and a thousand generated texts of random labels and line breaks, then join the turns in order and cut the original at each turn's positions.

## Pass when

Every word comes back once and in order, and every cut equals its turn.

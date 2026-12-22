# VER-PLAN Long conversations are divided safely

- **Verifies:** DR-PLAN-001, DR-PLAN-002, DR-PLAN-003, DR-PLAN-004
- **Method:** Test
- **Level:** Component integration test
- **Relies on:** REF-LONG
- **Purpose:** Show that dividing a conversation never cuts a turn or a statement.

## Procedure

Plan the reading of a hundred generated conversations around the reading length, and of the long ones. Read the parts, their margins, and the frame each reader gets.

## Pass when

A conversation is divided only past the reading length, every turn is in one part, each planted statement that crosses a cut is whole in some part with its margins, and every reader gets the same frame.

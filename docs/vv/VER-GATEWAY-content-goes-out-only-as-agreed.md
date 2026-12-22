# VER-GATEWAY Content goes out only as agreed

- **Verifies:** DR-GATE-001, DR-GATE-002, DR-GATE-003, DR-GATE-004, DR-GATE-005, DR-GATE-006, DR-GATE-007, DR-GATE-008, DR-GATE-009, DR-OUTSIDE-001, DR-REACH-001, DR-SYS-006
- **Method:** Test
- **Level:** Component integration test
- **Relies on:** REF-ANSWERS, REF-REPLIES, REF-FAULTS
- **Purpose:** Show the one door to outside services letting through only what was approved and permitted.

## Procedure

Capture network traffic during reference runs with the service approved, taken off the list, and cut off, and with a conversation that forbids sending. Send each bad reply back. Run a conversation with planted instructions, three lenses at once, and a lens over a project.

## Pass when

The capture matches the owner's list and holds nothing that was not approved, every refusal and bad reply has its own reason, planted instructions change nothing, a fallback is a scored method and is named, and repeated and unhurried work take the cheaper way.

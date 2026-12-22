# VER-HANDOFF The audio project's hand-off

- **Verifies:** DR-INTAKE-009, DR-INTAKE-010, DR-INTAKE-011, DR-HAND-001, DR-HAND-002, DR-HAND-003, DR-HANDDOC-001, DR-SPEAK-006
- **Method:** Test
- **Level:** Component integration test
- **Relies on:** REF-FAULTS
- **Purpose:** Show that what the transcriber knew arrives, and that its mistakes are not believed.

## Procedure

Submit a full hand-off document, one with only the text, one three times over, one with an unknown version, and one with times out of order and an empty turn. Read back each value at its place.

## Pass when

Every value is at its place, the three give one conversation, the unknown version is refused with the list of known ones, and each contradiction is reported and not used.

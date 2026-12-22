# VER-COPIES What is read is what stands

- **Verifies:** DR-COPIES-001, DR-COPIES-002, DR-COPIES-003, DR-COPIES-005, DR-COPIES-006, DR-AIFIRST-001, DR-COMP-006
- **Method:** Test
- **Level:** Component integration test
- **Relies on:** REF-ANSWERS, REF-SCALE
- **Purpose:** Show that the enriched copies are always right, and can always be made again.

## Procedure

Change things at random while copies are read, stop the store between an entry and its copy, delete all copies, and write every record out as lines and read them back.

## Pass when

No copy read is behind the change that was confirmed before it, every overview leads to everything below it, and all copies come back equal.

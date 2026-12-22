# VER-PRIVATE Content stays out of every side channel

- **Verifies:** DR-PRIVACY-001, DR-PRIVACY-002, DR-PRIVACY-003
- **Method:** Test
- **Level:** System test
- **Relies on:** REF-ANSWERS
- **Purpose:** Show that conversations are only where they are meant to be.

## Procedure

After the full test suite, search every log, message, measurement, and error for text and names from the reference conversations, and for secrets. Capture the network during a reference run.

## Pass when

Nothing is found, and nothing readable crosses the network.

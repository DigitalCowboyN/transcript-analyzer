# VER-NEWS News arrives once and says little

- **Verifies:** DR-NOTICE-001, DR-NOTICE-002, DR-NOTICE-003, DR-NOTICE-004, DR-NOTICE-005, DR-OUTBOX-001, DR-OUTBOX-002, DR-HOOK-001
- **Method:** Test
- **Level:** Component integration test
- **Relies on:** REF-ANSWERS
- **Purpose:** Show that people and tools hear of a change, and that the message itself gives nothing away.

## Procedure

Finish and fail runs while the person is signed out and while a test tool is up, down for five minutes, and down for good. Stop the notifier while ten runs finish. Crash around every change. Alter a notice.

## Pass when

Each event is told once and none is missing, what could not be delivered is listed, no change is without its entry, no message holds conversation text, and the altered notice is rejected.

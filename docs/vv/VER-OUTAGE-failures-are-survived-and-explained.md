# VER-OUTAGE Failures are survived and explained

- **Verifies:** DR-SYS-010, DR-PROD-002, DR-OPS-001, DR-FAILURE-001
- **Method:** Test
- **Level:** System test
- **Relies on:** REF-ANSWERS, REF-REPLIES, ND-PROD
- **Purpose:** Show that when something fails, work waits and the owner knows why.

## Procedure

During a reference run, cut off each outside service in turn and restart each machine. Produce every failure in the published list.

## Pass when

Nothing accepted or completed is missing, every run finishes, and the app names each failure's subject, reason, and next step without anyone opening a log.

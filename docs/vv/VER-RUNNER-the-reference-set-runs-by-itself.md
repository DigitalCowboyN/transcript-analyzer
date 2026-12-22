# VER-RUNNER The reference set runs by itself

- **Verifies:** DR-RUNNER-001, DR-RUNNER-002, DR-RUNNER-003, DR-RUNNER-004, DR-RUNNER-005, DR-EVAL-002, DR-REFRUN-001, DR-AIT-001
- **Method:** Test
- **Level:** Component integration test
- **Relies on:** REF-ANSWERS, REF-LONG, REF-FAULTS, ND-EVALRT
- **Purpose:** Show that quality can be measured on a schedule, with nobody there.

## Procedure

Start a run from a schedule with each kind of access, repeat it five times, and run the stand-in method that stops reading at a known length, with a joiner made to drop reversals. Ask for the same unscored method on a real project, and under testing access for a real conversation.

## Pass when

Every run ends with a scorecard that names its access and an exit status, the five make fresh requests, the reading length found is the planted one, each dropped reversal is listed, and both forbidden requests are refused.

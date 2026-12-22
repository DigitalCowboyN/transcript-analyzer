# VER-RUNS Work goes on where it stopped

- **Verifies:** DR-STEPS-001, DR-STEPS-002, DR-STEPS-003, DR-STEPS-004, DR-STEPS-005, DR-STEPS-006, DR-STEPS-007, DR-STEPS-008, DR-RUNS-001, DR-RUNS-002, DR-QUEUE-001, DR-QUEUE-002, DR-WORKRT-001, DR-FAILURE-002
- **Method:** Test
- **Level:** Component integration test
- **Relies on:** REF-ANSWERS, REF-REPLIES
- **Purpose:** Show that no analysis is lost, repeated, or silently incomplete.

## Procedure

Stop the worker during each step in turn and start it again. Submit while it is stopped. Ask for a lens twice, run three at once and let one fail, cut the outside service off for a short and a long time, run two workers, stop the store while they work, and resume a run whose conversation is being removed. Then leave the system alone for a day.

## Pass when

Each run finishes with no finished step done again, its record lists every state in order, each failure shows its step and reason, the missing findings are named, the run being removed is refused, and nothing is analyzed that no one asked for.

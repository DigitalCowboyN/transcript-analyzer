# SM-RUNS Run

- **Of:** EL-STEPS
- **Purpose:** Show what a run goes through, and where a person can step in.

## Transitions

- [*] → Waiting: asked for by a person, a default, or a program
- [*] → Held: its estimate would pass the spending limit
- Held → Waiting: the limit is raised
- Waiting → Running: a worker takes it
- Running → Waiting: a short failure, to be tried again
- Running → Finished: its last step is stored
- Running → Failed: a lasting failure, or no tries left
- Running → Stopped: a person or a removal stops it
- Waiting → Stopped: a person or a removal stops it
- Held → Stopped: a person gives it up
- Failed → Waiting: a person resumes it
- Stopped → Waiting: a person resumes it
- Finished → [*]

## DR-RUNS-001 Record every change of state

A run shall record each change of state with its time and reason.

- **Satisfies:** DR-STEPS-004
- **Verification:** Test
- **Acceptance:** The record of a run that waited, failed, and was resumed lists every state in order.

## DR-RUNS-002 Not run what is being removed

A run stopped by a removal shall never be resumed.

- **Satisfies:** DR-SYS-012
- **Verification:** Test
- **Acceptance:** Resuming one is refused with that reason.

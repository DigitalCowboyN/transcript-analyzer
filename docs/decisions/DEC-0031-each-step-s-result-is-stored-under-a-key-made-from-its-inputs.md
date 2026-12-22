# DEC-0031 Each step's result is stored under a key made from its inputs

- **Status:** Accepted
- **Date:** 2026-12-21
- **Decided by:** Owner ("The rest of the decision look good", 2026-12-22)
- **Applies to:** from EL-STEPS, EL-PRODUCED follow parts, provides

## Context

Interrupted analysis resumes without repeating what was done (REQ-10.2.2), any analysis can be
run again from its record (REQ-10.5.2), and requests to the outside service cost money.

## Decision

Each step's result is a file named by a key made from everything that decided it. Before a step runs, its
key is looked up. If a result is there, it is used. A file is never written twice.

## Alternatives considered

- **Mark steps as done in the run**: enough to resume one run. But a second run on the same
  inputs would do everything again.
- **A workflow product**: handles retries and resuming for any process. But it is one more thing to run,
  for a pipeline this short.

## Consequences

- Resuming, repeating, and avoiding waste are the same mechanism.
- Changing one lens repeats only that lens. Correcting a speaker repeats only the steps that read
  speakers.
- Anything that affects a result and is left out of the key gives a wrong reuse, so the list of what goes in
  is reviewed whenever a step changes.

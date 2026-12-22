# EL-STEPS Job runner

- **Level:** Component
- **Parent:** EL-OPS
- **Uses:** IF-ARTS, IF-BUDGET, IF-CURRENT, IF-FIND, IF-JOBQ, IF-KEYED, IF-LENSES, IF-METHODS, IF-STEP, IF-STUDIES, IF-USECHK
- **Responsibility:** Carry each analysis, whatever it looks at, through its steps, once each, and say how far it is.

## DR-STEPS-001 Resume where it stopped

The job runner shall continue an interrupted run from its first unfinished step.

- **Satisfies:** REQ-10.2.2
- **Acceptance:** Stopping the worker during each step in turn, then starting it, finishes the run and repeats no finished step.

## DR-STEPS-002 Skip what is already made

The job runner shall use an existing result in place of running a step whose recipe has not changed.

- **Satisfies:** REQ-10.2.2
- **Acceptance:** Asking for the same lens twice makes no second request to the outside service.

## DR-STEPS-003 Report progress

The job runner shall report each run's stage and share of steps done as they change.

- **Satisfies:** REQ-10.1.1, DR-OPS-001
- **Acceptance:** During a reference run, progress is seen to advance until it completes.

## DR-STEPS-004 Say why it stopped

The job runner shall record, for each run that stops, the step and a reason a person can act on.

- **Satisfies:** REQ-10.2.1, DR-OPS-001
- **Acceptance:** For each failure planted in a reference run, step and reason show in the app.

## DR-STEPS-005 Record what went in

The job runner shall record for every run its input version, lens version, method version, and settings.

- **Satisfies:** REQ-10.5.2
- **Acceptance:** Any finding's run can be started again from its record alone.

## DR-STEPS-006 Run lenses side by side

The job runner shall run the lenses of a conversation at the same time, up to a set limit.

- **Satisfies:** REQ-10.1.3
- **Acceptance:** Three lenses on one conversation take little longer than the slowest alone.

## DR-STEPS-007 Tell short trouble from lasting trouble

The job runner shall repeat a step after a short failure, waiting longer each time, and stop at once on a lasting one.

- **Satisfies:** REQ-10.3.1
- **Rationale:** Repeating a request that can never succeed costs money and hides the cause.
- **Acceptance:** A short outage passes unseen by the researcher; a refused credential stops the run at its first occurrence.

## DR-STEPS-008 Run what was asked for

The job runner shall apply a lens only where a log holds the request for it, by a person, a program, or the defaults of a conversation's kind.

- **Satisfies:** DR-SYS-011
- **Acceptance:** With no request in any log, a day passes with no call to an outside service.

## DR-STEPS-009 Write down what a method changed

The job runner shall add an entry to the conversation's log for each statement whose context a new reading changed, and none for the others.

- **Satisfies:** REQ-05.5.1
- **Acceptance:** A second method that reads ten of the reference statements differently leaves ten entries, each with what stood before and the method version.

## DR-STEPS-010 Run it when it is wanted

The job runner shall run an analysis when someone asks, when something it looks at arrives or changes, or at set times, as the person who set it up chose.

- **Satisfies:** REQ-13.4.3, REQ-13.4.5
- **Acceptance:** One analysis is run in each of the three ways, and over every conversation that was there before it.

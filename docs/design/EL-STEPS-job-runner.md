# EL-STEPS Job runner

- **Level:** Component
- **Parent:** EL-OPS
- **Uses:** IF-ARTS, IF-BUDGET, IF-CURRENT, IF-FIND, IF-JOBQ, IF-KEYED, IF-LENSES, IF-METHODS, IF-STEP, IF-STUDIES, IF-USECHK
- **Responsibility:** Carry each analysis, whatever it looks at, from a first pass through its steps, once each, and say how far it is.

## How an analysis begins

Every analysis begins with the maps of the conversations it looks at (DEC-0053). A map is made once, by the first analysis or when someone asks for it, and later analyses only add questions about kinds of
content that no map has yet. A single conversation is then read for whatever was asked. Of many, those likely to hold something are read first, and those that hardly do are passed
over, if that was measured to lose little.

## How past conversations are looked through

An analysis that is asked to look through past conversations gets a look-through (DA-SWEEP): the list is fixed at the start, and each conversation on it becomes a run of its own (DEC-0054). What was worked out
about a conversation when it arrived, such as its speakers, what its statements mean, and its map, is used as it stands. Only what the new analysis asks for is new work.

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

- **Satisfies:** REQ-13.4.3, REQ-13.5.3
- **Acceptance:** One analysis is run in each of the three ways, and over every conversation that was there before it.

## DR-STEPS-011 Begin with a first pass

The job runner shall have the maps of all conversations an analysis looks at made or completed for the kinds of content it needs, before any of them is read for it, and then go through them from the likeliest down.

- **Satisfies:** REQ-17.3.1
- **Acceptance:** An analysis of promises over the reference project reads the team meeting first; stopped halfway, what it has not reached is what was least likely.

## DR-STEPS-012 Name what was passed over

The job runner shall record with a run every part, and with a look-through every conversation, that it passed over, with the share it was given, and read any of them when asked.

- **Satisfies:** REQ-17.3.3
- **Acceptance:** Read and passed over together make up everything the run looked at, and one request has a conversation that was passed over read like the rest.

## DR-STEPS-013 Read a sample of the rest

The job runner shall have a share of what was passed over read closely, chosen by chance, and report from it how much was probably missed, by kind of content and method version, over all runs so far.

- **Satisfies:** REQ-17.3.5
- **Rationale:** A single run passes over too little to tell. It takes 59 readings that find nothing to say with 95 percent certainty that fewer than one in twenty hold something.
- **Acceptance:** With ten findings planted where the maps give little chance, the range reported includes ten.

## DR-STEPS-014 Pass over only what was measured

The job runner shall pass something over only for kinds of content whose loss to the first pass was measured to stay below the target, and otherwise read everything, in the order of the maps.

- **Satisfies:** REQ-17.3.4
- **Rationale:** What a lens finds outside the places of the map, in conversations it reads whole, gives this measure without further reading. For that, the lens is not told what the map says.
- **Acceptance:** For a kind with no measurement, a run passes over nothing and says why.

## DR-STEPS-015 Fix the list at the start

The job runner shall fix the list of a look-through at the project's last entry when it starts, and give conversations accepted after that entry to the same analysis only when it was asked to cover coming ones.

- **Satisfies:** REQ-13.5.1, REQ-13.5.3
- **Acceptance:** With conversations arriving at every moment of a look-through, each is looked through once when coming ones are covered, and none of them when they are not.

## DR-STEPS-016 Widen without repeating

The job runner shall add to a look-through only conversations that the same version of the analysis has not looked through as they now stand.

- **Satisfies:** REQ-13.5.4
- **Acceptance:** Widened from five conversations to forty, it makes requests for 35. One of the five that was corrected since is looked through again, and named.

## DR-STEPS-017 Know where each analysis has looked

The job runner shall tell for any analysis, version, and conversation whether it was looked through, passed over, left out, failed, or never asked for, working it out from the logs and the stored results.

- **Satisfies:** REQ-13.5.5, REQ-13.5.6
- **Acceptance:** On the generated project, the five groups equal those worked out from the logs by another program, and together they make up all of it.

## DR-STEPS-018 Give each when it is done

The job runner shall make the results of each conversation readable once its run is finished, and stop a look-through between two runs when asked.

- **Satisfies:** REQ-13.5.7
- **Acceptance:** Stopped after a third, that third reads like any other result, and nothing is sent out afterward.

## DR-STEPS-019 Compare with the version before

The job runner shall look again, when asked, through conversations done with an earlier version of an analysis, and give for each which results came, went, and changed.

- **Satisfies:** REQ-13.5.10
- **Acceptance:** After one definition is changed, the differences for ten conversations equal those a person marked, and corrections made to the earlier results still stand.

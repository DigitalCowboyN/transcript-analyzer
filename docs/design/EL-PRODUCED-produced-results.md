# EL-PRODUCED Produced results

- **Level:** Component
- **Parent:** EL-STORE
- **Responsibility:** Hold what the analysis made, each result under its recipe key.

## DR-PRODUCED-001 Be safe to empty

The produced results part shall hold nothing that cannot be made again from lasting records.

- **Satisfies:** REQ-10.5.1
- **Verification:** Test
- **Acceptance:** Emptying it and running the analysis again completes, with no lasting record touched.

## DR-PRODUCED-002 Store a step whole or not at all

The produced results part shall make a step's results visible only when all of them are stored.

- **Satisfies:** REQ-10.2.2
- **Verification:** Test
- **Acceptance:** Stopping the worker mid-write leaves no partial result, and the step runs again.

## DR-PRODUCED-003 Keep results people have seen

The produced results part shall keep a replaced result set for as long as a correction, shared reading, or kept export refers to its time, or until the owner discards it.

- **Satisfies:** REQ-05.4.3
- **Verification:** Test
- **Acceptance:** After two re-analyses, the analysis as first corrected can still be shown.

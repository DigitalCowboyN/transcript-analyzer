# ND-EVALRT Evaluation run

- **Kind:** Runtime
- **Parent:** ND-HOST
- **Hosts:** EL-EVAL
- **Technology:** Python (DEC-0018, proposed)
- **Responsibility:** Score methods on the private part of the reference set, when the owner asks.

## DR-EVALRT-001 Keep the private part here

The private part of the reference set shall be read only from an evaluation run inside production.

- **Satisfies:** REQ-09.1.1, REQ-09.5.2
- **Rationale:** It holds real conversations, and the code host runs anything a contributor changes.
- **Verification:** Inspection
- **Acceptance:** No test environment or code host has a path or credential to it.

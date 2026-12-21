# ND-WORKRT Worker process

- **Kind:** Runtime
- **Parent:** ND-HOST
- **Hosts:** EL-SVC, EL-LANG
- **Technology:** Python (DEC-0018, proposed)
- **Responsibility:** Do analysis, removals, and scheduled work. There can be several.

## DR-WORKRT-001 Add workers without a change

A worker process shall be startable alongside others with no change to any of them.

- **Satisfies:** DR-SVC-002
- **Verification:** Test
- **Acceptance:** Two workers finish the reference set with every step done once.

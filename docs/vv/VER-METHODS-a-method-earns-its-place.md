# VER-METHODS A method earns its place

- **Verifies:** DR-COMPARE-001, DR-COMPARE-002, DR-COMPARE-003, DR-METHOD-001, DR-METHOD-002, DR-METHOD-003, DR-METHOD-004, DR-METHOD-005, DR-MLIFE-001, DR-SYS-007
- **Method:** Test
- **Level:** Component integration test
- **Relies on:** REF-ANSWERS, REF-FAULTS
- **Purpose:** Show that a method comes into use on its scores and that a worse one is noticed.

## Procedure

Register a method with no score, one with a good score, one weakened on purpose, and one whose scores fall at a known length. Try to select each. Compare identical runs and runs one finding apart. Change a reference answer while a method is in use, and make a known set of corrections.

## Pass when

The unscored and the weakened are refused with reasons, the comparison shows exactly the planted difference with quality, cost, and time, the known length is given, analysis goes on after the answer changes with the method due for scoring, and the correction rates equal those made.

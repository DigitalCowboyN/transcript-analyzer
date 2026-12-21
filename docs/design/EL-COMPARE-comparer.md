# EL-COMPARE Comparer

- **Level:** Component
- **Parent:** EL-EVAL
- **Responsibility:** Set scorecards side by side: method against method, new against current, run against run.

## DR-COMPARE-001 Compare quality, cost, and time

The comparer shall report quality, cost, and time for two or more methods, by finding type.

- **Satisfies:** REQ-08.2.1
- **Verification:** Test
- **Acceptance:** Two scorecards give one table with all three for each type.

## DR-COMPARE-002 Flag a regression

The comparer shall flag any score lower than the current method's by more than the tolerance.

- **Satisfies:** REQ-08.2.3
- **Verification:** Test
- **Acceptance:** A method weakened on purpose is flagged, with the types that fell.

## DR-COMPARE-003 Report agreement between runs

The comparer shall report for repeated runs how much the findings agree, by finding type.

- **Satisfies:** REQ-08.1.7
- **Verification:** Test
- **Acceptance:** Identical runs agree fully, and runs that differ by one planted finding show exactly that.

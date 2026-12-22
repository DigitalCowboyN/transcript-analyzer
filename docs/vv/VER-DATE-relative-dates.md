# VER-DATE Relative dates

- **Verifies:** DR-DATE-001, DR-DATE-002
- **Method:** Test
- **Level:** Unit test
- **Relies on:** REF-ANSWERS
- **Purpose:** Show relative dates resolved only when they can be.

## Procedure

Resolve each date expression of the reference conversations against its conversation's date, then the same expressions with no date, and vague ones.

## Pass when

Each resolvable expression gives the hand-checked date, and every other comes back without one.

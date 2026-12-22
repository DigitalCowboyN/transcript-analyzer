# VER-ANCHOR Corrections find their finding again

- **Verifies:** DR-ANCHOR-001, DR-ANCHOR-002
- **Method:** Test
- **Level:** Unit test
- **Relies on:** REF-ANSWERS
- **Purpose:** Show the matching that keeps a person's work when a method changes.

## Procedure

Correct findings made by one method, then match the corrections against the findings of another, against results with the corrected finding taken out, and against two equal candidates.

## Pass when

Every correction whose words are in both results is applied, a missing one comes back unmatched, and a doubtful one comes back as unclear.

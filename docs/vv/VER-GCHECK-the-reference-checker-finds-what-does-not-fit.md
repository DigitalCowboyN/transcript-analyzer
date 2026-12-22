# VER-GCHECK The reference checker finds what does not fit

- **Verifies:** DR-GCHECK-001, DR-GCHECK-002, DR-GOLD-001, DR-PROMOTE-001, DR-PROMOTE-002
- **Method:** Test
- **Level:** Component integration test
- **Relies on:** REF-ANSWERS, REF-FAULTS
- **Purpose:** Show that a wrong reference answer cannot sit unnoticed.

## Procedure

Check the reference set as it stands. Then change one word of one quote, take out the only file that covers a type, and promote four conversations: one permitted and reviewed, one that forbids the use, one with an unreviewed finding, and one whose corrected quote no longer fits.

## Pass when

The set passes with no empty cell in its coverage table, each change is named at its place, and only the first conversation is promoted.

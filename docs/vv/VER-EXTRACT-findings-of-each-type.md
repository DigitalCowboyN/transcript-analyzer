# VER-EXTRACT Findings of each type

- **Verifies:** DR-EXT-001, DR-EXT-003, DR-EXT-004, DR-EXT-005, DR-EXT-006, DR-EXT-007, DR-EXT-008, DR-EXT-009, DR-EXT-010, DR-EXT-011, DR-NAMES-001, DR-NAMES-002, DR-LENS-004, DR-LENS-005, DR-LENS-006, DR-LENS-007, DR-EXT-013
- **Method:** Test
- **Level:** Component integration test
- **Relies on:** REF-ANSWERS, REF-LONG
- **Purpose:** Show that the findings people rely on are found, for the right person, in the words said.

## Procedure

Apply every standard lens to every reference conversation with the method in use, five times, and score each run. Count the requests made, and read the request made for a conversation with an excluded passage. Correct one repeated mistake five times, and analyze the next conversation with a method version that uses corrections and with one that does not.

## Pass when

Recall and precision meet the target for every type with reference answers (OQ-4), each named decision, action item, and quotable line of the reference answers is found, no finding belongs to an interviewer who only restated it, there is one request for each lens, and no excluded word is sent. The mistake is rarer with the corrections, its findings name them, and without them none was sent.

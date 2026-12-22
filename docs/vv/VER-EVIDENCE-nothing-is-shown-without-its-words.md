# VER-EVIDENCE Nothing is shown without its words

- **Verifies:** DR-GROUND-001, DR-GROUND-002, DR-GROUND-003, DR-GROUND-004, DR-PLACE-001, DR-EVID-001, DR-SYS-003
- **Method:** Test
- **Level:** Component integration test
- **Relies on:** REF-ANSWERS, REF-REPLIES, REF-FAULTS
- **Purpose:** Show the promise the whole system rests on: every item leads to exact words.

## Procedure

Run the reference set and compare all evidence with the originals. Plant invented quotes among the candidates, and add a finding by hand with one. Correct a passage that evidence rests on.

## Pass when

Every piece equals the original at its place and is within the length limit, no invented quote becomes a finding by either way, the count names them, and corrected and original words are both given.

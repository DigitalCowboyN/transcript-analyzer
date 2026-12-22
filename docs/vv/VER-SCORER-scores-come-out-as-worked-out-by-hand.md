# VER-SCORER Scores come out as worked out by hand

- **Verifies:** DR-SCORER-001, DR-SCORER-002, DR-SCORER-003, DR-CARDS-001, DR-PREDS-001
- **Method:** Test
- **Level:** Component integration test
- **Relies on:** REF-ANSWERS, REF-LONG, REF-FAULTS
- **Purpose:** Show that a score can be believed before any method is judged by it.

## Procedure

Score the predictions whose right scores were worked out by hand, a hand-written file, one with a conversation missing, and one that misses the seventh tenth of every long conversation. Change one reference answer and look at earlier scorecards.

## Pass when

Every number equals the hand-worked one, the missing conversation shows as not scored, the gap shows in its tenth and nowhere else, and the earlier scorecards are out of date.

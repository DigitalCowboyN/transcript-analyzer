# VER-STATEMENT Statements cover the turns

- **Verifies:** DR-SPLIT-001, DR-SPLIT-002, DR-STMT-001, DR-STMT-002
- **Method:** Test
- **Level:** Unit test
- **Relies on:** REF-ANSWERS
- **Purpose:** Show that no word is lost between statements, and no number comes to mean other words.

## Procedure

Split every reference conversation and ten thousand generated texts. Then split, join, and analyze again at random, a thousand times.

## Pass when

The statements always join to every word, each place cuts its own words, and every number ever given leads to the words it was given to, and each statement says who, which of how many, and when or that nobody knows.

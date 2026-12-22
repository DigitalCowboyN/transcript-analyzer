# VER-JUDGES The better judge is found for each kind of question

- **Verifies:** DR-JUDGE-001, DR-JUDGE-002, DR-JUDGE-003, DR-JUDGE-004, DR-RUNNER-007, DR-SCORER-005, DR-SCORER-006
- **Method:** Test
- **Level:** Component integration test
- **Relies on:** REF-MEETINGS, REF-SHORT
- **Purpose:** Show that ways of judging can be told apart, and that a share means what it says.

## Procedure

Put the marked questions to four made-up judges: one right in a known share of cases and sure in the same measure, one as often right and always sure, one that takes listening for agreement, and one that never says it cannot tell. Then put them to a language model, a decision model, and a person, and the first two through real meetings that other people have marked. Have one check another whose answers were spoiled in one case of ten.

## Pass when

The report puts the first ahead of the other three and says why, the three real ones answer the same questions in the same shape, each result stands beside how often people agree, and the share of spoiled answers that was caught is reported.

# VER-FORM The better form is found

- **Verifies:** DR-RUNNER-006, DR-GOLD-005, DR-SCORER-004
- **Method:** Test
- **Level:** Item test
- **Relies on:** REF-ANSWERS, REF-SHORT
- **Purpose:** Show that two forms of the enriched copy can be told apart by results.

## Procedure

Give one method the same tasks in the present form, in JSON, and in the present form with a tenth of the context taken out.

## Pass when

The third scores worse than the first, the scorecard shows results and cost for each, and the answers used cover context, artifacts, and questions.

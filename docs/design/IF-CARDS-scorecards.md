# IF-CARDS Scorecards

- **Kind:** Data
- **Provided by:** EL-SCORER
- **Used by:** EL-COMPARE
- **Carries:** DA-CARD
- **Technology:** JSON files
- **Responsibility:** Carry a method's scores to where methods are compared.

## Definition

Method version, reference set version, access used, date, number of runs, and the scores by
conversation and finding type, with cost and time.

## DR-CARDS-001 Name the reference set version

Each scorecard shall name the version of the reference set it was made with.

- **Satisfies:** REQ-08.2.2
- **Rationale:** A score on an old reference set does not let a method into use.
- **Verification:** Test
- **Acceptance:** Changing one answer makes earlier scorecards out of date.

# IF-PREDS Predictions

- **Kind:** Data
- **Provided by:** EL-RUNNER
- **Used by:** EL-SCORER
- **Carries:** DA-PREDDOC
- **Technology:** JSON files
- **Responsibility:** Carry what a method found, in a shape any method can write.

## Definition

One file for each reference conversation, named as it is, in one folder for each run. The shape is
the one the existing scorer reads: items with type, text, speaker, and quotes; speakers by line;
name groups.

## DR-PREDS-001 Let any method take part

Predictions shall need nothing specific to the analysis service.

- **Satisfies:** DR-EVAL-001
- **Verification:** Test
- **Acceptance:** A prediction file written by hand is scored.

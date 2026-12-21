# CC-REPEAT Repeatability

- **Applies to:** trace down from EL-SVC
- **Purpose:** The same inputs give the same result everywhere but in the outside service, whose replies are kept.

## DR-REPEAT-001 Be repeatable around the model

Every step shall give the same result for the same inputs and the same outside replies.

- **Satisfies:** REQ-10.5.2, REQ-07.1.3
- **Verification:** Test
- **Acceptance:** The reference run repeated with recorded replies gives identical results and exports.

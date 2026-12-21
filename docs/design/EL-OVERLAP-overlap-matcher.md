# EL-OVERLAP Overlap matcher

- **Level:** Unit
- **Parent:** EL-SCORER
- **Technology:** Python
- **Responsibility:** Decide whether a predicted finding and a reference answer rest on the same words.

## Rules

- Quotes are found in the original ignoring case and punctuation.
- A prediction matches when its quote and the answer's evidence overlap by at least half of
  either one.
- A quote of fewer than three words or more than 1,000 characters earns nothing.
- One prediction earns credit for at most one answer, and further predictions on the same answer
  count as duplicates.

## DR-OVERLAP-001 Match on evidence, not wording

The overlap matcher shall credit a prediction only from the overlap of its quotes with the answer's evidence.

- **Satisfies:** REQ-08.1.4
- **Verification:** Test
- **Acceptance:** Rewording a finding changes no score; removing its quote loses the credit.

## DR-OVERLAP-002 Resist gaming

The overlap matcher shall give no credit to a quote so long that it covers by size alone.

- **Satisfies:** REQ-08.1.4
- **Verification:** Test
- **Acceptance:** A prediction that quotes the whole conversation scores nothing.

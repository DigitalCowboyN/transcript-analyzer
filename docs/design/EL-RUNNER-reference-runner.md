# EL-RUNNER Reference runner

- **Level:** Component
- **Parent:** EL-EVAL
- **Responsibility:** Have the analysis service analyze the reference set, and collect its predictions.

## DR-RUNNER-001 Run the whole set unattended

The reference runner shall submit every reference conversation, wait for the results, score them, and end with an exit status, asking nothing.

- **Satisfies:** DR-EVAL-002
- **Verification:** Test
- **Acceptance:** A run started by the code host ends with a scorecard and a status.

## DR-RUNNER-002 Record the access used

The reference runner shall record in each scorecard the method version and whether testing or production access was used.

- **Satisfies:** REQ-08.4.2
- **Verification:** Test
- **Acceptance:** Scorecards of two runs that differ only in access name each.

## DR-RUNNER-003 Repeat runs

The reference runner shall run a method a chosen number of times with nothing reused between runs.

- **Satisfies:** REQ-08.1.7
- **Verification:** Test
- **Acceptance:** Five runs make five sets of fresh requests.

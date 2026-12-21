# EL-GROUND Evidence checker

- **Level:** Component
- **Parent:** EL-PIPE
- **Responsibility:** Let through only what the conversation's own words support.

## DR-GROUND-001 Copy evidence from the original

The evidence checker shall take the text of every piece of evidence from the original at the place found, never from what a method or person supplied.

- **Satisfies:** REQ-04.1.1, DR-SYS-003
- **Rationale:** A model's quote may differ by a word; the original cannot.
- **Verification:** Test
- **Acceptance:** Every piece of evidence on the reference set equals the original at its positions.

## DR-GROUND-002 Stop what has no evidence

The evidence checker shall hold back any candidate none of whose quotes is found, and count it by method.

- **Satisfies:** REQ-04.1.2
- **Verification:** Test
- **Acceptance:** An invented quote planted in a candidate never reaches a finding, and appears in the count.

## DR-GROUND-003 Keep evidence short

The evidence checker shall refuse a quote longer than the limit, and ask for the part that supports the finding.

- **Satisfies:** REQ-04.1.4
- **Verification:** Test
- **Acceptance:** No evidence on the reference set exceeds the limit (OQ-4), and the scorer credits every piece.

## DR-GROUND-004 Hold people to the same rule

The evidence checker shall require evidence found in the original for a finding a person adds.

- **Satisfies:** REQ-05.1.2
- **Verification:** Test
- **Acceptance:** Adding a finding with an invented quote is refused.

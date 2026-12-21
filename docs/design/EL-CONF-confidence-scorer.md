# EL-CONF Confidence scorer

- **Level:** Component
- **Parent:** EL-PIPE
- **Responsibility:** Give each result a confidence that means something.

## How it works

It looks up how often results like this one proved right on the reference set: same method, same type,
same verdict of the second reader. Where people have reviewed enough findings of the type, their
corrections refine the figure (DEC-0030).

## DR-CONF-001 Give every result a confidence

The confidence scorer shall give each finding, inferred attribution, and identity match a confidence from 0 to 1.

- **Satisfies:** REQ-04.2.1
- **Verification:** Test
- **Acceptance:** None of the three is stored without one.

## DR-CONF-002 Fit confidence to the record

The confidence scorer shall set confidences from how often results like it proved right, by method and finding type.

- **Satisfies:** REQ-04.2.2
- **Rationale:** A model's own estimate of its certainty is not a measure.
- **Verification:** Test
- **Acceptance:** On the reference set, each higher band is right more often than the one below by the target margin (OQ-4).

## DR-CONF-003 Say when there is no record

The confidence scorer shall mark a confidence as unproven where fewer results like it than a set number have been checked.

- **Derived:** A number with nothing behind it looks the same as one that is earned.
- **Verification:** Test
- **Acceptance:** For a new finding type, every confidence is marked as unproven.

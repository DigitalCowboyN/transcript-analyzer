# EL-METHOD Method register

- **Level:** Component
- **Parent:** EL-REACH
- **Responsibility:** Know every method, its scores, and which one is in use.

## What a method is

Everything that decides how a finding is made: the model, the guidance given to it, the settings,
and which steps are used, such as the second reading. A change to any of them is a new version.

## DR-METHOD-001 Require a score before use

The method register shall refuse to put a method version into use without a score on the current reference set.

- **Satisfies:** REQ-08.2.2
- **Verification:** Test
- **Acceptance:** Selecting an unscored version for a real project is refused with that reason.

## DR-METHOD-002 Refuse a regression

The method register shall refuse a version flagged as worse than the one in use, unless the owner accepts it with a reason.

- **Satisfies:** REQ-08.2.3
- **Verification:** Test
- **Acceptance:** A weakened version is refused, and accepted only with a reason, which stays on record.

## DR-METHOD-003 Say how each finding was made

The method register shall keep every version that ever produced a finding, so that its provenance can be read.

- **Satisfies:** REQ-04.3.1
- **Verification:** Test
- **Acceptance:** The method and version named by any finding can be looked up, even once out of use.

## DR-METHOD-004 Report correction rates

The method register shall report how often people change, reject, or add findings, by type and method.

- **Satisfies:** REQ-08.3.1
- **Verification:** Test
- **Acceptance:** After a scripted set of corrections, the rates equal those made.

## DR-METHOD-005 Know how far each method reads

The method register shall keep for each method version and lens its reading length: the longest measured length at which coverage and accuracy, in every tenth of the conversation, stay within the tolerance of those on short ones.

- **Satisfies:** REQ-08.1.8, REQ-03.6.1
- **Rationale:** No published number answers this. It differs by model, by what is looked for, and with each new version of either.
- **Verification:** Test
- **Acceptance:** From made-up scores that fall at a known length, it gives that length; a version with none measured gets the starting value and is marked as unmeasured.

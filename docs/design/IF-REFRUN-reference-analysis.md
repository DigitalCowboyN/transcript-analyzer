# IF-REFRUN Reference analysis

- **Kind:** Call
- **Provided by:** EL-SVC
- **Used by:** EL-RUNNER
- **Carries:** DA-CONV, DA-FINDING
- **Responsibility:** Analyze one reference conversation with one method version, reusing nothing.

## Definition

The published interface with two additions, open only to the evaluation tool's credential: name
the method version, whether scored or not, and turn off reuse of earlier results. Everything
lands in a trial project, which is removed when the run ends.

## DR-REFRUN-001 Allow unscored methods here only

A reference analysis shall run an unscored method, and only in a trial project.

- **Satisfies:** REQ-08.2.2
- **Rationale:** A method has to run somewhere before it has a score.
- **Verification:** Test
- **Acceptance:** The same request for a real project is refused.

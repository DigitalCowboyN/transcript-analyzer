# CC-FAILURE Reporting failure

- **Applies to:** trace down from EL-SVC; trace down from EL-WEB
- **Purpose:** A person who meets a failure learns what happened, and what they can do, without asking anyone.

## Three parts

What failed, why, and what can be done. Where trying again can help, the system does so first,
and reports only when it stops.

## DR-FAILURE-001 Report all three

Every failure that reaches a person or program shall say what failed, why, and what can be done.

- **Satisfies:** REQ-10.2.1, REQ-01.1.4
- **Verification:** Test
- **Acceptance:** Each failure in the published list is produced on purpose and shows all three.

## DR-FAILURE-002 Never return less in silence

A part that can do only some of what was asked shall say what it left out.

- **Derived:** Missing findings look the same as nothing to find.
- **Verification:** Test
- **Acceptance:** With one lens of three failing, the conversation says which findings are missing.

# SM-FIXES Correction standing

- **Of:** EL-CORR
- **Purpose:** Show what can happen to a correction, and that it never disappears on its own.

## Transitions

- [*] → In force: a person makes it
- [*] → Offered: a member offers a personal correction to the team
- Offered → In force: someone who may correct the team's work accepts it
- Offered → Declined: they decline it
- In force → Conflicting: another change was made on the same version
- Conflicting → In force: a person chooses it
- Conflicting → Undone: a person chooses the other
- In force → Does not fit: a later run has no finding on its words
- Does not fit → In force: a later run has one again, or a person says which
- Does not fit → Undone: a person lets it go
- In force → Undone: a person undoes it
- Undone → In force: a person undoes that
- Declined → [*]

## DR-FIXES-001 Lose none without a person

A correction shall become undone or declined only by a person's action.

- **Satisfies:** REQ-05.3.3, DR-SYS-004
- **Verification:** Test
- **Acceptance:** After ten re-analyses by different methods, every reference correction is in force or in review.

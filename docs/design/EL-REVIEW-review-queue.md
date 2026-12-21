# EL-REVIEW Review queue

- **Level:** Component
- **Parent:** EL-CUR
- **Responsibility:** Gather what a person needs to look at.

## How it works

Nothing is put into the queue. It is worked out when someone looks: findings held back or below the
threshold, and proposed identity matches, from the composer; corrections that are in conflict,
offered, or do not fit, from the correction keeper. Settling an item makes a correction, and with that the
item is gone.

## DR-REVIEW-001 Queue the uncertain

The review queue shall show every finding, attribution, and identity match whose confidence is below the threshold the owner set.

- **Satisfies:** REQ-04.2.3
- **Verification:** Test
- **Acceptance:** Lowering the threshold shortens the queue; everything below it is present; reviewing an item removes it.

## DR-REVIEW-002 Queue what does not fit

The review queue shall show every correction that could not be applied, with the reason.

- **Satisfies:** REQ-05.3.3
- **Verification:** Test
- **Acceptance:** A correction left unmatched by a new run is in the queue with its reason, until a person settles it.

## DR-REVIEW-003 Queue conflicts and offers

The review queue shall show conflicting changes, and corrections offered to a team, to those who may settle them.

- **Satisfies:** REQ-07.3.4, REQ-11.3.3
- **Verification:** Test
- **Acceptance:** Both appear for a member who may correct and not for one who may only view.

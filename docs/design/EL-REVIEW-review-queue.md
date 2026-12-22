# EL-REVIEW Review queue

- **Level:** Component
- **Parent:** EL-CUR
- **Uses:** IF-CHANGE, IF-CURRENT, IF-RESTS
- **Responsibility:** Gather what a person needs to look at.

## How it works

Nothing is put into the queue. It is worked out when someone looks: findings held back or below the
threshold, and proposed identity matches, from the composer; corrections that are in conflict,
offered, or do not fit, from the correction keeper; and what waits for another look, from the impact finder. Settling an item makes a correction, and with that the
item is gone.

## DR-REVIEW-001 Queue the uncertain

The review queue shall show every finding, attribution, and identity match whose confidence is below the threshold the owner set.

- **Satisfies:** REQ-04.2.3
- **Acceptance:** Lowering the threshold shortens the queue; everything below it is present; reviewing an item removes it.

## DR-REVIEW-002 Queue what does not fit

The review queue shall show every correction that could not be applied, with the reason.

- **Satisfies:** REQ-05.3.3
- **Acceptance:** A correction left unmatched by a new run is in the queue with its reason, until a person settles it.

## DR-REVIEW-003 Queue conflicts and offers

The review queue shall show conflicting changes, and corrections offered to a team, to those who may settle them.

- **Satisfies:** REQ-07.3.4, REQ-11.3.3
- **Acceptance:** Both appear for a member who may correct and not for one who may only view.

## DR-REVIEW-004 Queue the doubts that matter

The review queue shall show each doubtful statement that something rests on, with its readings, and each thing marked for another look, those with the most resting on them first.

- **Satisfies:** REQ-16.1.7, REQ-05.5.3
- **Acceptance:** A doubtful reply under a decision is in the queue, and one that nothing rests on is not.

# EL-CORR Correction keeper

- **Level:** Component
- **Parent:** EL-CUR
- **Responsibility:** Accept each change a person makes, tie it to the words it concerns, and keep its whole history.

## What can be corrected

| About | Corrections |
| --- | --- |
| A finding | change its text or fields, reject it, add one, accept it as it is |
| Speakers | rename throughout, reattribute a passage |
| Turns and topics | merge, split, relabel |
| Wording | correct a passage that was transcribed wrongly |
| Analysis | exclude a passage, include it again |
| Identities and names | link, unlink, merge, split, add an alias |
Undoing any of them is itself a correction.

## DR-CORR-001 Tie each correction to the words

The correction keeper shall store every correction with the place it concerns in the original, and no reference to anything produced.

- **Satisfies:** REQ-05.3.2
- **Verification:** Test
- **Acceptance:** With every produced result deleted, each correction still leads to its passage, and each passage to its corrections.

## DR-CORR-002 Take all three finding corrections

The correction keeper shall accept a change to a finding, a rejection, and an addition with its evidence.

- **Satisfies:** REQ-05.1.1
- **Verification:** Test
- **Acceptance:** Each is made on a reference conversation and shows in the app, an export, and a search.

## DR-CORR-003 Take structure corrections

The correction keeper shall accept every correction to speakers, turns, topics, wording, and exclusions, and keep the original text unchanged by all of them.

- **Satisfies:** REQ-05.2.1, REQ-05.2.2, REQ-05.2.3, REQ-05.2.4
- **Verification:** Test
- **Acceptance:** Each is made and undone on a reference conversation, and the original's fingerprint never changes.

## DR-CORR-004 Log who, what, when, and why

The correction keeper shall record with each change who made it, when, what it replaced, and the reason if one is given.

- **Satisfies:** REQ-05.4.1
- **Verification:** Test
- **Acceptance:** The history of a finding changed three times lists all three with those facts.

## DR-CORR-005 Undo by adding

The correction keeper shall undo a change by recording another that restores the earlier state.

- **Satisfies:** REQ-05.4.2
- **Verification:** Test
- **Acceptance:** After an undo the earlier state shows, and the history has both entries.

## DR-CORR-006 Keep both of two conflicting changes

The correction keeper shall keep both changes when a second one was made without seeing the first, and mark them as conflicting until a person chooses.

- **Satisfies:** REQ-07.3.4
- **Verification:** Test
- **Acceptance:** Two changes sent at once from the same starting version both appear, marked as a conflict.

## DR-CORR-007 Keep a personal layer apart

The correction keeper shall keep corrections a person makes to team material within their own project in a layer only that project sees.

- **Satisfies:** REQ-11.3.2
- **Verification:** Test
- **Acceptance:** A finding added in a personal project does not appear in the team's, and the team's log has no entry for it.

## DR-CORR-008 Offer a personal change to the team

The correction keeper shall let a person offer such a correction to the team, and apply it there only when someone who may correct the team's work accepts it.

- **Satisfies:** REQ-11.3.3
- **Verification:** Test
- **Acceptance:** An offered correction changes nothing for the team until it is accepted, and then names who offered it and who accepted it.

## DR-CORR-009 Take decisions on identities and themes

The correction keeper shall accept a person's merge, split, link, or alias of identities, and their name for or change to a theme.

- **Satisfies:** REQ-06.1.4, REQ-06.1.2
- **Verification:** Test
- **Acceptance:** Each is made and undone on the reference project, and shows in its history.

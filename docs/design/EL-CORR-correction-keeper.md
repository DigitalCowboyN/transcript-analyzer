# EL-CORR Correction keeper

- **Level:** Component
- **Parent:** EL-CUR
- **Uses:** IF-PROOF, IF-REFIT
- **Responsibility:** Accept each change a person makes, tie it to the words it concerns, and keep its whole history.

## What can be corrected

| About | Corrections |
| --- | --- |
| A finding | change its text or fields, reject it, add one, accept it as it is |
| Speakers | rename throughout, reattribute a passage |
| Turns and topics | merge, split, relabel |
| Statements | split, join; add, change, or remove any single part of their context |
| What a conversation is and holds | confirm, change, add, or take away a kind, or a place |
| Wording | correct a passage that was transcribed wrongly |
| Analysis | exclude a passage, include it again |
| Identities and names | link, unlink, merge, split, add an alias |
Undoing any of them is itself a correction.

## DR-CORR-001 Tie each correction to the words

The correction keeper shall store every correction with the place it concerns in the original, and no reference to anything produced.

- **Satisfies:** REQ-05.3.2
- **Acceptance:** With every produced result deleted, each correction still leads to its passage, and each passage to its corrections.

## DR-CORR-002 Take all three finding corrections

The correction keeper shall accept a change to a finding, a rejection, and an addition with its evidence.

- **Satisfies:** REQ-05.1.1
- **Acceptance:** Each is made on a reference conversation and shows in the app, an export, and a search.

## DR-CORR-003 Take structure corrections

The correction keeper shall accept every correction to speakers, turns, topics, statements, wording, and exclusions, and keep the original text unchanged by all of them.

- **Satisfies:** REQ-05.2.1, REQ-05.2.2, REQ-05.2.3, REQ-05.2.4
- **Acceptance:** Each is made and undone on a reference conversation, and the original's fingerprint never changes.

## DR-CORR-004 Log who, what, when, and why

The correction keeper shall record with each change who made it, when, what it replaced, and the reason if one is given.

- **Satisfies:** REQ-05.4.1
- **Acceptance:** The history of a finding changed three times lists all three with those facts.

## DR-CORR-005 Undo by adding

The correction keeper shall undo a change by recording another that restores the earlier state.

- **Satisfies:** REQ-05.4.2
- **Acceptance:** After an undo the earlier state shows, and the history has both entries.

## DR-CORR-006 Keep both of two conflicting changes

The correction keeper shall keep both changes when a second one was made without seeing the first, and mark them as conflicting until a person chooses.

- **Satisfies:** REQ-07.3.4
- **Acceptance:** Two changes sent at once from the same starting version both appear, marked as a conflict.

## DR-CORR-007 Keep a project's layer apart

The correction keeper shall keep corrections made in a project to a conversation it was given in a layer only that project sees, unless its opening lets it correct the conversation itself.

- **Satisfies:** REQ-11.3.2, REQ-18.5.4
- **Acceptance:** A finding added in a personal project does not appear in the team's, and the team's log has no entry for it.

## DR-CORR-008 Offer a personal change to the team

The correction keeper shall let a person offer such a correction to the team, and apply it there only when someone who may correct the team's work accepts it.

- **Satisfies:** REQ-11.3.3
- **Acceptance:** An offered correction changes nothing for the team until it is accepted, and then names who offered it and who accepted it.

## DR-CORR-009 Take decisions on identities and themes

The correction keeper shall accept a person's merge, split, link, or alias of identities, and their name for or change to a theme.

- **Satisfies:** REQ-06.1.4, REQ-06.1.2
- **Acceptance:** Each is made and undone on the reference project, and shows in its history.

## DR-CORR-010 Correct one part of a context

The correction keeper shall accept a change to any single part of a statement's context, and leave every other part as it was.

- **Satisfies:** REQ-05.5.2
- **Acceptance:** After what a statement responds to is changed, everything else about it is as before, and the next analysis can still improve what no person touched.

## DR-CORR-011 Carry a past through a new division

The correction keeper shall keep a statement's history and corrections with its words when statements are split, joined, or divided anew.

- **Satisfies:** REQ-05.5.4
- **Acceptance:** The history of both halves of a split statement leads back to the whole, and a correction on it applies to the half that holds the words concerned.

## DR-CORR-012 Tell one history of people and methods

The correction keeper shall list the changes of people and of methods to a statement's context in one history, in order, each with what stood before, and undo any of them.

- **Satisfies:** REQ-05.5.1, REQ-05.4.2
- **Acceptance:** A statement that a method read, a person changed, and another method read again shows all three.

## DR-CORR-013 Keep readings side by side

The correction keeper shall keep each person's and each assistant's reading of a statement with who holds it, and take as standing that of someone who was there before a reviewer's, and a reviewer's before a method's.

- **Satisfies:** REQ-16.3.6, REQ-16.3.7
- **Acceptance:** A reviewer, a participant, and two methods read one statement differently: the participant's stands, all four are listed, and with it undone the reviewer's stands.

## DR-CORR-014 Keep people's word on what a conversation holds

The correction keeper shall keep what people say about a conversation's kind, its kinds of content, and their places, tied to the words, and have it stand over any map made before or after.

- **Satisfies:** REQ-17.5.1, REQ-17.5.3
- **Acceptance:** A place taken away stays away and one added stays after a new map by another method, and the history shows who said so.

## DR-CORR-015 Take back a look-through

The correction keeper shall take back all results of a look-through with one entry, leave standing what people added, corrected, or wrote about them, and bring the results back when that entry is undone.

- **Satisfies:** REQ-13.5.11
- **Acceptance:** Forty conversations read as before the look-through but for one finding that a person had confirmed, which stands with their name; after an undo all results are back.

# EL-COMP Analysis composer

- **Level:** Component
- **Parent:** EL-CUR
- **Responsibility:** Put produced results and people's corrections together into the analysis everyone sees, for conversations, identities, and themes alike.

## Order of layers

1. Results of the run now in use
2. The team's corrections
3. In a personal project that includes team material, that person's own corrections
A later layer wins over an earlier one.

## DR-COMP-001 Let corrections win

The analysis composer shall show a person's value in place of a produced one wherever both exist.

- **Satisfies:** REQ-05.3.4
- **Verification:** Test
- **Acceptance:** Every corrected reference finding shows its corrected value after a run by a different method.

## DR-COMP-002 Say where each finding stands

The analysis composer shall mark each finding as produced, reviewed, corrected, or added by a person.

- **Satisfies:** REQ-04.3.2
- **Verification:** Test
- **Acceptance:** After one of each action, the four findings show the four marks.

## DR-COMP-003 Compose a past moment

The analysis composer shall return the analysis as it stood at any given time.

- **Satisfies:** REQ-05.4.3
- **Verification:** Test
- **Acceptance:** For a time just before a correction, the result equals the one returned then.

## DR-COMP-004 Leave excluded passages out

The analysis composer shall leave out every finding whose evidence lies wholly in excluded passages, and restore it when they are included again.

- **Satisfies:** REQ-05.2.4
- **Verification:** Test
- **Acceptance:** Excluding a passage removes its findings from the app, exports, and answers, and including it brings them back.

## DR-COMP-005 Show corrected wording beside the original

The analysis composer shall return corrected wording where a passage has it, with the original wording and its positions.

- **Satisfies:** REQ-05.2.3
- **Verification:** Test
- **Acceptance:** Evidence on a corrected passage shows the corrected words and gives the original ones on request.

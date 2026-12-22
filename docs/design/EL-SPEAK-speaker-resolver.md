# EL-SPEAK Speaker resolver

- **Level:** Component
- **Parent:** EL-PIPE
- **Responsibility:** Say who spoke each passage, and how sure that is.

## How it works

Where every label names a different person, the labels are taken as they stand and nothing is sent out.
Otherwise one request reads the whole conversation and returns who speaks where: which labels
belong to one person, which label covers several, and where the voice changes when there are none.

## DR-SPEAK-001 Give every passage a speaker

The speaker resolver shall attribute every passage to one speaker, whether or not the transcript labels it.

- **Satisfies:** REQ-02.1.1
- **Verification:** Test
- **Acceptance:** On all five reference conversations every passage has a speaker, and accuracy meets the target (OQ-4).

## DR-SPEAK-002 Split a shared label

The speaker resolver shall separate the people behind one shared label where the conversation shows who is speaking.

- **Satisfies:** REQ-02.1.2
- **Verification:** Test
- **Acceptance:** In the focus group, the 34 lines under "Room Mic" go to Marcus, Denise, and Carlos at the target accuracy.

## DR-SPEAK-003 Mark what it inferred

The speaker resolver shall mark each attribution as given or inferred, with a confidence for each inferred one.

- **Satisfies:** REQ-02.1.3
- **Verification:** Test
- **Acceptance:** Every attribution in the unlabeled interview is inferred with a confidence, and none in the team meeting is.

## DR-SPEAK-004 Name speakers steadily

The speaker resolver shall use a participant's name where it can be established, and otherwise one neutral handle for the whole conversation.

- **Satisfies:** REQ-02.1.4
- **Verification:** Test
- **Acceptance:** Each voice in the unlabeled interview keeps one handle from start to end.

## DR-SPEAK-005 Use known participants

The speaker resolver shall prefer the names in the conversation's participant list when matching speakers.

- **Satisfies:** REQ-01.2.2
- **Verification:** Test
- **Acceptance:** Where a reference conversation lists participants, matching speakers carry the listed names.

## DR-SPEAK-006 Keep given labels

The speaker resolver shall keep labels that came from a transcriber unless the text or a person contradicts them.

- **Satisfies:** REQ-01.4.3
- **Verification:** Test
- **Acceptance:** In a sample hand-off, every uncontradicted label is unchanged.

## DR-SPEAK-007 Keep one handle through a long conversation

The speaker resolver shall match speakers between overlapping stretches of a long conversation by the turns the stretches share.

- **Satisfies:** REQ-03.6.1
- **Verification:** Test
- **Acceptance:** On an unlabeled conversation of several stretches, each voice has one handle from start to end.

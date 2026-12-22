# EL-INTAKE Intake

- **Level:** Component
- **Parent:** EL-PIPE
- **Uses:** IF-JOBQ
- **Responsibility:** Accept or refuse a submitted transcript, keep it as received, and read what came with it.

## DR-INTAKE-001 Accept any labeling state

The intake shall accept a transcript whose speakers are named, generic, inconsistent, or absent.

- **Satisfies:** REQ-01.1.1
- **Acceptance:** All five reference conversations are accepted as they stand.

## DR-INTAKE-002 Keep the text before reading it

The intake shall store the received text, unaltered, before any other step reads it.

- **Satisfies:** REQ-01.1.2, DR-SYS-001
- **Acceptance:** A failure injected right after storing leaves the exact original and nothing else.

## DR-INTAKE-003 Recognize a repeat

The intake shall recognize text already in the project by a fingerprint of the original, and return the conversation that exists.

- **Satisfies:** REQ-01.1.3
- **Acceptance:** Submitting a reference file twice gives one conversation, and the second reply says it exists.

## DR-INTAKE-004 Refuse with a reason

The intake shall refuse an empty or unreadable submission with a reason that names the problem.

- **Satisfies:** REQ-01.1.4
- **Acceptance:** An empty file, an image, and undecodable bytes each get a different, accurate reason.

## DR-INTAKE-005 Read the heading

The intake shall take title, date, and participants from the head of a transcript when they are there, and leave each open to entry and change.

- **Satisfies:** REQ-01.2.1
- **Acceptance:** All three are read from the four reference conversations that open with them, and can be entered for the one that does not.

## DR-INTAKE-006 Record the kind

The intake shall record the kind a person gives a conversation, and leave it open when none is given, for the map to fill (DR-SURVEY-001).

- **Satisfies:** REQ-01.2.3
- **Acceptance:** Each reference conversation is recorded with its kind when it is given, and shows the one found, marked as found, when it is not.

## DR-INTAKE-007 Take one person's notes

The intake shall accept a personal note as a conversation with its author as the only speaker.

- **Satisfies:** REQ-01.1.5
- **Acceptance:** A personal note is accepted without speaker inference and carries its author on every turn (needs a reference note).

## DR-INTAKE-008 Mark unreadable passages

The intake shall mark passages it cannot read and accept the rest.

- **Satisfies:** REQ-01.1.6
- **Acceptance:** A reference conversation with one garbled passage is accepted, and only that passage is marked and left out of analysis.

## DR-INTAKE-009 Keep what the transcriber knew

The intake shall keep the times, turns, labels, and confidences that arrive with a transcript, each tied to its place in the text.

- **Satisfies:** REQ-01.4.2, REQ-01.4.3
- **Acceptance:** Each value in a sample hand-off can be read back at its place.

## DR-INTAKE-010 Keep the recording's identity

The intake shall keep the reference to the source recording that arrives with a transcript.

- **Satisfies:** REQ-01.4.5
- **Acceptance:** The recording named in a sample hand-off is shown on the conversation.

## DR-INTAKE-011 Report contradictions

The intake shall report times, turns, or labels that contradict each other or the text, and leave them out of structuring.

- **Satisfies:** REQ-01.4.6
- **Acceptance:** A sample with times out of order and an empty turn is accepted, reports both, and uses neither.

## DR-INTAKE-012 Treat programs and people alike

The intake shall put a transcript from a program through the same steps as one from a person.

- **Satisfies:** REQ-01.4.4
- **Acceptance:** The same text submitted both ways gives equal conversations apart from who submitted it.

## DR-INTAKE-013 Leave work behind, not a call

The intake shall store the conversation's first piece of work together with the conversation, and return without waiting for it.

- **Satisfies:** DR-SVC-002
- **Acceptance:** A submission returns before its analysis starts, and a crash right after it loses neither.

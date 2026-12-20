# DEC-0003 Transcripts arrive from the separate audio project

- **Kind:** Interface
- **Status:** Accepted
- **Date:** 2026-12-20
- **Decided by:** Owner (answer to OQ-1)
- **Satisfies:** REQ-01.4.2, REQ-01.4.3, REQ-01.4.4, REQ-01.4.5

## Context

The owner treats audio as an input to the wider effort that needs capabilities of its own, so
it is a separate project and this system does not transcribe (REQ-01.4.1 is retired). UC-01.4
asks that a transcript made from a recording keep what the audio project knew: the time of each
passage, speaker turns, speaker labels, and confidences.

## Decision

This system takes transcripts from the audio project across a hand-off. With the text, the
hand-off carries, where the audio project has them, each passage's time in the recording, the
speaker turns, the speaker labels, and their confidences, plus a reference to the recording.
Transcripts written by people arrive without these and are analyzed the same way.

The format of the hand-off is not yet decided.

## Alternatives considered

Transcribing inside this system was the alternative, and the owner rejected it: audio needs
capabilities of its own.

## Consequences

- The hand-off format is an interface decision still to be made, jointly with the audio project.
- The reference set needs a transcript from the audio project before REQ-01.4.3 can be
  accepted; its acceptance is TBD until then.
- Everything this system knows about timing and speakers in a recorded conversation depends on
  what the audio project hands over.

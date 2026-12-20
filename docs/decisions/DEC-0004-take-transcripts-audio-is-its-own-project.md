# DEC-0004 Take transcripts; audio is its own project

- **Status:** Accepted
- **Date:** 2026-12-20
- **Decided by:** Owner (answer to OQ-1)
- **Applies to:** trace down from UC-01.4

## Context

OQ-1 asked whether audio recordings are an input to this system, or only transcripts. Taking
audio would bring transcription, speaker separation, and timing into scope.

## Decision

Transcripts. Audio is an input to the wider effort but needs capabilities of its own, so it is
a project of its own, and this system takes the transcripts that project produces.

## Alternatives considered

The question offered taking audio as well. The owner chose directly; nothing else was weighed.

## Consequences

- UC-01.4 takes transcripts made from recordings, and REQ-01.4.1 (transcribe) is retired.
- The requirements README gained a boundary section saying what lies outside the system.
- How transcripts cross from the audio project is a separate decision: DEC-0003.

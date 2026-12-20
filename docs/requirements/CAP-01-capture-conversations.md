# CAP-01 Capture conversations

**Intent.** Bring recorded conversations into the system with what is known about them, and
keep each original exactly as received, so every later finding can be traced to what was
actually said.

**Sources.** README "What it does"; UC:onboard-my-transcripts; CAP:import-transcripts;
CAP:ingest-transcripts; spec mine-layers (Layer 0); MANIFEST.

## UC-01.1 Add a conversation

- **Actor:** Researcher
- **Goal:** Make a conversation they have a transcript of available for analysis.
- **Outcome:** The conversation is kept with its original text and is ready to analyze, or the researcher is told why it was refused.

### REQ-01.1.1 Accept transcripts in any labeling state

The system shall accept a conversation transcript whether its speakers are labeled by name,
labeled with generic tags, labeled inconsistently, or not labeled at all.

- **Rationale:** Real transcripts arrive in all of these states, often as one unbroken stretch of text.
- **Acceptance:** Each reference conversation is accepted: the named, the mixed-label, and the continuous unlabeled ones.
- **Priority:** Must
- **Source:** spec mine-layers (Layer 0); MANIFEST

### REQ-01.1.2 Preserve the original verbatim

The system shall keep the original text of every accepted conversation unchanged for as long
as the conversation is kept.

- **Rationale:** Evidence and corrections only mean something against an original that never changes.
- **Acceptance:** After any number of analyses and corrections, the original retrieved is identical, character for character, to what was submitted.
- **Priority:** Must
- **Source:** ADR-0006 (preserve, never rewrite)

### REQ-01.1.3 Recognize a repeat submission

The system shall keep only one copy of a conversation submitted again unchanged to the same
project.

- **Acceptance:** Submitting the same transcript twice leaves one conversation, and the researcher is told it already exists.
- **Priority:** Should
- **Source:** CAP:ingest-transcripts (content hash)

### REQ-01.1.4 Explain a refusal

The system shall tell the researcher why a conversation could not be accepted.

- **Acceptance:** An empty or unreadable submission is refused with a reason that names the problem.
- **Priority:** Should
- **Source:** NEW

## UC-01.2 Record what is known about a conversation

- **Actor:** Researcher
- **Goal:** Attach the conversation's title, date, and participants.
- **Outcome:** The conversation carries this context, and analysis makes use of it.

### REQ-01.2.1 Capture conversation context

The system shall record a conversation's title, date, and known participants, whether they
arrive with the transcript or are entered separately.

- **Acceptance:** For each reference conversation that opens with a title, date, and participant list, all three are recorded; for one without, they can be entered.
- **Priority:** Must
- **Source:** CAP:import-transcripts (front matter); MANIFEST

### REQ-01.2.2 Use known participants

The system shall use a conversation's known participants when identifying its speakers.

- **Acceptance:** In the reference conversations that list participants, those names are used for the matching speakers.
- **Priority:** Should
- **Source:** CAP:infer-speakers (participants hint)

## UC-01.3 Organize conversations into projects

- **Actor:** Researcher
- **Goal:** Keep related conversations together and apart from unrelated work.
- **Outcome:** Each conversation belongs to one project, and project-wide results cover only that project.

### REQ-01.3.1 Group conversations into projects

The system shall let a researcher group conversations into named projects, with each
conversation in exactly one project.

- **Acceptance:** A conversation can be placed in a project and moved to another; it never belongs to two at once.
- **Priority:** Must
- **Source:** ADR-0034; CAP:serve-workbench-and-gallery

### REQ-01.3.2 Keep trial runs apart from real work

The system shall keep trial and test analyses separate from real projects, so they never mix
into real results.

- **Acceptance:** No conversation or finding from a trial run appears in any real project's results.
- **Priority:** Should
- **Source:** ADR-0034 (test-run projects)

## UC-01.4 Add a recorded conversation

- **Actor:** Researcher
- **Goal:** Analyze a conversation they have only as an audio recording.
- **Outcome:** A transcript divided into speaker turns exists for the recording, and it is analyzed like any other conversation.
- **Scope:** Open (OQ-1)

### REQ-01.4.1 Transcribe a recording with speaker turns

The system shall produce a transcript, divided into speaker turns, from an audio recording of a
conversation.

- **Acceptance:** On reference recordings (none exist yet), word accuracy and speaker-turn accuracy meet targets (TBD).
- **Priority:** Could
- **Source:** NOTES (open question: real inputs)

### REQ-01.4.2 Keep the link to the recording

The system shall keep, for each passage of a transcript it produced, the time at which that
passage occurs in the recording.

- **Acceptance:** Any passage can be located in its recording to within TBD seconds.
- **Priority:** Could
- **Source:** NEW

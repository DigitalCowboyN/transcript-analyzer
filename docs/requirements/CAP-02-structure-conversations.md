# CAP-02 Structure conversations

**Intent.** Turn a transcript into an ordered account of who said what, in which turns, about
which topics, without altering a word, so people can read a conversation by speaker and by
subject instead of untangling raw text.

**Sources.** UC:structure-the-raw-transcript; CAP:infer-speakers; CAP:stitch-utterances;
CAP:segment-conversation; ADR-0006; MANIFEST.

## UC-02.1 Identify who spoke

- **Actor:** Researcher
- **Goal:** Know who said each part of the conversation, even when the transcript does not say.
- **Outcome:** Every passage is attributed to a speaker, and the uncertain attributions are marked.

### REQ-02.1.1 Attribute every passage

The system shall attribute every passage of a conversation to a speaker, including in
transcripts with no speaker labels.

- **Acceptance:** On the reference conversations, every passage has a speaker, and attribution accuracy meets the target (TBD).
- **Priority:** Must
- **Source:** UC:structure-the-raw-transcript; CAP:infer-speakers

### REQ-02.1.2 Separate people who share a label

The system shall separate a label shared by several people, such as one microphone used by a
whole room, into the individual speakers when the conversation shows who is speaking.

- **Acceptance:** In the reference focus group, the lines under the shared "Room Mic" label are attributed to the three people who identify themselves in them.
- **Priority:** Should
- **Source:** MANIFEST (focus group)

### REQ-02.1.3 Mark inferred attributions

The system shall mark each speaker attribution that was inferred rather than given in the
transcript, and give it a confidence.

- **Acceptance:** Inferred attributions can be told apart from given ones, and each carries a confidence.
- **Priority:** Must
- **Source:** README; CAP:infer-speakers

### REQ-02.1.4 Name speakers consistently

The system shall identify a speaker by the participant's name when it can be established, and
otherwise by a neutral handle that stays the same throughout the conversation.

- **Acceptance:** In the reference conversations, named participants are identified by name, and each unnamed speaker keeps one handle from start to end.
- **Priority:** Should
- **Source:** CAP:infer-speakers

## UC-02.2 Follow the conversation turn by turn

- **Actor:** Researcher
- **Goal:** Read the conversation as a sequence of statements by speaker.
- **Outcome:** The conversation is available as ordered speaker turns, each traceable to its place in the original.

### REQ-02.2.1 Divide into ordered turns

The system shall divide a conversation into speaker turns in their original order, each tied
to its exact position in the original text.

- **Acceptance:** Reading the turns in order reproduces the original's words, and each turn's position covers exactly its own words.
- **Priority:** Must
- **Source:** CAP:parse-fragments; ADR-0006

### REQ-02.2.2 Rejoin interrupted statements

The system shall recognize a statement split by another speaker's interruption as one
statement, without changing the original text.

- **Acceptance:** TBD: the reference set needs a conversation with marked interruptions.
- **Priority:** Could
- **Source:** CAP:stitch-utterances

### REQ-02.2.3 Readable by everyone

The system shall present conversations, findings, and evidence so that people who rely on
assistive technology can read and correct them.

- **Acceptance:** TBD: the accessibility standard to meet is not chosen; every reading and correcting task on a reference conversation meets it.
- **Priority:** Should
- **Source:** NEW (intent review, 2026-12-20)

## UC-02.3 See the topics a conversation covers

- **Actor:** Researcher
- **Goal:** Move through a conversation by topic.
- **Outcome:** The conversation is divided into labeled topic segments.

### REQ-02.3.1 Segment by topic

The system shall divide a conversation into consecutive topic segments, each with a short
descriptive label.

- **Acceptance:** On reference conversations with marked topic phases, segment boundaries fall within TBD turns of the marked ones (the reference answers do not mark them yet).
- **Priority:** Should
- **Source:** CAP:segment-conversation; MANIFEST (five topic phases in the user interview)

### REQ-02.3.2 Keep segments separate from the text

The system shall keep topic segments as a layer over the conversation that never reorders,
removes, or changes its text.

- **Acceptance:** Changing or removing every segment leaves the conversation's text and turns unchanged.
- **Priority:** Must
- **Source:** ADR-0006

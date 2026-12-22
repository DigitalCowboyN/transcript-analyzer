# CAP-02 Structure conversations

**Intent.** Turn a transcript into an ordered account of who said what, when, in which turns and
statements, and about which topics, without altering a word, so that a conversation can be read by
speaker and by subject, and any one statement can be picked out. What the statements mean is found
out in CAP-16.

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

## UC-02.4 Have every statement by itself

- **Actor:** Researcher
- **Goal:** Pick out any one statement, with who said it, when, and where it comes, and know that none is missing.
- **Outcome:** The conversation is a sequence of statements, each with its speaker, time, place, and topic, and each accounted for.

### REQ-02.4.1 Divide turns into statements

The system shall divide each turn into statements in their original order, each tied to its exact
position in the original text, leaving out no spoken word.

- **Acceptance:** Reading the statements of each reference conversation in order reproduces every word, and each has its position.
- **Priority:** Must
- **Source:** OWNER (2026-12-22)

### REQ-02.4.2 Say what each statement does

The system shall state what each statement does in the conversation, such as making a point,
asking, answering, agreeing, objecting, deciding, promising, or only showing that someone is
listening, and allow one statement to do several things.

- **Acceptance:** On the reference meeting, "Yes, please log that" is shown to answer a question, approve a wording, and ask for something to be recorded; accuracy over all statements meets the target (TBD).
- **Priority:** Must
- **Source:** OWNER (2026-12-22). Now REQ-16.1.2, with everything else about what people mean
- **Status:** retired

### REQ-02.4.3 Tie each statement to what it responds to

The system shall name what each responding statement responds to: the earlier statement, proposal,
person, or topic that it answers, accepts, rejects, corrects, or takes further.

- **Acceptance:** On the reference meeting, each of the two replies "Perfect" is tied to the promise it accepts; accuracy over all responding statements meets the target (TBD).
- **Priority:** Must
- **Source:** OWNER (2026-12-22). Now REQ-16.1.3, with everything else about what people mean
- **Status:** retired

### REQ-02.4.4 Say whom a statement addresses

The system shall state whether a statement is addressed to one person, to several, or to the whole
group.

- **Acceptance:** On the reference meeting, each request made to one person names that person.
- **Priority:** Should
- **Source:** OWNER (2026-12-22). Now REQ-16.1.4, with everything else about what people mean
- **Status:** retired

### REQ-02.4.5 Say what words such as "that" stand for

The system shall state, for each statement that cannot be understood without it, what its words
for people and things mentioned elsewhere stand for.

- **Acceptance:** On the reference meeting, "I can own the technical design for that" names the work it is about.
- **Priority:** Should
- **Source:** OWNER (2026-12-22). Now REQ-16.1.5, with everything else about what people mean
- **Status:** retired

### REQ-02.4.6 Never take a listening sound for consent

The system shall treat a short reply as agreement, a promise, or an answer only where the
conversation shows that it is one.

- **Acceptance:** In a reference set of short replies marked by a person, none that only shows listening is counted as agreement, and no finding rests on one.
- **Priority:** Must
- **Source:** OWNER (2026-12-22). Now REQ-16.1.6, with everything else about what people mean
- **Status:** retired

### REQ-02.4.7 Say when a statement can be read in more than one way

The system shall give the likeliest understanding of a statement that allows several, name the
others, and mark it as uncertain.

- **Acceptance:** On reference statements that two careful people read differently, the system marks doubt and names both readings.
- **Priority:** Must
- **Source:** OWNER (2026-12-22). Now REQ-16.1.7, with everything else about what people mean
- **Status:** retired

### REQ-02.4.8 Account for every statement

The system shall give the context of every statement in a conversation, or name each statement for
which it could not.

- **Rationale:** Reading a whole conversation at once is only an improvement if nothing in it is passed over in silence.
- **Acceptance:** For every reference conversation, including the longest, the statements with context and those named as missing it add up to all of them.
- **Priority:** Must
- **Source:** OWNER (2026-12-22)

### REQ-02.4.9 Give each statement its place

The system shall give each statement who said it, when, as closely as the transcript tells, and which
statements come before and after it.

- **Acceptance:** Any statement of a reference conversation, taken alone, says who, when, and which number it has among how many; where the transcript gives no time, it says so.
- **Priority:** Must
- **Source:** OWNER (2026-12-22, "who, when, context, sequence")

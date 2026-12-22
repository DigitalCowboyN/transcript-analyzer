# CAP-01 Capture conversations

**Intent.** Bring transcripts of conversations into the system with what is known about them,
and keep each original exactly as received, so every later finding can be traced to what was
actually said. Transcripts come from people or from the separate audio project; the system does
not transcribe.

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
as the conversation is kept, except for the words of a participant who is removed (REQ-09.3.2).

- **Rationale:** Evidence and corrections only mean something against an original that never changes.
- **Acceptance:** After any number of analyses and corrections, the original retrieved is identical, character for character, to what was submitted; after a participant is removed, all of it but that participant's words is.
- **Priority:** Must
- **Source:** ADR-0006 (preserve, never rewrite)

### REQ-01.1.3 Recognize a repeat submission

The system shall keep only one copy of a conversation submitted again unchanged to the same
project.

- **Acceptance:** Submitting the same transcript twice leaves one conversation, and the researcher is told it already exists.
- **Priority:** Should
- **Source:** CAP:ingest-transcripts (duplicates recognized by their content)

### REQ-01.1.4 Explain a refusal

The system shall tell the researcher why a conversation could not be accepted.

- **Acceptance:** An empty or unreadable submission is refused with a reason that names the problem.
- **Priority:** Should
- **Source:** NEW

### REQ-01.1.5 Accept personal notes

The system shall accept one person's recorded notes, with a single speaker, as a conversation.

- **Rationale:** Team members' own notes are one of the kinds of material the system serves.
- **Acceptance:** TBD: the reference set needs a personal note; once it has one, the note is accepted and attributed to its one speaker.
- **Priority:** Must
- **Source:** OWNER (OQ-2)

### REQ-01.1.6 Accept partly unreadable transcripts

The system shall accept a transcript in which some passages are unreadable, mark those passages,
and analyze the rest.

- **Rationale:** Refusing a long transcript for one garbled section loses everything else in it.
- **Acceptance:** A reference conversation with one garbled passage is accepted, the passage is marked, and findings come from the rest.
- **Priority:** Should
- **Source:** NEW (intent review, 2026-12-20)

## UC-01.2 Record what is known about a conversation

- **Actor:** Researcher
- **Goal:** Attach the conversation's title, date, participants, and kind.
- **Outcome:** The conversation carries this context, and analysis makes use of it.

### REQ-01.2.1 Capture conversation context

The system shall record a conversation's title, date, and known participants, whether they
arrive with the transcript or are entered separately.

- **Acceptance:** For each reference conversation that opens with a title, date, and participant list, all three are recorded; for one without, they can be entered.
- **Priority:** Must
- **Source:** CAP:import-transcripts (details given at the head of a transcript); MANIFEST

### REQ-01.2.2 Use known participants

The system shall use a conversation's known participants when identifying its speakers.

- **Acceptance:** In the reference conversations that list participants, those names are used for the matching speakers.
- **Priority:** Should
- **Source:** CAP:infer-speakers (participants hint)

### REQ-01.2.3 Record the conversation's kind

The system shall record each conversation's kind, as a person states it or, until someone does, as
it was found to be (UC-17.1), from a set that includes personal note, meeting, interview, and focus
group.

- **Rationale:** Kinds differ in who should see them and what should be drawn from them (UC-11.2).
- **Acceptance:** Each reference conversation is recorded with its kind: the user and persona interviews as interviews, the team meeting and stakeholder review as meetings, the focus group as a focus group.
- **Priority:** Must
- **Source:** OWNER (OQ-2); ADR-0034 (project kinds)

## UC-01.3 Organize conversations into projects

- **Actor:** Researcher
- **Goal:** Keep related conversations together and apart from unrelated work.
- **Outcome:** Each project holds the conversations it was given, and project-wide results cover only those.

### REQ-01.3.1 Group conversations into projects

The system shall let a researcher group conversations into named projects, and take them out again.

- **Rationale:** A conversation belongs to its custodian and not to a project (UC-18.1), so it can be in several (REQ-18.5.1).
- **Acceptance:** A conversation can be put into two projects and taken out of one, and the other still holds it.
- **Priority:** Must
- **Source:** ADR-0034; CAP:serve-workbench-and-gallery; OWNER (2026-12-22)

### REQ-01.3.2 Keep trial runs apart from real work

The system shall keep trial and test analyses separate from real projects, so they never mix
into real results.

- **Acceptance:** No conversation or finding from a trial run appears in any real project's results.
- **Priority:** Should
- **Source:** ADR-0034 (test-run projects)

## UC-01.4 Add a transcript made from a recording

- **Actor:** Researcher
- **Goal:** Analyze a recorded conversation, using the transcript the separate audio project made of it.
- **Outcome:** The transcript is analyzed like any other, keeping what the audio project knew about its turns, speakers, and timing.

### REQ-01.4.1 Transcribe a recording with speaker turns

The system shall produce a transcript, divided into speaker turns, from an audio recording of a
conversation.

- **Rationale:** Retired: transcribing belongs to the separate audio project (OQ-1).
- **Acceptance:** On reference recordings (none exist yet), word accuracy and speaker-turn accuracy meet targets (TBD).
- **Priority:** Could
- **Source:** NOTES (open question: real inputs)
- **Status:** retired

### REQ-01.4.2 Keep the link to the recording

The system shall keep, for each passage of a transcript made from a recording, the time at
which that passage occurs in the recording, when the transcript gives it.

- **Acceptance:** Any passage of such a transcript can be located in its recording to within the precision the transcript gives.
- **Priority:** Should
- **Source:** NEW; OWNER (OQ-1)

### REQ-01.4.3 Keep what the transcriber knew

The system shall keep the speaker turns, speaker labels, and confidences that come with a
transcript made from a recording, and use them when structuring it.

- **Acceptance:** TBD: the reference set needs a transcript from the audio project; once it has one, its given turns and labels are kept unless a person corrects them.
- **Priority:** Should
- **Source:** OWNER (OQ-1)

### REQ-01.4.4 Accept transcripts from another program

The system shall let another program, such as the audio project, submit transcripts with what is
known about them, without a person in between.

- **Acceptance:** A program submits a reference transcript with its title, date, participants, and timing, and it is accepted as if a researcher had added it.
- **Priority:** Should
- **Source:** OWNER (OQ-1); NEW (intent review, 2026-12-20)

### REQ-01.4.5 Record the source recording

The system shall record, for each transcript made from a recording, which recording it was made
from.

- **Acceptance:** For a transcript from the audio project, the recording it came from can be identified from the conversation.
- **Priority:** Should
- **Source:** OWNER (OQ-1); NEW (intent review, 2026-12-20)

### REQ-01.4.6 Report inconsistent timing and turns

The system shall report timing, turns, or speaker labels given with a transcript that contradict
each other or the text, such as times out of order, instead of using them silently.

- **Acceptance:** A reference transcript with times out of order and a turn with no text is accepted with both problems reported, and neither is used to structure it.
- **Priority:** Should
- **Source:** OWNER (OQ-1); NEW (intent review, 2026-12-20)

## UC-01.5 Work in languages other than English

- **Actor:** Owner
- **Goal:** Analyze conversations in languages other than English.
- **Outcome:** English works as standard, other languages work once support for them is added, and a conversation in an unsupported language is flagged rather than analyzed badly.

### REQ-01.5.1 Support English as standard

The system shall analyze conversations in English with no language support added.

- **Acceptance:** Every reference conversation, all in English, is analyzed with no language support added.
- **Priority:** Must
- **Source:** OWNER (OQ-3)

### REQ-01.5.2 Add languages without changing the system

The system shall let support for another language be added or removed without changing the
system itself.

- **Acceptance:** TBD: needs a reference conversation in a second language; once support for that language is added, the conversation is analyzed, with no other change.
- **Priority:** Should
- **Source:** OWNER (OQ-3)

### REQ-01.5.3 Flag unsupported languages

The system shall identify each conversation's language and flag, instead of analyzing, a
conversation in a language it does not support.

- **Acceptance:** A conversation in a language with no support added is flagged with its language and produces no findings.
- **Priority:** Should
- **Source:** OWNER (OQ-3)

### REQ-01.5.4 Quote in the original language

The system shall quote evidence in the conversation's own language, whatever language findings
are written in.

- **Acceptance:** TBD: needs a reference conversation in a second language; its evidence is found word for word in the original.
- **Priority:** Must
- **Source:** OWNER (OQ-3); NOTES (every item carries verbatim quotes)

### REQ-01.5.5 Handle conversations that mix languages

The system shall identify the language of each passage in a conversation that mixes languages,
analyze the passages in supported languages, and flag the rest.

- **Rationale:** Interviews and meetings often switch language; flagging the whole conversation loses its supported parts, and analyzing all of it as one language analyzes part of it badly.
- **Acceptance:** TBD: needs a reference conversation that mixes a supported and an unsupported language; its supported passages yield findings and the others are flagged.
- **Priority:** Should
- **Source:** NEW (intent review, 2026-12-20)

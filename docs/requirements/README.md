# Requirements: capabilities → use cases → requirements

This is the solution-agnostic layer. It says what the system must let people do and what must
be true of it, and commits to nothing about how. Design comes later and traces back to it.

Status: **first draft** (December 2026), extracted from the `interview_analyzer_chaining`
project and a review of it, then revised with the owner's answers to the first open questions
(see [answered questions](#answered-questions)). Everything here can still change.
On 2026-12-22 all earlier analyses were read again, and [what had not landed](reviews/2026-12-22-earlier-analyses.md) was added.

**Every use case and requirement is listed in [INDEX.md](INDEX.md)**, with each requirement's
statement and priority; reviews of the whole set are in [`reviews/`](reviews/). The capability
files below hold the full entries: goals, outcomes,
rationale, acceptance criteria, and sources.

## Boundary

The system starts from transcripts. Turning audio into transcripts is a separate project with
capabilities of its own; it hands this system transcripts like any other source (UC-01.4).

## Format

The levels, the rules, and the format come from the `context-records` tool:
`context-records formats intent` prints them, and `context-records formats domains` says what each of
the five domains holds. Two notes for this project: most `Acceptance` lines point at the reference
conversations in `data/samples/`, and "the system shall cite the passage a finding rests on" is a
requirement here, while how it cites is design.

## Actors

| Actor | Who |
| --- | --- |
| Researcher | Studies conversations to learn something: user researcher, analyst, journalist |
| Reviewer | Checks and corrects findings (often the researcher) |
| Team lead | Runs a team's shared work: its members, its projects, and the outputs it needs, such as minutes |
| Team member | Belongs to one or more teams, and has personal work of their own besides the team's |
| Stakeholder | Relies on findings someone else produced |
| Integrator | Connects another tool to the findings |
| Owner | Runs the system and answers for its quality, cost, and data |
| Insights lead | Looks for what the whole company's conversations show; trusted by name to look across teams |
| Assistant | A program that reads, reasons, and acts for a person |
| Custodian | Answers for a conversation: decides who may see what of it, and what it may be used for. A person, or a team through its lead |
| Participant | A person whose words are in a conversation; never a user, always affected |

## Terms

| Term | Meaning |
| --- | --- |
| Conversation | One recorded exchange between people, or one person's recorded notes |
| Conversation kind | What a conversation is as a whole: personal note, meeting, interview (user or customer), focus group. It can be more than one |
| Kind of content | Something a part of a conversation can hold: decisions, promises, someone's experience, a problem, an argument, personal talk. One part can hold several, and one conversation usually does |
| Place | A run of consecutive statements that is likely to hold a kind of content |
| First pass | The look that finds which conversations and places are likely to hold what an analysis looks for, before it looks closely |
| Transcript | The text of a conversation, as received. It never changes |
| Enriched version | A transcript with everything understood about it: who spoke, what was meant, what it holds, where. It changes as more is understood or corrected |
| Insight | Anything drawn from conversations: a finding, a theme, an answer, or a part of an artifact |
| Custody | Answering for a conversation. It lies with one custodian at a time |
| Opening | A custodian's leave to see something of a conversation: what, in which form, for whom, for which purpose, and how long |
| Release | An insight passed on, past a check of how far it goes, to people who may not see what it rests on |
| Passage | Any contiguous stretch of a conversation's text |
| Turn | A passage spoken by one speaker without interruption |
| Statement | The smallest stretch of a turn that does something in the conversation: makes a point, asks, answers, agrees |
| Context (of a statement) | What one has to know to understand it alone: who said it, when, to whom, about what, what was meant, what it does, and what it responds to |
| Meaning | What a speaker wanted to say with a statement, as far as the conversation shows it. It is always somebody's understanding, never the speaker's words |
| Point | Something a conversation puts on the table that others can take up: a question, request, proposal, offer, promise, decision, or problem |
| Standing (of a point) | Where it is at a given moment: open, answered, promised, accepted, decided, or dropped |
| Reading (of a statement) | One of the ways in which it can be understood |
| Judgment | A choice between readings, by a person or by the system, with how sure it is and what it rests on |
| Speaker | Whoever said a passage; may be named, generic ("Speaker 1"), or inferred |
| Finding | One thing extracted from a conversation: a goal, decision, action item, quote, … |
| Finding type | A kind of finding (goal, pain point, decision, …), with a definition |
| Lens | A named set of finding types for one purpose: meeting minutes, participant profile, … |
| Evidence | The passages a finding rests on, quoted exactly |
| Correction | A person's change to a finding, to a conversation's structure, or to a statement's context |
| Analysis | A set way of looking at conversations for something: it looks at a statement, a conversation, a project, a span of time, or the company, and gives findings or an artifact. A lens is an analysis of one conversation |
| Artifact | A lasting result made for a purpose from one or more conversations: minutes, a body of feedback, a record of decisions, a report |
| Project | A named group of conversations studied together, with what is made from them. It holds conversations and does not own them |
| Space | Where projects live: each person has a personal space, and each team a team space |
| Company | All the teams that one installation serves |
| Method | Whatever produces findings automatically, with its version |
| Reference set | Conversations with hand-checked answers, used to measure methods |

## Source key

`README`, `ADR-NNNN`, `UC:<slug>`, `CAP:<slug>`, `ROADMAP`, and `spec` refer to the
`interview_analyzer_chaining` repository (its README, decision records, `docs/use-cases/`,
`docs/capabilities/`, `docs/ROADMAP.md`, and design specs). `MANIFEST` is
`data/samples/MANIFEST.md`. `EVAL` is something learned writing the reference answers in
`evals/extraction/gold/`. `NOTES` is `docs/rebuild-notes.md`. `OWNER` is the owner's answer to
an open question, kept as a decision record (see [answered questions](#answered-questions)). `NEW` is a gap found in review, with
no source in the old project.

## Open questions

| ID | Question | Affects |
| --- | --- | --- |
| OQ-4 | Targets: accuracy per finding type, speaker attribution, time, cost, project size. The owner confirmed these are the targets to set (2026-12-20); the numbers are not set yet. Proposal: set each from the first measured baseline. | every TBD |
| OQ-6 | How long may outside services keep conversation content, and how long does the system keep it? | UC-09.2 |
| OQ-9 | How is meaning judged? What is asked about each statement, who or what answers, what it sees when it does, when it should say that it cannot tell, and what counts as right where careful people differ. The owner wants this left open as the very next step, and tested (2026-12-22). | UC-16.1, UC-16.3, UC-16.5, UC-17.1, UC-17.2 |
| OQ-8 | When someone loses access to team material, what happens to the notes, findings, and corrections they added to it for themselves (REQ-11.3.2, REQ-11.3.4)? Proposal: they go with the material, since they quote it, after the person is offered them without the quotes. | UC-11.3 |
| OQ-10 | Which accessibility standard does the app have to meet? One that public bodies commonly ask for is WCAG 2.2 at level AA. | REQ-02.2.3 |
| OQ-11 | May those who see part of a conversation be kept from knowing that there is more? Proposal: no. They are told that it is not everything, and never what is missing. | REQ-18.3.4 |
| OQ-12 | Who speaks for a team that is custodian: its lead alone, anyone the lead names, or two people for an insight that goes much further? Proposal: the lead and whoever the lead names, one at a time. | REQ-18.1.2, REQ-18.4.7 |

## Answered questions

The owner answered the first open questions on 2026-12-20, and OQ-7 on 2026-12-22. Each answer is a decision, kept as a
record in the [decisions domain](../decisions/INDEX.md) with what it applies to; the
requirements here state only the needs that followed, in their own words.

| ID | Question | Decision |
| --- | --- | --- |
| OQ-1 | Are audio recordings an input, or only transcripts? | [DEC-0004](../decisions/DEC-0004-take-transcripts-audio-is-its-own-project.md); the hand-off from the audio project is [DEC-0003](../decisions/DEC-0003-transcripts-arrive-from-the-separate-audio-project.md) |
| OQ-2 | One researcher, or teams sharing projects? | [DEC-0005](../decisions/DEC-0005-serve-teams-and-the-individuals-in-them.md) |
| OQ-3 | Which languages must be supported? | [DEC-0001](../decisions/DEC-0001-language-support-as-plugins-with-english-built-in.md) |
| OQ-5 | Which outside services may process conversation content? | [DEC-0002](../decisions/DEC-0002-separate-access-to-outside-services-for-testing.md) |
| OQ-7 | May an original change when a participant's words are removed? | [DEC-0036](../decisions/DEC-0036-removing-a-participant-blanks-their-words-in-place.md): yes, for a removal and nothing else. Read from the owner's acceptance of that decision (2026-12-22) |

## Capabilities

| ID | Capability |
| --- | --- |
| [CAP-01](CAP-01-capture-conversations.md) | Capture conversations |
| [CAP-02](CAP-02-structure-conversations.md) | Structure conversations |
| [CAP-03](CAP-03-extract-findings.md) | Extract findings |
| [CAP-04](CAP-04-ground-and-qualify-findings.md) | Ground and qualify findings |
| [CAP-05](CAP-05-correct-and-curate.md) | Correct and curate |
| [CAP-06](CAP-06-synthesize-across-conversations.md) | Synthesize across conversations |
| [CAP-07](CAP-07-share-and-hand-off-findings.md) | Share and hand off findings |
| [CAP-08](CAP-08-assure-quality.md) | Assure quality |
| [CAP-09](CAP-09-protect-participants.md) | Protect participants |
| [CAP-10](CAP-10-operate-dependably.md) | Operate dependably |
| [CAP-11](CAP-11-work-as-teams-and-individuals.md) | Work as teams and individuals |
| [CAP-12](CAP-12-build-lasting-artifacts-from-conversations.md) | Build lasting artifacts from conversations |
| [CAP-13](CAP-13-answer-new-kinds-of-questions.md) | Answer new kinds of questions |
| [CAP-14](CAP-14-see-across-the-company.md) | See across the company |
| [CAP-15](CAP-15-work-with-assistants.md) | Work with assistants |
| [CAP-16](CAP-16-discover-what-people-mean.md) | Discover what people mean |
| [CAP-17](CAP-17-discover-what-a-conversation-is-about.md) | Discover what a conversation is about |
| [CAP-18](CAP-18-hold-conversations-in-custody.md) | Hold conversations in custody |

CAP-16 is the heart of the system: every other capability rests on what it finds out. CAP-17 comes before
it in time: it says what a conversation is and where to look. CAP-18 stands around both: it says whose a conversation is, and
who may see what of it.

Which kinds of analysis were considered, and what each asks of the system, is in
[the kinds of analysis](reviews/2026-12-22-kinds-of-analysis.md). [INDEX.md](INDEX.md) lists every use case and
requirement; `context-records tree` prints the same decomposition as an outline.

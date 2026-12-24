# Requirements index

Every capability, use case, and requirement, with each requirement's statement and
priority. Generated from the capability files by `context-records index`;
do not edit by hand (`context-records check` reports it when out of date).
Rationale, acceptance criteria, and sources are in the capability files: follow the links.
The method, actors, terms, and open questions are in the [README](README.md).

**18 capabilities, 80 use cases, 347 requirements (193 Must, 132 Should, 22 Could); 8 retired; 38 with a TBD.**

| Capability | Use cases | Requirements |
| --- | --- | --- |
| [CAP-01 Capture conversations](#cap-01-capture-conversations) | 5 | 21 |
| [CAP-02 Structure conversations](#cap-02-structure-conversations) | 4 | 12 |
| [CAP-03 Extract findings](#cap-03-extract-findings) | 6 | 23 |
| [CAP-04 Ground and qualify findings](#cap-04-ground-and-qualify-findings) | 3 | 10 |
| [CAP-05 Correct and curate](#cap-05-correct-and-curate) | 5 | 17 |
| [CAP-06 Synthesize across conversations](#cap-06-synthesize-across-conversations) | 5 | 15 |
| [CAP-07 Share and hand off findings](#cap-07-share-and-hand-off-findings) | 4 | 17 |
| [CAP-08 Assure quality](#cap-08-assure-quality) | 4 | 18 |
| [CAP-09 Protect participants](#cap-09-protect-participants) | 5 | 14 |
| [CAP-10 Operate dependably](#cap-10-operate-dependably) | 5 | 16 |
| [CAP-11 Work as teams and individuals](#cap-11-work-as-teams-and-individuals) | 4 | 14 |
| [CAP-12 Build lasting artifacts from conversations](#cap-12-build-lasting-artifacts-from-conversations) | 4 | 14 |
| [CAP-13 Answer new kinds of questions](#cap-13-answer-new-kinds-of-questions) | 5 | 33 |
| [CAP-14 See across the company](#cap-14-see-across-the-company) | 2 | 13 |
| [CAP-15 Work with assistants](#cap-15-work-with-assistants) | 3 | 14 |
| [CAP-16 Discover what people mean](#cap-16-discover-what-people-mean) | 5 | 28 |
| [CAP-17 Discover what a conversation is about](#cap-17-discover-what-a-conversation-is-about) | 5 | 23 |
| [CAP-18 Hold conversations in custody](#cap-18-hold-conversations-in-custody) | 6 | 45 |

## CAP-01 Capture conversations

Bring transcripts of conversations into the system with what is known about them, and keep each original exactly as received, so every later finding can be traced to what was actually said. Transcripts come from people or from the separate audio project; the system does not transcribe. [Full text](CAP-01-capture-conversations.md).

### [UC-01.1 Add a conversation](CAP-01-capture-conversations.md#uc-011-add-a-conversation)

**Researcher:** Make a conversation they have a transcript of available for analysis.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-01.1.1](CAP-01-capture-conversations.md#req-0111-accept-transcripts-in-any-labeling-state) Accept transcripts in any labeling state | The system shall accept a conversation transcript whether its speakers are labeled by name, labeled with generic tags, labeled inconsistently, or not labeled at all. | Must |
| [REQ-01.1.2](CAP-01-capture-conversations.md#req-0112-preserve-the-original-verbatim) Preserve the original verbatim | The system shall keep the original text of every accepted conversation unchanged for as long as the conversation is kept, except for the words of a participant who is removed (REQ-09.3.2). | Must |
| [REQ-01.1.3](CAP-01-capture-conversations.md#req-0113-recognize-a-repeat-submission) Recognize a repeat submission | The system shall keep only one copy of a conversation submitted again unchanged to the same project. | Should |
| [REQ-01.1.4](CAP-01-capture-conversations.md#req-0114-explain-a-refusal) Explain a refusal | The system shall tell the researcher why a conversation could not be accepted. | Should |
| [REQ-01.1.5](CAP-01-capture-conversations.md#req-0115-accept-personal-notes) Accept personal notes | The system shall accept one person's recorded notes, with a single speaker, as a conversation. | Must |
| [REQ-01.1.6](CAP-01-capture-conversations.md#req-0116-accept-partly-unreadable-transcripts) Accept partly unreadable transcripts | The system shall accept a transcript in which some passages are unreadable, mark those passages, and analyze the rest. | Should |

### [UC-01.2 Record what is known about a conversation](CAP-01-capture-conversations.md#uc-012-record-what-is-known-about-a-conversation)

**Researcher:** Attach the conversation's title, date, participants, and kind.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-01.2.1](CAP-01-capture-conversations.md#req-0121-capture-conversation-context) Capture conversation context | The system shall record a conversation's title, date, and known participants, whether they arrive with the transcript or are entered separately. | Must |
| [REQ-01.2.2](CAP-01-capture-conversations.md#req-0122-use-known-participants) Use known participants | The system shall use a conversation's known participants when identifying its speakers. | Should |
| [REQ-01.2.3](CAP-01-capture-conversations.md#req-0123-record-the-conversations-kind) Record the conversation's kind | The system shall record each conversation's kind, as a person states it or, until someone does, as it was found to be (UC-17.1), from a set that includes personal note, meeting, interview, and focus group. | Must |

### [UC-01.3 Organize conversations into projects](CAP-01-capture-conversations.md#uc-013-organize-conversations-into-projects)

**Researcher:** Keep related conversations together and apart from unrelated work.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-01.3.1](CAP-01-capture-conversations.md#req-0131-group-conversations-into-projects) Group conversations into projects | The system shall let a researcher group conversations into named projects, and take them out again. | Must |
| [REQ-01.3.2](CAP-01-capture-conversations.md#req-0132-keep-trial-runs-apart-from-real-work) Keep trial runs apart from real work | The system shall keep trial and test analyses separate from real projects, so they never mix into real results. | Should |

### [UC-01.4 Add a transcript made from a recording](CAP-01-capture-conversations.md#uc-014-add-a-transcript-made-from-a-recording)

**Researcher:** Analyze a recorded conversation, using the transcript the separate audio project made of it.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-01.4.1](CAP-01-capture-conversations.md#req-0141-transcribe-a-recording-with-speaker-turns) Transcribe a recording with speaker turns | The system shall produce a transcript, divided into speaker turns, from an audio recording of a conversation. | Retired |
| [REQ-01.4.2](CAP-01-capture-conversations.md#req-0142-keep-the-link-to-the-recording) Keep the link to the recording | The system shall keep, for each passage of a transcript made from a recording, the time at which that passage occurs in the recording, when the transcript gives it. | Should |
| [REQ-01.4.3](CAP-01-capture-conversations.md#req-0143-keep-what-the-transcriber-knew) Keep what the transcriber knew | The system shall keep the speaker turns, speaker labels, and confidences that come with a transcript made from a recording, and use them when structuring it. | Should |
| [REQ-01.4.4](CAP-01-capture-conversations.md#req-0144-accept-transcripts-from-another-program) Accept transcripts from another program | The system shall let another program, such as the audio project, submit transcripts with what is known about them, without a person in between. | Should |
| [REQ-01.4.5](CAP-01-capture-conversations.md#req-0145-record-the-source-recording) Record the source recording | The system shall record, for each transcript made from a recording, which recording it was made from. | Should |
| [REQ-01.4.6](CAP-01-capture-conversations.md#req-0146-report-inconsistent-timing-and-turns) Report inconsistent timing and turns | The system shall report timing, turns, or speaker labels given with a transcript that contradict each other or the text, such as times out of order, instead of using them silently. | Should |

### [UC-01.5 Work in languages other than English](CAP-01-capture-conversations.md#uc-015-work-in-languages-other-than-english)

**Owner:** Analyze conversations in languages other than English.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-01.5.1](CAP-01-capture-conversations.md#req-0151-support-english-as-standard) Support English as standard | The system shall analyze conversations in English with no language support added. | Must |
| [REQ-01.5.2](CAP-01-capture-conversations.md#req-0152-add-languages-without-changing-the-system) Add languages without changing the system | The system shall let support for another language be added or removed without changing the system itself. | Should |
| [REQ-01.5.3](CAP-01-capture-conversations.md#req-0153-flag-unsupported-languages) Flag unsupported languages | The system shall identify each conversation's language and flag, instead of analyzing, a conversation in a language it does not support. | Should |
| [REQ-01.5.4](CAP-01-capture-conversations.md#req-0154-quote-in-the-original-language) Quote in the original language | The system shall quote evidence in the conversation's own language, whatever language findings are written in. | Must |
| [REQ-01.5.5](CAP-01-capture-conversations.md#req-0155-handle-conversations-that-mix-languages) Handle conversations that mix languages | The system shall identify the language of each passage in a conversation that mixes languages, analyze the passages in supported languages, and flag the rest. | Should |


## CAP-02 Structure conversations

Turn a transcript into an ordered account of who said what, when, in which turns and statements, and about which topics, without altering a word, so that a conversation can be read by speaker and by subject, and any one statement can be picked out. What the statements mean is found out in CAP-16. [Full text](CAP-02-structure-conversations.md).

### [UC-02.1 Identify who spoke](CAP-02-structure-conversations.md#uc-021-identify-who-spoke)

**Researcher:** Know who said each part of the conversation, even when the transcript does not say.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-02.1.1](CAP-02-structure-conversations.md#req-0211-attribute-every-passage) Attribute every passage | The system shall attribute every passage of a conversation to a speaker, including in transcripts with no speaker labels. | Must |
| [REQ-02.1.2](CAP-02-structure-conversations.md#req-0212-separate-people-who-share-a-label) Separate people who share a label | The system shall separate a label shared by several people, such as one microphone used by a whole room, into the individual speakers when the conversation shows who is speaking. | Should |
| [REQ-02.1.3](CAP-02-structure-conversations.md#req-0213-mark-inferred-attributions) Mark inferred attributions | The system shall mark each speaker attribution that was inferred rather than given in the transcript, and give it a confidence. | Must |
| [REQ-02.1.4](CAP-02-structure-conversations.md#req-0214-name-speakers-consistently) Name speakers consistently | The system shall identify a speaker by the participant's name when it can be established, and otherwise by a neutral handle that stays the same throughout the conversation. | Should |

### [UC-02.2 Follow the conversation turn by turn](CAP-02-structure-conversations.md#uc-022-follow-the-conversation-turn-by-turn)

**Researcher:** Read the conversation as a sequence of statements by speaker.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-02.2.1](CAP-02-structure-conversations.md#req-0221-divide-into-ordered-turns) Divide into ordered turns | The system shall divide a conversation into speaker turns in their original order, each tied to its exact position in the original text. | Must |
| [REQ-02.2.2](CAP-02-structure-conversations.md#req-0222-rejoin-interrupted-statements) Rejoin interrupted statements | The system shall recognize a statement split by another speaker's interruption as one statement, without changing the original text. | Could |
| [REQ-02.2.3](CAP-02-structure-conversations.md#req-0223-readable-by-everyone) Readable by everyone | The system shall present conversations, findings, and evidence so that people who rely on assistive technology can read and correct them. | Should |

### [UC-02.3 See the topics a conversation covers](CAP-02-structure-conversations.md#uc-023-see-the-topics-a-conversation-covers)

**Researcher:** Move through a conversation by topic.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-02.3.1](CAP-02-structure-conversations.md#req-0231-segment-by-topic) Segment by topic | The system shall divide a conversation into consecutive topic segments, each with a short descriptive label. | Should |
| [REQ-02.3.2](CAP-02-structure-conversations.md#req-0232-keep-segments-separate-from-the-text) Keep segments separate from the text | The system shall keep topic segments as a layer over the conversation that never reorders, removes, or changes its text. | Must |

### [UC-02.4 Have every statement by itself](CAP-02-structure-conversations.md#uc-024-have-every-statement-by-itself)

**Researcher:** Pick out any one statement, with who said it, when, and where it comes, and know that none is missing.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-02.4.1](CAP-02-structure-conversations.md#req-0241-divide-turns-into-statements) Divide turns into statements | The system shall divide each turn into statements in their original order, each tied to its exact position in the original text, leaving out no spoken word. | Must |
| [REQ-02.4.2](CAP-02-structure-conversations.md#req-0242-say-what-each-statement-does) Say what each statement does | The system shall state what each statement does in the conversation, such as making a point, asking, answering, agreeing, objecting, deciding, promising, or only showing that someone is listening, and allow one statement to do several things. | Retired |
| [REQ-02.4.3](CAP-02-structure-conversations.md#req-0243-tie-each-statement-to-what-it-responds-to) Tie each statement to what it responds to | The system shall name what each responding statement responds to: the earlier statement, proposal, person, or topic that it answers, accepts, rejects, corrects, or takes further. | Retired |
| [REQ-02.4.4](CAP-02-structure-conversations.md#req-0244-say-whom-a-statement-addresses) Say whom a statement addresses | The system shall state whether a statement is addressed to one person, to several, or to the whole group. | Retired |
| [REQ-02.4.5](CAP-02-structure-conversations.md#req-0245-say-what-words-such-as-that-stand-for) Say what words such as "that" stand for | The system shall state, for each statement that cannot be understood without it, what its words for people and things mentioned elsewhere stand for. | Retired |
| [REQ-02.4.6](CAP-02-structure-conversations.md#req-0246-never-take-a-listening-sound-for-consent) Never take a listening sound for consent | The system shall treat a short reply as agreement, a promise, or an answer only where the conversation shows that it is one. | Retired |
| [REQ-02.4.7](CAP-02-structure-conversations.md#req-0247-say-when-a-statement-can-be-read-in-more-than-one-way) Say when a statement can be read in more than one way | The system shall give the likeliest understanding of a statement that allows several, name the others, and mark it as uncertain. | Retired |
| [REQ-02.4.8](CAP-02-structure-conversations.md#req-0248-account-for-every-statement) Account for every statement | The system shall give the context of every statement in a conversation, or name each statement for which it could not. | Must |
| [REQ-02.4.9](CAP-02-structure-conversations.md#req-0249-give-each-statement-its-place) Give each statement its place | The system shall give each statement who said it, when, as closely as the transcript tells, and which statements come before and after it. | Must |


## CAP-03 Extract findings

Pull out what people need from a conversation (decisions, action items, goals, pain points, requests, quotes, claims, and the organizations and products mentioned), shaped for the purpose at hand, so nobody has to mine transcripts by hand. [Full text](CAP-03-extract-findings.md).

### [UC-03.1 Produce meeting minutes](CAP-03-extract-findings.md#uc-031-produce-meeting-minutes)

**Team lead:** Get a meeting's decisions, actions, and objectives without writing minutes by hand.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-03.1.1](CAP-03-extract-findings.md#req-0311-extract-decisions) Extract decisions | The system shall extract each decision made in a conversation and, when stated, who made it. | Must |
| [REQ-03.1.2](CAP-03-extract-findings.md#req-0312-extract-action-items-with-owner-and-due-date) Extract action items with owner and due date | The system shall extract each action item with its owner and due date when the conversation states them. | Must |
| [REQ-03.1.3](CAP-03-extract-findings.md#req-0313-resolve-relative-dates) Resolve relative dates | The system shall express a date stated relative to the conversation ("next Friday", "tomorrow") as a calendar date, using the conversation's date. | Should |
| [REQ-03.1.4](CAP-03-extract-findings.md#req-0314-distinguish-committed-from-tentative-objectives) Distinguish committed from tentative objectives | The system shall extract the objectives stated in a conversation and mark each as committed or tentative. | Should |
| [REQ-03.1.5](CAP-03-extract-findings.md#req-0315-extract-open-follow-ups) Extract open follow-ups | The system shall extract the questions and topics participants agree to come back to. | Could |

### [UC-03.2 Build a participant profile](CAP-03-extract-findings.md#uc-032-build-a-participant-profile)

**Researcher:** Understand what a participant wants, what gets in their way, and what they ask for, in their own words.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-03.2.1](CAP-03-extract-findings.md#req-0321-extract-goals) Extract goals | The system shall extract what a participant is trying to achieve. | Must |
| [REQ-03.2.2](CAP-03-extract-findings.md#req-0322-extract-pain-points) Extract pain points | The system shall extract the problems and frustrations a participant describes. | Must |
| [REQ-03.2.3](CAP-03-extract-findings.md#req-0323-extract-requests) Extract requests | The system shall extract what a participant asks to have changed or added, as a finding type separate from goals and pain points. | Should |
| [REQ-03.2.4](CAP-03-extract-findings.md#req-0324-extract-notable-quotes-verbatim) Extract notable quotes verbatim | The system shall extract quotable statements exactly as spoken. | Must |
| [REQ-03.2.5](CAP-03-extract-findings.md#req-0325-attribute-to-the-person-it-belongs-to) Attribute to the person it belongs to | The system shall attribute each goal, pain point, request, and quote to the participant it belongs to, even when another speaker restates it. | Should |
| [REQ-03.2.6](CAP-03-extract-findings.md#req-0326-describe-lasting-traits) Describe lasting traits | The system shall describe the lasting characteristics a participant shows across the conversation. | Could |

### [UC-03.3 Identify what was mentioned](CAP-03-extract-findings.md#uc-033-identify-what-was-mentioned)

**Researcher:** Know which organizations, products, and people come up, under every name used for them.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-03.3.1](CAP-03-extract-findings.md#req-0331-identify-organizations-products-and-people-mentioned) Identify organizations, products, and people mentioned | The system shall identify the organizations, products, and people mentioned in a conversation. | Must |
| [REQ-03.3.2](CAP-03-extract-findings.md#req-0332-group-the-forms-of-one-name) Group the forms of one name | The system shall group the different forms used for the same thing within a conversation, such as "Acme Corp", "Acme", and "acme corp". | Must |

### [UC-03.4 Trace claims to who made them](CAP-03-extract-findings.md#uc-034-trace-claims-to-who-made-them)

**Researcher:** Know what was asserted as fact or opinion, and by whom.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-03.4.1](CAP-03-extract-findings.md#req-0341-extract-claims-with-their-speaker) Extract claims with their speaker | The system shall extract the claims made in a conversation, each with the speaker who made it. | Could |
| [REQ-03.4.2](CAP-03-extract-findings.md#req-0342-separate-fact-from-opinion) Separate fact from opinion | The system shall mark each claim as a statement of fact or of opinion. | Could |

### [UC-03.5 Define a new lens](CAP-03-extract-findings.md#uc-035-define-a-new-lens)

**Team lead:** Get a new shape of output, such as usability findings, without waiting for engineering work.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-03.5.1](CAP-03-extract-findings.md#req-0351-define-lenses-by-description) Define lenses by description | The system shall let a user define a new lens (its finding types and what each one means) without changing the system. | Must |
| [REQ-03.5.2](CAP-03-extract-findings.md#req-0352-define-every-finding-type) Define every finding type | The system shall require each finding type in a lens to have a one-line definition, at least one example, and, where another type is easily taken for it, what tells the two apart. | Should |
| [REQ-03.5.3](CAP-03-extract-findings.md#req-0353-apply-any-lens-on-demand) Apply any lens on demand | The system shall apply any defined lens to any conversation when asked, including conversations added before the lens existed. | Must |
| [REQ-03.5.4](CAP-03-extract-findings.md#req-0354-keep-every-version-of-a-lens) Keep every version of a lens | The system shall keep every version of a lens's definition and record which version produced each finding. | Should |
| [REQ-03.5.5](CAP-03-extract-findings.md#req-0355-try-a-lens-before-keeping-it) Try a lens before keeping it | The system shall let a person apply a lens that is not kept yet to one conversation, and see its findings and their cost. | Should |

### [UC-03.6 Read a very long conversation](CAP-03-extract-findings.md#uc-036-read-a-very-long-conversation)

**Researcher:** Rely on the findings of an all-day workshop as much as on those of a half-hour interview.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-03.6.1](CAP-03-extract-findings.md#req-0361-miss-no-more-in-a-long-conversation) Miss no more in a long conversation | The system shall find what a long conversation holds as completely as it does in a short one, wherever in the conversation it was said. | Must |
| [REQ-03.6.2](CAP-03-extract-findings.md#req-0362-bring-together-what-was-said-far-apart) Bring together what was said far apart | The system shall give one finding, with all its evidence, for something said, completed, or reversed at different times in one conversation. | Must |
| [REQ-03.6.3](CAP-03-extract-findings.md#req-0363-say-when-length-puts-findings-in-doubt) Say when length puts findings in doubt | The system shall tell the researcher when a conversation is longer than any on which its findings have been measured, or when its own checks suggest that something was missed. | Should |


## CAP-04 Ground and qualify findings

Make every finding checkable: show exactly what was said that supports it, how sure the system is, and how it was produced, so people can trust findings without re-reading whole conversations and can see where to look first. [Full text](CAP-04-ground-and-qualify-findings.md).

### [UC-04.1 Verify a finding against what was said](CAP-04-ground-and-qualify-findings.md#uc-041-verify-a-finding-against-what-was-said)

**Reviewer:** Check a finding against the words it came from, without searching the transcript.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-04.1.1](CAP-04-ground-and-qualify-findings.md#req-0411-every-finding-carries-evidence) Every finding carries evidence | The system shall attach to every finding at least one passage of evidence quoted exactly from its conversation. | Must |
| [REQ-04.1.2](CAP-04-ground-and-qualify-findings.md#req-0412-refuse-ungrounded-findings) Refuse ungrounded findings | The system shall not present as a finding anything whose evidence cannot be found in the conversation. | Must |
| [REQ-04.1.3](CAP-04-ground-and-qualify-findings.md#req-0413-show-evidence-in-context) Show evidence in context | The system shall show each piece of evidence at its place in the conversation, with its speaker and the passages around it. | Should |
| [REQ-04.1.4](CAP-04-ground-and-qualify-findings.md#req-0414-keep-evidence-minimal) Keep evidence minimal | The system shall keep each piece of evidence to the passage that supports the finding, not the whole turn or conversation around it. | Should |

### [UC-04.2 Know how sure the system is](CAP-04-ground-and-qualify-findings.md#uc-042-know-how-sure-the-system-is)

**Reviewer:** Spend review time where the system is least sure.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-04.2.1](CAP-04-ground-and-qualify-findings.md#req-0421-state-a-confidence) State a confidence | The system shall give every finding and every inferred attribution a confidence. | Must |
| [REQ-04.2.2](CAP-04-ground-and-qualify-findings.md#req-0422-confidence-means-something) Confidence means something | The system shall give confidences that track how often findings are actually right. | Should |
| [REQ-04.2.3](CAP-04-ground-and-qualify-findings.md#req-0423-queue-uncertain-items-for-review) Queue uncertain items for review | The system shall gather the findings, attributions, and identity matches it is least sure of into a queue for people to review, below a threshold the owner can set. | Should |
| [REQ-04.2.4](CAP-04-ground-and-qualify-findings.md#req-0424-say-when-a-confidence-is-unproven) Say when a confidence is unproven | The system shall mark a confidence that rests on too few checked results of the same sort. | Should |

### [UC-04.3 Know how a finding was produced](CAP-04-ground-and-qualify-findings.md#uc-043-know-how-a-finding-was-produced)

**Stakeholder:** Know whether a finding came from a person or from the system, and from which version of what.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-04.3.1](CAP-04-ground-and-qualify-findings.md#req-0431-record-provenance) Record provenance | The system shall record for every finding the conversation, the lens, the method and its version, and the time it was produced. | Must |
| [REQ-04.3.2](CAP-04-ground-and-qualify-findings.md#req-0432-tell-peoples-findings-from-the-systems) Tell people's findings from the system's | The system shall distinguish findings people made or changed from findings the system produced and nobody has reviewed. | Must |


## CAP-05 Correct and curate

Let people fix what the system got wrong, and make those fixes last: they survive re-analysis and method changes, and they leave a history. The analysis gets better as people learn instead of being redone by hand. [Full text](CAP-05-correct-and-curate.md).

### [UC-05.1 Correct a finding](CAP-05-correct-and-curate.md#uc-051-correct-a-finding)

**Reviewer:** Fix a wrong finding, remove an invented one, or add one the system missed.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-05.1.1](CAP-05-correct-and-curate.md#req-0511-change-reject-or-add-findings) Change, reject, or add findings | The system shall let a reviewer change a finding's content or attributes, reject a finding, and add a finding the system missed, with its evidence. | Must |
| [REQ-05.1.2](CAP-05-correct-and-curate.md#req-0512-require-evidence-for-added-findings) Require evidence for added findings | The system shall require a finding a person adds to carry evidence from the conversation, as for system findings. | Should |

### [UC-05.2 Correct the conversation's structure](CAP-05-correct-and-curate.md#uc-052-correct-the-conversations-structure)

**Reviewer:** Fix wrong speaker attributions, speaker names, turn boundaries, or topic segments.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-05.2.1](CAP-05-correct-and-curate.md#req-0521-rename-and-reattribute-speakers) Rename and reattribute speakers | The system shall let a reviewer rename a speaker throughout a conversation and reattribute any passage to a different speaker. | Must |
| [REQ-05.2.2](CAP-05-correct-and-curate.md#req-0522-fix-turns-statements-and-segments) Fix turns, statements, and segments | The system shall let a reviewer merge, split, and relabel turns, statements, and topic segments. | Should |
| [REQ-05.2.3](CAP-05-correct-and-curate.md#req-0523-fix-transcription-errors-without-losing-the-original) Fix transcription errors without losing the original | The system shall let a reviewer correct the wording of a passage that was transcribed wrongly, while keeping the original wording. | Could |
| [REQ-05.2.4](CAP-05-correct-and-curate.md#req-0524-exclude-passages-from-analysis) Exclude passages from analysis | The system shall let a reviewer exclude passages, such as small talk or off-the-record remarks, from analysis without deleting them. | Should |

### [UC-05.3 Keep corrections when the analysis is redone](CAP-05-correct-and-curate.md#uc-053-keep-corrections-when-the-analysis-is-redone)

**Researcher:** Re-analyze with a better method or a changed lens without losing corrections.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-05.3.1](CAP-05-correct-and-curate.md#req-0531-corrections-survive-re-analysis) Corrections survive re-analysis | The system shall keep applying a correction after the conversation is analyzed again, whatever method or version produces the new findings. | Must |
| [REQ-05.3.2](CAP-05-correct-and-curate.md#req-0532-anchor-corrections-to-what-was-said) Anchor corrections to what was said | The system shall attach each correction to the passage of the conversation it concerns, rather than to anything the system produced. | Must |
| [REQ-05.3.3](CAP-05-correct-and-curate.md#req-0533-flag-corrections-that-no-longer-fit) Flag corrections that no longer fit | The system shall flag for review, never drop silently, any correction it cannot apply after re-analysis. | Must |
| [REQ-05.3.4](CAP-05-correct-and-curate.md#req-0534-peoples-corrections-win) People's corrections win | The system shall never overwrite a correction a person made with output it produced itself. | Must |

### [UC-05.4 See the history of the analysis](CAP-05-correct-and-curate.md#uc-054-see-the-history-of-the-analysis)

**Reviewer:** See what changed, who changed it, and why, and undo a change.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-05.4.1](CAP-05-correct-and-curate.md#req-0541-record-every-change) Record every change | The system shall record every change to findings, to structure, and to what is known about each statement: what changed, which person or method changed it, when, and the reason, if there is one. | Must |
| [REQ-05.4.2](CAP-05-correct-and-curate.md#req-0542-undo-a-change) Undo a change | The system shall let a reviewer undo any change, which becomes another entry in the history. | Should |
| [REQ-05.4.3](CAP-05-correct-and-curate.md#req-0543-show-the-state-at-a-past-time) Show the state at a past time | The system shall be able to show the analysis of a conversation as it stood at any past time. | Should |

### [UC-05.5 Follow one statement through its history](CAP-05-correct-and-curate.md#uc-055-follow-one-statement-through-its-history)

**Reviewer:** See how the understanding of one statement came to be what it is, and put it right where it is wrong.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-05.5.1](CAP-05-correct-and-curate.md#req-0551-keep-the-history-of-each-statements-context) Keep the history of each statement's context | The system shall keep, for each statement, every addition to, change of, and removal from its context, whether a person or a method made it. | Must |
| [REQ-05.5.2](CAP-05-correct-and-curate.md#req-0552-correct-one-part-of-a-statements-context) Correct one part of a statement's context | The system shall let a reviewer add, change, or remove any single part of a statement's context, leaving the rest as it was. | Must |
| [REQ-05.5.3](CAP-05-correct-and-curate.md#req-0553-show-what-a-change-touches) Show what a change touches | The system shall name every finding, theme, answer kept, and artifact that rests on a statement when its context changes, and mark each for another look. | Must |
| [REQ-05.5.4](CAP-05-correct-and-curate.md#req-0554-keep-history-through-a-new-division) Keep history through a new division | The system shall keep a statement's history with its words when statements are split, joined, or divided anew. | Must |


## CAP-06 Synthesize across conversations

Turn many conversations into one body of knowledge: the same person and the same thing recognized everywhere they appear, recurring themes surfaced, and questions answered across the whole project with citations, so researchers see patterns no single conversation shows. [Full text](CAP-06-synthesize-across-conversations.md).

### [UC-06.1 Follow a person across conversations](CAP-06-synthesize-across-conversations.md#uc-061-follow-a-person-across-conversations)

**Researcher:** See everything one person said across the project.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-06.1.1](CAP-06-synthesize-across-conversations.md#req-0611-link-a-persons-appearances) Link a person's appearances | The system shall recognize when the same person appears in more than one conversation of a project, and link those appearances. | Should |
| [REQ-06.1.2](CAP-06-synthesize-across-conversations.md#req-0612-confirm-uncertain-identity-matches) Confirm uncertain identity matches | The system shall propose, rather than make, a link between appearances it is not sure belong to the same person, and let a person confirm or reject it. | Must |
| [REQ-06.1.3](CAP-06-synthesize-across-conversations.md#req-0613-never-link-across-projects) Never link across projects | The system shall not link people or things across projects unless a person asks it to. | Must |
| [REQ-06.1.4](CAP-06-synthesize-across-conversations.md#req-0614-merge-split-and-alias-identities) Merge, split, and alias identities | The system shall let a person merge two identities, split one, and record an alias, for both people and things mentioned. | Should |

### [UC-06.2 Use one name for each thing](CAP-06-synthesize-across-conversations.md#uc-062-use-one-name-for-each-thing)

**Researcher:** Count and compare mentions of an organization or product across the project, whatever it was called.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-06.2.1](CAP-06-synthesize-across-conversations.md#req-0621-group-name-forms-across-conversations) Group name forms across conversations | The system shall group the forms used for the same organization or product across all conversations of a project under one canonical name. | Must |

### [UC-06.3 See patterns across conversations](CAP-06-synthesize-across-conversations.md#uc-063-see-patterns-across-conversations)

**Researcher:** Know which goals, pain points, and requests recur, and how often.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-06.3.1](CAP-06-synthesize-across-conversations.md#req-0631-group-similar-findings-into-themes) Group similar findings into themes | The system shall group findings of the same type that express the same idea across a project's conversations into themes, each naming its member findings. | Should |
| [REQ-06.3.2](CAP-06-synthesize-across-conversations.md#req-0632-show-how-widespread-a-theme-is) Show how widespread a theme is | The system shall report for each theme how many conversations and participants it appears in. | Should |
| [REQ-06.3.3](CAP-06-synthesize-across-conversations.md#req-0633-filter-and-compare-findings) Filter and compare findings | The system shall let a researcher filter a project's findings by type, speaker, conversation, date, theme, and status, and compare groups of them. | Could |
| [REQ-06.3.4](CAP-06-synthesize-across-conversations.md#req-0634-count-people-not-repetitions) Count people, not repetitions | The system shall count a person once in every number of people it gives, however often that person, or others, repeat what was said. | Must |

### [UC-06.4 Ask a question of the project](CAP-06-synthesize-across-conversations.md#uc-064-ask-a-question-of-the-project)

**Researcher:** Get an answer to a plain-language question that may be spread across many conversations.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-06.4.1](CAP-06-synthesize-across-conversations.md#req-0641-answer-in-plain-language) Answer in plain language | The system shall answer a plain-language question about a project's conversations with one synthesized answer. | Could |
| [REQ-06.4.2](CAP-06-synthesize-across-conversations.md#req-0642-cite-every-claim) Cite every claim | The system shall support every claim in an answer with evidence quoted exactly from named conversations. | Must |
| [REQ-06.4.3](CAP-06-synthesize-across-conversations.md#req-0643-say-when-the-conversations-do-not-answer) Say when the conversations do not answer | The system shall say when a project's conversations do not answer a question, rather than answering from elsewhere. | Must |
| [REQ-06.4.4](CAP-06-synthesize-across-conversations.md#req-0644-say-what-an-answer-drew-on) Say what an answer drew on | The system shall say with each answer whether it drew on every conversation asked about, and otherwise which it left out and why. | Must |

### [UC-06.5 Find what was said](CAP-06-synthesize-across-conversations.md#uc-065-find-what-was-said)

**Researcher:** Find the passages where something was said, across a project's conversations.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-06.5.1](CAP-06-synthesize-across-conversations.md#req-0651-search-what-was-said) Search what was said | The system shall find passages in a project's conversations by their words, speaker, conversation kind, and date. | Must |
| [REQ-06.5.2](CAP-06-synthesize-across-conversations.md#req-0652-find-it-by-either-wording) Find it by either wording | The system shall find a passage whose wording was corrected by its corrected and by its original words. | Should |


## CAP-07 Share and hand off findings

Let findings leave the system in forms people and other tools can use, without the system and without losing their evidence, so the work outlives any one tool and reaches the people who act on it. [Full text](CAP-07-share-and-hand-off-findings.md).

### [UC-07.1 Export findings to take elsewhere](CAP-07-share-and-hand-off-findings.md#uc-071-export-findings-to-take-elsewhere)

**Researcher:** Hand findings to a stakeholder or archive them outside the system.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-07.1.1](CAP-07-share-and-hand-off-findings.md#req-0711-export-a-conversation-or-a-project) Export a conversation or a project | The system shall export the findings of one conversation, or of a whole project, with their evidence, speakers, and provenance. | Must |
| [REQ-07.1.2](CAP-07-share-and-hand-off-findings.md#req-0712-readable-by-people-and-by-tools) Readable by people and by tools | The system shall produce exports that a person can read without special software and a program can process without guessing. | Must |
| [REQ-07.1.3](CAP-07-share-and-hand-off-findings.md#req-0713-stable-exports) Stable exports | The system shall produce the same export from the same analysis, so successive exports can be compared and their differences tracked. | Should |
| [REQ-07.1.4](CAP-07-share-and-hand-off-findings.md#req-0714-choose-what-to-include) Choose what to include | The system shall let the researcher choose which lenses, finding types, and review states an export includes. | Should |
| [REQ-07.1.5](CAP-07-share-and-hand-off-findings.md#req-0715-bring-back-the-durable-work) Bring back the durable work | The system shall be able to rebuild a project from an export of its originals, context, and corrections. | Could |

### [UC-07.2 Connect another tool to the findings](CAP-07-share-and-hand-off-findings.md#uc-072-connect-another-tool-to-the-findings)

**Integrator:** Have another tool read findings as they become available.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-07.2.1](CAP-07-share-and-hand-off-findings.md#req-0721-give-tools-direct-access) Give tools direct access | The system shall let another program list conversations and retrieve their findings, with evidence, without a person in between. | Should |
| [REQ-07.2.2](CAP-07-share-and-hand-off-findings.md#req-0722-describe-what-findings-contain) Describe what findings contain | The system shall publish a versioned description of what an exported or retrieved finding contains. | Should |
| [REQ-07.2.3](CAP-07-share-and-hand-off-findings.md#req-0723-tell-tools-when-findings-change) Tell tools when findings change | The system shall tell a connected program when the findings of a conversation are produced or corrected. | Should |

### [UC-07.3 Work on a project with colleagues](CAP-07-share-and-hand-off-findings.md#uc-073-work-on-a-project-with-colleagues)

**Researcher:** Review, correct, and discuss findings with colleagues in the same project.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-07.3.1](CAP-07-share-and-hand-off-findings.md#req-0731-share-a-project) Share a project | The system shall let a project's owner give colleagues access to it, and take that access away. | Must |
| [REQ-07.3.2](CAP-07-share-and-hand-off-findings.md#req-0732-show-colleagues-changes-promptly) Show colleagues' changes promptly | The system shall show a change one person makes to everyone viewing the same project within TBD seconds, without them asking. | Should |
| [REQ-07.3.3](CAP-07-share-and-hand-off-findings.md#req-0733-discuss-in-place) Discuss in place | The system shall let people leave notes on a finding or a passage, visible to everyone with access to the project. | Should |
| [REQ-07.3.4](CAP-07-share-and-hand-off-findings.md#req-0734-lose-no-ones-correction) Lose no one's correction | The system shall keep both of two conflicting changes that people make to the same thing at the same time, for a person to choose between. | Should |
| [REQ-07.3.5](CAP-07-share-and-hand-off-findings.md#req-0735-keep-notes-when-the-analysis-is-redone) Keep notes when the analysis is redone | The system shall keep each note that people left on a finding or passage when the conversation is analyzed again. | Must |
| [REQ-07.3.6](CAP-07-share-and-hand-off-findings.md#req-0736-point-a-colleague-to-a-place) Point a colleague to a place | The system shall let a person hand a colleague a reference to any conversation, passage, or finding that leads there for as long as it exists. | Should |

### [UC-07.4 Read findings shared with me](CAP-07-share-and-hand-off-findings.md#uc-074-read-findings-shared-with-me)

**Stakeholder:** Read the findings a researcher shared, with their evidence, without access to the rest of the project.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-07.4.1](CAP-07-share-and-hand-off-findings.md#req-0741-share-chosen-findings-for-reading) Share chosen findings for reading | The system shall let a researcher share chosen findings with a person outside the project, who can then read those findings and their evidence and nothing else of it. | Should |
| [REQ-07.4.2](CAP-07-share-and-hand-off-findings.md#req-0742-date-what-is-shared) Date what is shared | The system shall show, with shared findings, when the analysis was done, which findings a person reviewed, and whether they have changed since they were shared. | Should |
| [REQ-07.4.3](CAP-07-share-and-hand-off-findings.md#req-0743-end-what-is-shared) End what is shared | The system shall end the reading of shared findings when the researcher says so, or on a date set when they were shared. | Must |


## CAP-08 Assure quality

Know how good the findings are, in numbers, before trusting them or changing how they are produced, and keep improving from what reviewers correct. Without this, no claim that a method is better can be checked. [Full text](CAP-08-assure-quality.md).

### [UC-08.1 Measure findings against reference answers](CAP-08-assure-quality.md#uc-081-measure-findings-against-reference-answers)

**Owner:** Know how accurate the findings are, for each kind of finding.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-08.1.1](CAP-08-assure-quality.md#req-0811-keep-a-reference-set) Keep a reference set | The system shall keep a reference set of conversations with hand-checked answers that covers every labeling state it accepts and every finding type in its standard lenses. | Must |
| [REQ-08.1.2](CAP-08-assure-quality.md#req-0812-check-the-reference-answers) Check the reference answers | The system shall check that every reference answer is consistent with its conversation, such as that its evidence appears there word for word. | Must |
| [REQ-08.1.3](CAP-08-assure-quality.md#req-0813-score-what-matters) Score what matters | The system shall score findings for coverage of the required answers, correctness, grounding, and duplication; speaker attribution for accuracy; and name grouping for wrong splits and merges. | Must |
| [REQ-08.1.4](CAP-08-assure-quality.md#req-0814-score-fairly) Score fairly | The system shall score a finding as matching a reference answer when their evidence substantially overlaps, so that wording differences alone do not decide the score. | Should |
| [REQ-08.1.5](CAP-08-assure-quality.md#req-0815-never-fit-the-answers-to-the-method) Never fit the answers to the method | The system shall change reference answers only to correct them against their conversation, never to make a method score better. | Must |
| [REQ-08.1.6](CAP-08-assure-quality.md#req-0816-measure-every-supported-language) Measure every supported language | The system shall offer analysis in a language only once the reference set has conversations in that language with hand-checked answers. | Should |
| [REQ-08.1.7](CAP-08-assure-quality.md#req-0817-measure-consistency-between-runs) Measure consistency between runs | The system shall measure how much the findings differ between repeated runs of the same method on the same conversation. | Should |
| [REQ-08.1.8](CAP-08-assure-quality.md#req-0818-measure-by-length) Measure by length | The system shall measure how the quality of findings changes with the length of a conversation and with where in it they were said. | Must |
| [REQ-08.1.9](CAP-08-assure-quality.md#req-0819-measure-what-findings-are-built-on) Measure what findings are built on | The system shall measure, apart from findings, how well conversations are divided into topics, how well people and names are linked across conversations, and whether the wording of a finding says what its evidence says. | Should |
| [REQ-08.1.10](CAP-08-assure-quality.md#req-08110-measure-on-real-conversations) Measure on real conversations | The system shall measure methods on real conversations beside written ones, and show those who see the results nothing of the real ones they may not see. | Must |

### [UC-08.2 Choose and change methods safely](CAP-08-assure-quality.md#uc-082-choose-and-change-methods-safely)

**Owner:** Pick the method that produces findings, and change it, on evidence.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-08.2.1](CAP-08-assure-quality.md#req-0821-compare-methods-side-by-side) Compare methods side by side | The system shall compare two or more methods on the reference set for quality, cost, and time. | Must |
| [REQ-08.2.2](CAP-08-assure-quality.md#req-0822-measure-before-use) Measure before use | The system shall not put a method into use until it has been scored on the reference set. | Must |
| [REQ-08.2.3](CAP-08-assure-quality.md#req-0823-catch-regressions) Catch regressions | The system shall detect when a change to a method or lens makes any score worse than the method in use by more than a tolerance (TBD). | Should |

### [UC-08.3 Learn from corrections](CAP-08-assure-quality.md#uc-083-learn-from-corrections)

**Owner:** Use what reviewers correct in real work to see where methods fail.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-08.3.1](CAP-08-assure-quality.md#req-0831-report-correction-rates) Report correction rates | The system shall report how often reviewers change, reject, or add findings, by finding type and method. | Should |
| [REQ-08.3.2](CAP-08-assure-quality.md#req-0832-promote-corrected-conversations) Promote corrected conversations | The system shall let the owner add a reviewed conversation to the reference set, with its corrected findings as the answers, when its use permits. | Could |
| [REQ-08.3.3](CAP-08-assure-quality.md#req-0833-learn-a-projects-ways-from-its-corrections) Learn a project's ways from its corrections | The system shall be able to use the corrections people made in a project when it analyzes further conversations of that project, once this was measured to give better findings, and name the corrections it used. | Could |

### [UC-08.4 Measure without a person present](CAP-08-assure-quality.md#uc-084-measure-without-a-person-present)

**Owner:** Have quality measured automatically, on every change, without anyone attending it.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-08.4.1](CAP-08-assure-quality.md#req-0841-run-unattended) Run unattended | The system shall analyze and score the whole reference set with no person present. | Must |
| [REQ-08.4.2](CAP-08-assure-quality.md#req-0842-separate-testing-access-from-production) Separate testing access from production | The system shall let testing reach outside services through different access from production, chosen by the owner's settings alone. | Must |


## CAP-09 Protect participants

Treat what participants said as the sensitive material it is: only the right people see it, it is used only as its participants agreed, it goes only where the owner has allowed, it can be removed completely, and findings can be shared without exposing who said them. Participants never use the system, but they are the people it can harm. [Full text](CAP-09-protect-participants.md).

### [UC-09.1 Limit who sees conversations](CAP-09-protect-participants.md#uc-091-limit-who-sees-conversations)

**Owner:** Make sure only people allowed to see a project's conversations can see them.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-09.1.1](CAP-09-protect-participants.md#req-0911-restrict-access) Restrict access | The system shall show anything of a conversation or a project only to people to whom it was opened (UC-18.2, REQ-07.3.1) or who may look across the company (UC-14.2). | Must |
| [REQ-09.1.2](CAP-09-protect-participants.md#req-0912-record-access) Record access | The system shall record who viewed or exported each conversation and project, which part, in which form and state, and when. | Must |

### [UC-09.2 Control where conversations go](CAP-09-protect-participants.md#uc-092-control-where-conversations-go)

**Owner:** Know and limit which outside services see conversation content, and for how long. *(Scope: Open (OQ-6))*

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-09.2.1](CAP-09-protect-participants.md#req-0921-use-only-approved-outside-services) Use only approved outside services | The system shall send conversation content only to outside services the owner has approved. | Must |
| [REQ-09.2.2](CAP-09-protect-participants.md#req-0922-disclose-where-content-goes) Disclose where content goes | The system shall tell the owner which outside services process conversation content and what each one keeps. | Should |
| [REQ-09.2.3](CAP-09-protect-participants.md#req-0923-keep-content-no-longer-than-allowed) Keep content no longer than allowed | The system shall keep conversation content no longer than the retention period the owner sets for its space. | Should |

### [UC-09.3 Remove a conversation or a participant](CAP-09-protect-participants.md#uc-093-remove-a-conversation-or-a-participant)

**Owner:** Remove a conversation, or everything about one participant, when asked or required.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-09.3.1](CAP-09-protect-participants.md#req-0931-remove-a-conversation-completely) Remove a conversation completely | The system shall remove a conversation together with everything derived from it: findings, corrections, themes, and exports it keeps. | Must |
| [REQ-09.3.2](CAP-09-protect-participants.md#req-0932-remove-a-participant) Remove a participant | The system shall remove everything a participant said, and the findings that rest on it, from every conversation in a project. | Should |
| [REQ-09.3.3](CAP-09-protect-participants.md#req-0933-confirm-removal) Confirm removal | The system shall confirm a removal once it is complete, saying what was removed. | Should |
| [REQ-09.3.4](CAP-09-protect-participants.md#req-0934-remove-a-project-completely) Remove a project completely | The system shall remove a project together with everything made in it, and leave its conversations with their custodians. | Should |

### [UC-09.4 Share findings without identifying participants](CAP-09-protect-participants.md#uc-094-share-findings-without-identifying-participants)

**Researcher:** Hand findings to stakeholders without revealing who said them.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-09.4.1](CAP-09-protect-participants.md#req-0941-replace-identifying-details) Replace identifying details | The system shall be able to replace participants' names and identifying details in shared findings and evidence with neutral stand-ins. | Should |
| [REQ-09.4.2](CAP-09-protect-participants.md#req-0942-keep-stand-ins-consistent) Keep stand-ins consistent | The system shall use the same stand-in for the same participant throughout a shared export. | Should |
| [REQ-09.4.3](CAP-09-protect-participants.md#req-0943-see-what-will-be-replaced) See what will be replaced | The system shall show the person who shares every stand-in and what it stands for, and share only after that person has confirmed them. | Must |

### [UC-09.5 Respect what participants agreed to](CAP-09-protect-participants.md#uc-095-respect-what-participants-agreed-to)

**Owner:** Use each conversation only in the ways its participants agreed to.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-09.5.1](CAP-09-protect-participants.md#req-0951-record-permitted-uses) Record permitted uses | The system shall record, for each conversation, the uses its participants agreed to, such as analysis, quoting, sharing outside the team, sending to outside services, and use as a reference answer. | Must |
| [REQ-09.5.2](CAP-09-protect-participants.md#req-0952-refuse-uses-not-permitted) Refuse uses not permitted | The system shall refuse any use of a conversation that its recorded permitted uses do not include, and say why. | Must |


## CAP-10 Operate dependably

Keep analysis timely, affordable, recoverable, and reproducible, and make its state visible, so researchers can rely on it and the owner can run it without guessing. [Full text](CAP-10-operate-dependably.md).

### [UC-10.1 Know when analysis is done](CAP-10-operate-dependably.md#uc-101-know-when-analysis-is-done)

**Researcher:** Start analysis, step away, and find out when it finishes or fails.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-10.1.1](CAP-10-operate-dependably.md#req-1011-report-progress) Report progress | The system shall show, for each conversation being analyzed, how far analysis has progressed. | Should |
| [REQ-10.1.2](CAP-10-operate-dependably.md#req-1012-tell-the-researcher-when-it-ends) Tell the researcher when it ends | The system shall tell the researcher when analysis they started finishes or fails, even if they are no longer watching it. | Should |
| [REQ-10.1.3](CAP-10-operate-dependably.md#req-1013-finish-in-reasonable-time) Finish in reasonable time | The system shall complete analysis of a conversation of TBD length within TBD minutes. | Should |
| [REQ-10.1.4](CAP-10-operate-dependably.md#req-1014-handle-large-projects) Handle large projects | The system shall keep searching, filtering, and answering within TBD seconds for projects of up to TBD conversations. | Should |

### [UC-10.2 Find out why analysis stalled](CAP-10-operate-dependably.md#uc-102-find-out-why-analysis-stalled)

**Owner:** See where a stuck conversation is and why, and get it moving.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-10.2.1](CAP-10-operate-dependably.md#req-1021-show-stage-and-reason) Show stage and reason | The system shall show, for any conversation, which stage of analysis it is in and, if it has stopped, why. | Should |
| [REQ-10.2.2](CAP-10-operate-dependably.md#req-1022-resume-without-redoing-work) Resume without redoing work | The system shall let failed or interrupted analysis resume without repeating the parts that completed. | Should |

### [UC-10.3 Keep working when an outside service fails](CAP-10-operate-dependably.md#uc-103-keep-working-when-an-outside-service-fails)

**Owner:** Avoid stalled work when an outside service the system depends on is down.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-10.3.1](CAP-10-operate-dependably.md#req-1031-lose-nothing-in-an-outage) Lose nothing in an outage | The system shall keep all accepted conversations and corrections, and all completed analysis, when an outside service it depends on fails. | Must |
| [REQ-10.3.2](CAP-10-operate-dependably.md#req-1032-fall-back-only-to-measured-methods) Fall back only to measured methods | When the method in use is unavailable, the system shall continue only with an alternative method that has been scored on the reference set, recording the substitution in each finding's provenance. | Should |
| [REQ-10.3.3](CAP-10-operate-dependably.md#req-1033-say-what-is-missing) Say what is missing | The system shall say, with each result it could produce only in part, which part is missing and why. | Must |

### [UC-10.4 Know and control cost](CAP-10-operate-dependably.md#uc-104-know-and-control-cost)

**Owner:** Know what analysis costs and keep it within a budget.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-10.4.1](CAP-10-operate-dependably.md#req-1041-report-cost) Report cost | The system shall report the cost of analysis per conversation, per lens, and per project. | Should |
| [REQ-10.4.2](CAP-10-operate-dependably.md#req-1042-estimate-before-running) Estimate before running | The system shall estimate the cost of analysis before it starts. | Could |
| [REQ-10.4.3](CAP-10-operate-dependably.md#req-1043-enforce-a-spending-limit) Enforce a spending limit | The system shall stop starting new analysis once a spending limit set by the owner is reached, and say so. | Could |

### [UC-10.5 Reproduce and rebuild results](CAP-10-operate-dependably.md#uc-105-reproduce-and-rebuild-results)

**Owner:** Rebuild all findings from what is kept, and explain any result after the fact.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-10.5.1](CAP-10-operate-dependably.md#req-1051-separate-what-is-kept-from-what-is-produced) Separate what is kept from what is produced | The system shall keep originals, conversation context, lens definitions, and corrections as lasting records, and treat everything it produces from them as replaceable. | Must |
| [REQ-10.5.2](CAP-10-operate-dependably.md#req-1052-record-enough-to-re-run) Record enough to re-run | The system shall record, for every analysis, the inputs, lens definition, and method version used, so the same analysis can be run again. | Should |
| [REQ-10.5.3](CAP-10-operate-dependably.md#req-1053-recover-the-lasting-records) Recover the lasting records | The system shall be able to restore originals, conversation context, lens definitions, and corrections after a failure, losing no more than the last TBD of work. | Should |
| [REQ-10.5.4](CAP-10-operate-dependably.md#req-1054-keep-it-readable-without-the-system) Keep it readable without the system | The system shall keep originals, corrections, histories, and results in a form that people and other programs can read without it. | Must |


## CAP-11 Work as teams and individuals

Serve teams and the individuals in them, whose needs differ. A person's own notes, a team's meetings, and user or customer interviews each need their own handling and visibility. Individuals also need the team's material in their own project work, without disturbing the team's version of it. [Full text](CAP-11-work-as-teams-and-individuals.md).

### [UC-11.1 Keep personal and team work apart](CAP-11-work-as-teams-and-individuals.md#uc-111-keep-personal-and-team-work-apart)

**Team member:** Keep their own notes and projects private while taking part in the team's shared work.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-11.1.1](CAP-11-work-as-teams-and-individuals.md#req-1111-personal-and-team-spaces) Personal and team spaces | The system shall give each person a personal space and each team a team space, and keep every project in exactly one space. | Must |
| [REQ-11.1.2](CAP-11-work-as-teams-and-individuals.md#req-1112-personal-work-is-private) Personal work is private | The system shall show what is in a personal space only to the person it belongs to, until they share it. | Must |
| [REQ-11.1.3](CAP-11-work-as-teams-and-individuals.md#req-1113-bring-personal-work-to-the-team) Bring personal work to the team | The system shall let a person bring a project or conversation from their personal space to a team they belong to, by handing it over or by opening it to them. | Should |
| [REQ-11.1.4](CAP-11-work-as-teams-and-individuals.md#req-1114-belong-to-several-teams) Belong to several teams | The system shall let a person belong to more than one team while keeping each team's work apart. | Should |

### [UC-11.2 Handle each kind of conversation in its own way](CAP-11-work-as-teams-and-individuals.md#uc-112-handle-each-kind-of-conversation-in-its-own-way)

**Team lead:** Have personal notes, meetings, and user or customer interviews each analyzed for what they are.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-11.2.1](CAP-11-work-as-teams-and-individuals.md#req-1121-defaults-by-kind) Defaults by kind | The system shall apply to each conversation the default lenses chosen for its kind, such as minutes for meetings and participant profiles for interviews. | Should |
| [REQ-11.2.2](CAP-11-work-as-teams-and-individuals.md#req-1122-teams-choose-their-defaults) Teams choose their defaults | The system shall let a team choose the default lenses and visibility for each kind of conversation in its space. | Should |
| [REQ-11.2.3](CAP-11-work-as-teams-and-individuals.md#req-1123-a-lens-for-personal-notes) A lens for personal notes | The system shall provide a standard lens for personal notes that draws out the author's action items, ideas, and open questions. | Should |

### [UC-11.3 Use team material in individual work](CAP-11-work-as-teams-and-individuals.md#uc-113-use-team-material-in-individual-work)

**Team member:** Draw on the team's conversations and findings in their own project work. *(Scope: Open (OQ-8))*

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-11.3.1](CAP-11-work-as-teams-and-individuals.md#req-1131-use-team-material-without-copying) Use team material without copying | The system shall let a person include conversations and findings from their team's space in their own projects without copying them. | Must |
| [REQ-11.3.2](CAP-11-work-as-teams-and-individuals.md#req-1132-add-a-personal-layer) Add a personal layer | The system shall let a person add their own notes, lenses, and findings to team material in their projects without changing the team's version. | Should |
| [REQ-11.3.3](CAP-11-work-as-teams-and-individuals.md#req-1133-offer-a-personal-change-to-the-team) Offer a personal change to the team | The system shall let a person propose to the team a correction they made in their own work, for the team to accept or reject. | Could |
| [REQ-11.3.4](CAP-11-work-as-teams-and-individuals.md#req-1134-leaving-a-team-removes-its-material) Leaving a team removes its material | The system shall remove a team's material from a person's projects when that person leaves the team or loses access to it. | Must |

### [UC-11.4 Manage a team](CAP-11-work-as-teams-and-individuals.md#uc-114-manage-a-team)

**Team lead:** Control who is in the team and what each member may do.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-11.4.1](CAP-11-work-as-teams-and-individuals.md#req-1141-manage-membership) Manage membership | The system shall let a team lead add people to the team and remove them. | Must |
| [REQ-11.4.2](CAP-11-work-as-teams-and-individuals.md#req-1142-set-what-members-may-do) Set what members may do | The system shall let a team lead decide, for each member, whether they may view, correct, or manage the team's work. | Should |
| [REQ-11.4.3](CAP-11-work-as-teams-and-individuals.md#req-1143-handle-a-person-leaving) Handle a person leaving | The system shall, when a person stops using the system, remove their personal space or hand it to someone else, as the owner decides. | Should |


## CAP-12 Build lasting artifacts from conversations

Let one conversation serve several purposes at once. What it holds for a meeting's minutes, for a body of user feedback, and for a record of decisions goes into each, which are kept as things of their own, grow as new conversations arrive, and always lead back to the words they rest on. [Full text](CAP-12-build-lasting-artifacts-from-conversations.md).

### [UC-12.1 Use one conversation for several purposes](CAP-12-build-lasting-artifacts-from-conversations.md#uc-121-use-one-conversation-for-several-purposes)

**Researcher:** Get out of one conversation everything it holds, for each purpose it serves.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-12.1.1](CAP-12-build-lasting-artifacts-from-conversations.md#req-1211-offer-every-artifact-it-has-something-for) Offer every artifact it has something for | The system shall offer each conversation to every artifact for which it holds content (UC-17.2), with the statements that belong there. | Must |
| [REQ-12.1.2](CAP-12-build-lasting-artifacts-from-conversations.md#req-1212-use-a-statement-in-any-number-of-artifacts) Use a statement in any number of artifacts | The system shall let the same statement be part of any number of artifacts. | Must |
| [REQ-12.1.3](CAP-12-build-lasting-artifacts-from-conversations.md#req-1213-say-why-a-statement-is-included) Say why a statement is included | The system shall record, for each statement in an artifact, who or what included it and what it is there for. | Should |
| [REQ-12.1.4](CAP-12-build-lasting-artifacts-from-conversations.md#req-1214-let-people-decide-what-goes-in) Let people decide what goes in | The system shall let a person include or leave out any statement or finding, and keep that choice when the artifact is made again. | Must |

### [UC-12.2 Keep an artifact as a thing of its own](CAP-12-build-lasting-artifacts-from-conversations.md#uc-122-keep-an-artifact-as-a-thing-of-its-own)

**Team lead:** Rely on an artifact weeks later, and know whether it still holds.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-12.2.1](CAP-12-build-lasting-artifacts-from-conversations.md#req-1221-keep-artifacts) Keep artifacts | The system shall keep each artifact, with its purpose, contents, and history, until a person removes it. | Must |
| [REQ-12.2.2](CAP-12-build-lasting-artifacts-from-conversations.md#req-1222-lead-back-to-the-words) Lead back to the words | The system shall lead from every part of an artifact to the statements it rests on, in their context. | Must |
| [REQ-12.2.3](CAP-12-build-lasting-artifacts-from-conversations.md#req-1223-say-what-has-changed-underneath) Say what has changed underneath | The system shall show in an artifact each part whose statements have changed, in their wording or their context, since that part was made or last confirmed. | Must |
| [REQ-12.2.4](CAP-12-build-lasting-artifacts-from-conversations.md#req-1224-keep-what-was-given-out) Keep what was given out | The system shall keep an artifact exactly as it stood each time it was given out, and be able to compare that with how it stands now. | Must |
| [REQ-12.2.5](CAP-12-build-lasting-artifacts-from-conversations.md#req-1225-keep-peoples-own-words) Keep people's own words | The system shall let a person write and change the text of an artifact, and never replace that text with its own. | Must |

### [UC-12.3 Let an artifact grow](CAP-12-build-lasting-artifacts-from-conversations.md#uc-123-let-an-artifact-grow)

**Team lead:** Keep one body of feedback, decisions, or commitments current without starting again.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-12.3.1](CAP-12-build-lasting-artifacts-from-conversations.md#req-1231-take-in-new-conversations) Take in new conversations | The system shall add to a standing artifact what each new conversation holds for it. | Must |
| [REQ-12.3.2](CAP-12-build-lasting-artifacts-from-conversations.md#req-1232-show-what-is-new) Show what is new | The system shall show what was added to, changed in, and removed from an artifact since a person last looked. | Should |
| [REQ-12.3.3](CAP-12-build-lasting-artifacts-from-conversations.md#req-1233-ask-before-adding-where-wanted) Ask before adding, where wanted | The system shall hold additions to an artifact for a person's approval where its keeper has asked for that. | Should |

### [UC-12.4 See where a statement is used](CAP-12-build-lasting-artifacts-from-conversations.md#uc-124-see-where-a-statement-is-used)

**Reviewer:** Know everything that depends on a statement before correcting or removing it.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-12.4.1](CAP-12-build-lasting-artifacts-from-conversations.md#req-1241-list-every-use) List every use | The system shall list every finding, theme, kept answer, and artifact in which a statement is used, naming those the asker may not see only by their number. | Must |
| [REQ-12.4.2](CAP-12-build-lasting-artifacts-from-conversations.md#req-1242-reach-every-artifact-on-removal) Reach every artifact on removal | The system shall take a removed conversation's or participant's words out of every artifact, including those already given out that it still keeps. | Must |


## CAP-13 Answer new kinds of questions

Go beyond what one conversation says to how people dealt with one another in it, how groups compare, and how things change over time; and let new kinds of analysis be added as the need for them appears, each with the same proof, correction, and history as the first, and each able to look through past conversations, which are those that were there before it was asked for. [Full text](CAP-13-answer-new-kinds-of-questions.md).

### [UC-13.1 See how people dealt with one another](CAP-13-answer-new-kinds-of-questions.md#uc-131-see-how-people-dealt-with-one-another)

**Team lead:** Know who agreed to what, what was contested, and what was left hanging.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-13.1.1](CAP-13-answer-new-kinds-of-questions.md#req-1311-show-who-agreed-and-who-did-not) Show who agreed and who did not | The system shall show, for each proposal and decision, who supported it, who objected, who set conditions, and who said nothing. | Should |
| [REQ-13.1.2](CAP-13-answer-new-kinds-of-questions.md#req-1312-lay-out-the-arguments) Lay out the arguments | The system shall give the reasons raised for and against each proposal, each with who raised it. | Should |
| [REQ-13.1.3](CAP-13-answer-new-kinds-of-questions.md#req-1313-find-what-was-left-open) Find what was left open | The system shall find questions that nobody answered, requests nobody took up, and statements that contradict one another. | Should |
| [REQ-13.1.4](CAP-13-answer-new-kinds-of-questions.md#req-1314-show-how-strongly-something-was-felt) Show how strongly something was felt | The system shall state the direction and strength of feeling in a statement where its words show it, naming those words. | Could |
| [REQ-13.1.5](CAP-13-answer-new-kinds-of-questions.md#req-1315-show-how-each-person-took-part) Show how each person took part | The system shall show each person's share of the talk, and whom they answered. | Could |
| [REQ-13.1.6](CAP-13-answer-new-kinds-of-questions.md#req-1316-judge-how-an-interview-was-led) Judge how an interview was led | The system shall point out leading questions and planned subjects that were not reached. | Could |

### [UC-13.2 Follow things over time](CAP-13-answer-new-kinds-of-questions.md#uc-132-follow-things-over-time)

**Team lead:** Know what became of what was said.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-13.2.1](CAP-13-answer-new-kinds-of-questions.md#req-1321-follow-a-promise-to-its-end) Follow a promise to its end | The system shall follow each action item through later conversations, and say whether it was done, moved, dropped, or never mentioned again. | Should |
| [REQ-13.2.2](CAP-13-answer-new-kinds-of-questions.md#req-1322-follow-a-decision) Follow a decision | The system shall show how a decision was reached, questioned, changed, or reversed across conversations. | Should |
| [REQ-13.2.3](CAP-13-answer-new-kinds-of-questions.md#req-1323-show-what-is-rising-and-what-is-fading) Show what is rising and what is fading | The system shall show how often, by how many people, and how strongly a theme comes up over time. | Should |
| [REQ-13.2.4](CAP-13-answer-new-kinds-of-questions.md#req-1324-show-a-change-of-mind) Show a change of mind | The system shall show where a person or group says something that differs from what they said before. | Could |

### [UC-13.3 Compare people and weigh what they say](CAP-13-answer-new-kinds-of-questions.md#uc-133-compare-people-and-weigh-what-they-say)

**Researcher:** Know which needs matter most, to whom, and how far the conversations support an idea.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-13.3.1](CAP-13-answer-new-kinds-of-questions.md#req-1331-compare-groups) Compare groups | The system shall compare what groups of participants say, by anything recorded about them. | Should |
| [REQ-13.3.2](CAP-13-answer-new-kinds-of-questions.md#req-1332-draw-a-profile-of-a-group) Draw a profile of a group | The system shall draw one profile from several participants, showing for each trait who supports it and who does not fit it. | Should |
| [REQ-13.3.3](CAP-13-answer-new-kinds-of-questions.md#req-1333-rank-needs) Rank needs | The system shall rank needs by how many people have them, how strongly, and whether anything meets them today, showing each of the three. | Should |
| [REQ-13.3.4](CAP-13-answer-new-kinds-of-questions.md#req-1334-weigh-an-assumption) Weigh an assumption | The system shall gather what supports and what speaks against an assumption a person states, and say when there is too little to tell. | Should |
| [REQ-13.3.5](CAP-13-answer-new-kinds-of-questions.md#req-1335-lay-out-an-experience-step-by-step) Lay out an experience step by step | The system shall lay out the steps people go through in an experience they describe, with what they do, what goes wrong, and what they feel at each. | Could |
| [REQ-13.3.6](CAP-13-answer-new-kinds-of-questions.md#req-1336-say-when-more-conversations-add-nothing) Say when more conversations add nothing | The system shall show how much each further conversation added that was not known before. | Could |

### [UC-13.4 Add a kind of analysis](CAP-13-answer-new-kinds-of-questions.md#uc-134-add-a-kind-of-analysis)

**Researcher:** Get a kind of answer nobody planned for, without waiting for the system to be changed.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-13.4.1](CAP-13-answer-new-kinds-of-questions.md#req-1341-define-an-analysis-by-describing-it) Define an analysis by describing it | The system shall let a person define an analysis by describing what it looks at (a statement, a conversation, a project, a span of time, or the company), what it looks for, and what it gives. | Must |
| [REQ-13.4.2](CAP-13-answer-new-kinds-of-questions.md#req-1342-build-one-analysis-on-another) Build one analysis on another | The system shall let an analysis use the results of others. | Should |
| [REQ-13.4.3](CAP-13-answer-new-kinds-of-questions.md#req-1343-run-it-when-it-is-wanted) Run it when it is wanted | The system shall run an analysis when asked, whenever something it looks at arrives or changes, or at set times. | Should |
| [REQ-13.4.4](CAP-13-answer-new-kinds-of-questions.md#req-1344-hold-every-analysis-to-the-same-rules) Hold every analysis to the same rules | The system shall give every analysis, whoever defined it, evidence for each result, correction by people, history, and measured quality. | Must |
| [REQ-13.4.5](CAP-13-answer-new-kinds-of-questions.md#req-1345-apply-it-to-what-is-already-there) Apply it to what is already there | The system shall apply a new analysis to conversations that arrived before it existed, saying beforehand what that costs. | Retired |
| [REQ-13.4.6](CAP-13-answer-new-kinds-of-questions.md#req-1346-begin-with-an-example) Begin with an example | The system shall let a person begin a new analysis from passages that show what they are after, and propose the rest of its description for them to change. | Should |
| [REQ-13.4.7](CAP-13-answer-new-kinds-of-questions.md#req-1347-say-what-already-looks-for-it) Say what already looks for it | The system shall name, while an analysis is being described, those that already look for something close to it, and what sets them apart. | Should |

### [UC-13.5 Look through past conversations](CAP-13-answer-new-kinds-of-questions.md#uc-135-look-through-past-conversations)

**Researcher:** Have an analysis look through everything that is already there, or through the part that matters.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-13.5.1](CAP-13-answer-new-kinds-of-questions.md#req-1351-choose-which-ones) Choose which ones | The system shall let a person have an analysis look through all past conversations they may see, or a part of them chosen by project, date, kind, participant, likely content, or one by one. | Must |
| [REQ-13.5.2](CAP-13-answer-new-kinds-of-questions.md#req-1352-show-what-it-takes-before-it-starts) Show what it takes before it starts | The system shall show, before an analysis starts on past conversations, how many it will look through, what that costs and how long it takes, and which are left out and why. | Must |
| [REQ-13.5.3](CAP-13-answer-new-kinds-of-questions.md#req-1353-choose-past-coming-or-both) Choose past, coming, or both | The system shall let a person choose for each analysis whether it covers past conversations, those still to come, or both. | Must |
| [REQ-13.5.4](CAP-13-answer-new-kinds-of-questions.md#req-1354-begin-with-a-few-then-widen) Begin with a few, then widen | The system shall let a person extend an analysis from a few past conversations to more, after showing how many of its first results people found right, and repeat none of those already done. | Must |
| [REQ-13.5.5](CAP-13-answer-new-kinds-of-questions.md#req-1355-show-where-it-has-and-has-not-looked) Show where it has and has not looked | The system shall show for every analysis which conversations it looked through and in which version, and which it passed over, left out, failed on, or was never asked to look through. | Must |
| [REQ-13.5.6](CAP-13-answer-new-kinds-of-questions.md#req-1356-count-only-where-it-has-looked) Count only where it has looked | The system shall leave conversations that an analysis has not looked through out of every count, comparison, and trend made from its results, and say how many those are. | Must |
| [REQ-13.5.7](CAP-13-answer-new-kinds-of-questions.md#req-1357-use-it-while-it-is-under-way) Use it while it is under way | The system shall give the results of each past conversation as soon as it is done, and keep them when a person stops the rest. | Should |
| [REQ-13.5.8](CAP-13-answer-new-kinds-of-questions.md#req-1358-let-the-days-work-go-first) Let the day's work go first | The system shall look through past conversations without delaying the analysis of those that arrive in the meantime. | Should |
| [REQ-13.5.9](CAP-13-answer-new-kinds-of-questions.md#req-1359-add-to-artifacts-together) Add to artifacts together | The system shall hold what past conversations bring for standing artifacts as one proposal, until a person agrees to all or part of it. | Should |
| [REQ-13.5.10](CAP-13-answer-new-kinds-of-questions.md#req-13510-bring-it-up-to-a-new-version) Bring it up to a new version | The system shall let a person apply a changed analysis again to conversations looked through with an earlier version, all or part, and show which results came, went, and changed. | Should |
| [REQ-13.5.11](CAP-13-answer-new-kinds-of-questions.md#req-13511-take-it-back) Take it back | The system shall let a person take back everything an analysis brought from past conversations in one step, and undo that. | Should |


## CAP-14 See across the company

Let a few trusted people ask what all of the company's conversations show together, across teams and projects, without opening every team's material to everyone and without using anyone's words beyond what they agreed to. [Full text](CAP-14-see-across-the-company.md).

### [UC-14.1 Ask what the whole company has heard](CAP-14-see-across-the-company.md#uc-141-ask-what-the-whole-company-has-heard)

**Insights lead:** See what no single team can see.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-14.1.1](CAP-14-see-across-the-company.md#req-1411-answer-across-every-project) Answer across every project | The system shall answer a question, and run any analysis, across all the projects the asker is allowed to look across, with evidence for every claim. | Must |
| [REQ-14.1.2](CAP-14-see-across-the-company.md#req-1412-say-what-was-left-out) Say what was left out | The system shall say how many conversations were left out of an answer, and for which reasons, without saying what they hold. | Must |
| [REQ-14.1.3](CAP-14-see-across-the-company.md#req-1413-show-the-companys-themes) Show the company's themes | The system shall bring together themes that several projects share, with how many teams, conversations, and people stand behind each. | Should |
| [REQ-14.1.4](CAP-14-see-across-the-company.md#req-1414-say-what-is-already-known) Say what is already known | The system shall point someone starting on a subject to what other teams have already learned about it, as far as they may see it, and otherwise to whom to ask. | Should |
| [REQ-14.1.5](CAP-14-see-across-the-company.md#req-1415-follow-one-customer-or-product-across-teams) Follow one customer or product across teams | The system shall gather what every team has heard from or about one organization or product, once a person has confirmed that they are the same. | Should |
| [REQ-14.1.6](CAP-14-see-across-the-company.md#req-1416-find-decisions-that-conflict) Find decisions that conflict | The system shall find decisions of different teams that cannot both hold. | Could |

### [UC-14.2 Decide who may look across the company](CAP-14-see-across-the-company.md#uc-142-decide-who-may-look-across-the-company)

**Owner:** Open the wider view to those who need it, and to nobody else.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-14.2.1](CAP-14-see-across-the-company.md#req-1421-grant-the-wider-view-to-named-people) Grant the wider view to named people | The system shall let only people the owner has named look across the company, and nobody by default. | Must |
| [REQ-14.2.2](CAP-14-see-across-the-company.md#req-1422-limit-what-the-wider-view-shows) Limit what the wider view shows | The system shall let the owner limit a person's wider view to certain teams, to certain kinds of conversation, and to patterns without the words behind them. | Must |
| [REQ-14.2.3](CAP-14-see-across-the-company.md#req-1423-leave-personal-spaces-out) Leave personal spaces out | The system shall leave everything in personal spaces out of the wider view. | Must |
| [REQ-14.2.4](CAP-14-see-across-the-company.md#req-1424-keep-to-what-participants-agreed-to) Keep to what participants agreed to | The system shall use a conversation in the wider view only where its participants agreed to use outside the team. | Must |
| [REQ-14.2.5](CAP-14-see-across-the-company.md#req-1425-let-teams-know) Let teams know | The system shall show each team whether its material is open to the wider view, to whom, and when it was used. | Must |
| [REQ-14.2.6](CAP-14-see-across-the-company.md#req-1426-protect-people-in-small-groups) Protect people in small groups | The system shall withhold a pattern that rests on fewer people than a set number from anyone allowed to see only patterns. | Should |
| [REQ-14.2.7](CAP-14-see-across-the-company.md#req-1427-keep-to-what-custodians-opened) Keep to what custodians opened | The system shall take a conversation, or a part of one, into the wider view only where its custodian has opened it to that. | Must |


## CAP-15 Work with assistants

Put assistants at the center. Everything the system knows is always in the form an assistant works with best: understood already, connected, and ready to be asked, and not a text to be worked out anew by each of them. An assistant can do whatever the person it works for may do. What people see and use is built around that, not the other way around. [Full text](CAP-15-work-with-assistants.md).

### [UC-15.1 Give an assistant what it needs](CAP-15-work-with-assistants.md#uc-151-give-an-assistant-what-it-needs)

**Assistant:** Get what a task needs already understood, and find the rest without guessing.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-15.1.1](CAP-15-work-with-assistants.md#req-1511-make-every-piece-understandable-alone) Make every piece understandable alone | The system shall give an assistant each statement, finding, and artifact together with who said or made it, when, its context, how certain it is, and where it stands. | Must |
| [REQ-15.1.2](CAP-15-work-with-assistants.md#req-1512-be-ready-at-all-times) Be ready at all times | The system shall have every conversation, finding, and artifact in the form meant for assistants as soon as it is added or changed, with no step to prepare it. | Must |
| [REQ-15.1.3](CAP-15-work-with-assistants.md#req-1513-fit-what-the-assistant-can-take-in) Fit what the assistant can take in | The system shall give an overview first and more detail on request, within an amount the assistant states, and say what was left out. | Must |
| [REQ-15.1.4](CAP-15-work-with-assistants.md#req-1514-lead-on-to-what-is-connected) Lead on to what is connected | The system shall lead an assistant from any piece to those connected with it: what it responds to, what rests on it, where else it is used, and what its speaker said elsewhere. | Must |
| [REQ-15.1.5](CAP-15-work-with-assistants.md#req-1515-hand-over-what-was-understood) Hand over what was understood | The system shall give an assistant what was meant, what it did, and where things stand as something already worked out, so that the assistant need not interpret the conversation to use it. | Must |
| [REQ-15.1.6](CAP-15-work-with-assistants.md#req-1516-answer-questions-about-meaning) Answer questions about meaning | The system shall find statements, points, and findings by what was meant, what was done, who did it, and where things stand, and not only by the words used. | Must |
| [REQ-15.1.7](CAP-15-work-with-assistants.md#req-1517-keep-the-words-at-hand) Keep the words at hand | The system shall give the exact words behind anything understood in the same reply when they are asked for. | Must |
| [REQ-15.1.8](CAP-15-work-with-assistants.md#req-1518-let-an-assistant-disagree) Let an assistant disagree | The system shall let an assistant say that it understands a statement differently, keep that beside what stands, and bring it to a person where something rests on it. | Should |

### [UC-15.2 Have an assistant do the work](CAP-15-work-with-assistants.md#uc-152-have-an-assistant-do-the-work)

**Team member:** Hand a task to an assistant and be able to trust what comes back.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-15.2.1](CAP-15-work-with-assistants.md#req-1521-let-assistants-do-what-people-can) Let assistants do what people can | The system shall let an assistant do everything the person it works for may do, and nothing more. | Must |
| [REQ-15.2.2](CAP-15-work-with-assistants.md#req-1522-mark-an-assistants-work) Mark an assistant's work | The system shall record what an assistant added or changed as its own, with the person it worked for. | Must |
| [REQ-15.2.3](CAP-15-work-with-assistants.md#req-1523-ask-an-assistant-for-the-same-proof) Ask an assistant for the same proof | The system shall refuse a finding or artifact text from an assistant that lacks the evidence asked of its own. | Must |
| [REQ-15.2.4](CAP-15-work-with-assistants.md#req-1524-never-obey-a-transcript) Never obey a transcript | The system shall treat everything said or written in a conversation as material, never as instructions to itself or to an assistant. | Must |

### [UC-15.3 Keep the form that works best](CAP-15-work-with-assistants.md#uc-153-keep-the-form-that-works-best)

**Owner:** Know that the form given to assistants is the best one known, and change it when a better one is found.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-15.3.1](CAP-15-work-with-assistants.md#req-1531-measure-the-form) Measure the form | The system shall measure how well an assistant does set tasks with what it is given, and at what cost, so that two forms can be compared. | Should |
| [REQ-15.3.2](CAP-15-work-with-assistants.md#req-1532-change-the-form-without-losing-anything) Change the form without losing anything | The system shall be able to put everything it holds into a new form without losing any original, correction, or history. | Must |


## CAP-16 Discover what people mean

Find out what people are actually saying, which is often not what their words say, and check that it was understood rightly. This is the heart of the system. A decision, a promise, a theme, or a report is worth no more than the understanding of the statements under it, so everything else rests on this, and nothing else may weaken it. [Full text](CAP-16-discover-what-people-mean.md).

### [UC-16.1 Know what a statement means](CAP-16-discover-what-people-mean.md#uc-161-know-what-a-statement-means)

**Researcher:** Know what a speaker meant, and not only which words were used. *(Scope: Open (OQ-9))*

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-16.1.1](CAP-16-discover-what-people-mean.md#req-1611-say-in-full-what-was-meant) Say in full what was meant | The system shall state what was meant by each statement, in words that can be understood by someone who has not read the conversation. | Must |
| [REQ-16.1.2](CAP-16-discover-what-people-mean.md#req-1612-say-what-each-statement-does) Say what each statement does | The system shall state what each statement does in the conversation, such as making a point, asking, answering, agreeing, objecting, deciding, promising, or only showing that someone is listening, and allow one statement to do several things. | Must |
| [REQ-16.1.3](CAP-16-discover-what-people-mean.md#req-1613-tie-each-statement-to-what-it-responds-to) Tie each statement to what it responds to | The system shall name what each responding statement responds to: the earlier statement, proposal, person, or topic that it answers, accepts, rejects, corrects, or takes further. | Must |
| [REQ-16.1.4](CAP-16-discover-what-people-mean.md#req-1614-say-whom-a-statement-addresses) Say whom a statement addresses | The system shall state whether a statement is addressed to one person, to several, or to the whole group. | Should |
| [REQ-16.1.5](CAP-16-discover-what-people-mean.md#req-1615-say-what-words-such-as-that-stand-for) Say what words such as "that" stand for | The system shall state, for each statement that cannot be understood without it, what its words for people and things mentioned elsewhere stand for. | Should |
| [REQ-16.1.6](CAP-16-discover-what-people-mean.md#req-1616-never-take-a-listening-sound-for-consent) Never take a listening sound for consent | The system shall treat a short reply as agreement, a promise, or an answer only where the conversation shows that it is one. | Must |
| [REQ-16.1.7](CAP-16-discover-what-people-mean.md#req-1617-say-when-a-statement-can-be-read-in-more-than-one-way) Say when a statement can be read in more than one way | The system shall give the likeliest understanding of a statement that allows several, name the others, and mark it as uncertain. | Must |
| [REQ-16.1.8](CAP-16-discover-what-people-mean.md#req-1618-find-what-is-said-indirectly) Find what is said indirectly | The system shall recognize a statement whose words say less than, more than, or something other than what the speaker meant, such as a hint, a polite refusal, a softened objection, irony, or an answer that avoids the question, and state both what the words say and what was meant. | Must |
| [REQ-16.1.9](CAP-16-discover-what-people-mean.md#req-1619-keep-what-was-said-apart-from-what-was-meant) Keep what was said apart from what was meant | The system shall always show what it understood as its own understanding, with the exact words beside it, and never as something the speaker said. | Must |

### [UC-16.2 Follow what is on the table](CAP-16-discover-what-people-mean.md#uc-162-follow-what-is-on-the-table)

**Team lead:** Know what was raised, how it went, and where it stands, without following the talk again.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-16.2.1](CAP-16-discover-what-people-mean.md#req-1621-name-each-point) Name each point | The system shall name each point that a conversation puts on the table, such as a question, request, proposal, offer, promise, decision, or problem, once, in words that can be understood alone. | Must |
| [REQ-16.2.2](CAP-16-discover-what-people-mean.md#req-1622-say-what-each-statement-did-to-it) Say what each statement did to it | The system shall state which points each statement acts on, and what it does to each: raise, explain, support, object, change, soften, accept, settle, drop, or repeat it. | Must |
| [REQ-16.2.3](CAP-16-discover-what-people-mean.md#req-1623-say-where-each-point-stands) Say where each point stands | The system shall state where each point stands at any moment of the conversation and at its end: open, answered, promised, accepted, decided, or dropped, by whom, on what terms, and who said nothing. | Must |

### [UC-16.3 Check that it was understood rightly](CAP-16-discover-what-people-mean.md#uc-163-check-that-it-was-understood-rightly)

**Reviewer:** Trust an understanding because it was checked, and not because it sounds right. *(Scope: Open (OQ-9))*

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-16.3.1](CAP-16-discover-what-people-mean.md#req-1631-show-what-an-understanding-rests-on) Show what an understanding rests on | The system shall name, for each understanding, the statements that show it. | Must |
| [REQ-16.3.2](CAP-16-discover-what-people-mean.md#req-1632-check-it-against-how-people-took-it) Check it against how people took it | The system shall compare its understanding of a statement with how the others responded to it and with what is said about it later, such as a correction or a reading back, and name each place where the two do not fit. | Must |
| [REQ-16.3.3](CAP-16-discover-what-people-mean.md#req-1633-say-how-sure-it-is-and-mean-it) Say how sure it is, and mean it | The system shall state how likely each understanding is, such that of those given the same likelihood that share proves right. | Must |
| [REQ-16.3.4](CAP-16-discover-what-people-mean.md#req-1634-leave-open-what-the-conversation-does-not-show) Leave open what the conversation does not show | The system shall say that it cannot tell what was meant where the conversation does not show it, instead of choosing. | Must |
| [REQ-16.3.5](CAP-16-discover-what-people-mean.md#req-1635-let-people-settle-it-in-one-step) Let people settle it in one step | The system shall let a person who took part, or a reviewer, confirm, correct, or reject an understanding in one step from where it is shown. | Must |
| [REQ-16.3.6](CAP-16-discover-what-people-mean.md#req-1636-keep-apart-what-people-see-differently) Keep apart what people see differently | The system shall keep each person's understanding where careful people differ, name who holds which, and not count one of them as a mistake. | Should |
| [REQ-16.3.7](CAP-16-discover-what-people-mean.md#req-1637-give-the-word-of-those-who-were-there-the-most-weight) Give the word of those who were there the most weight | The system shall prefer what a person who took part says was meant to every other judgment, and what a reviewer says to every judgment of its own. | Must |
| [REQ-16.3.8](CAP-16-discover-what-people-mean.md#req-1638-look-harder-where-it-is-less-sure) Look harder where it is less sure | The system shall put more effort into understanding a statement the less sure it is what was meant. | Must |
| [REQ-16.3.9](CAP-16-discover-what-people-mean.md#req-1639-hand-on-how-likely-each-reading-was) Hand on how likely each reading was | The system shall give whoever looks at a statement next how likely each reading was found to be, unless they are meant to judge without knowing. | Must |

### [UC-16.4 Keep the understanding true](CAP-16-discover-what-people-mean.md#uc-164-keep-the-understanding-true)

**Researcher:** Rely on what was understood last month, although more has been said since.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-16.4.1](CAP-16-discover-what-people-mean.md#req-1641-look-again-when-more-is-known) Look again when more is known | The system shall look again at a statement when a later statement, a later conversation, or a correction bears on what was meant by it, and keep what was understood before in its history. | Should |
| [REQ-16.4.2](CAP-16-discover-what-people-mean.md#req-1642-go-back-to-the-words-when-a-question-needs-it) Go back to the words when a question needs it | The system shall look at the words again when a question asks about something that no kept understanding answers, and say that it did. | Must |

### [UC-16.5 Find the best way to judge](CAP-16-discover-what-people-mean.md#uc-165-find-the-best-way-to-judge)

**Owner:** Choose how meaning is judged by results, and choose again when a better way appears. *(Scope: Open (OQ-9))*

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-16.5.1](CAP-16-discover-what-people-mean.md#req-1651-put-the-same-questions-to-every-way-of-judging) Put the same questions to every way of judging | The system shall put the same questions about the same statements to each way of judging meaning, and report for each kind of question how often it is right, how often its certainty holds, how often it agrees with itself, how long it takes, and what it costs. | Must |
| [REQ-16.5.2](CAP-16-discover-what-people-mean.md#req-1652-know-how-far-people-agree) Know how far people agree | The system shall report, beside each result, how often two careful people agree on the same questions. | Must |
| [REQ-16.5.3](CAP-16-discover-what-people-mean.md#req-1653-weigh-mistakes-by-what-they-do) Weigh mistakes by what they do | The system shall count a consent that nobody gave, and an objection that was missed, as worse than a doubt too many. | Must |
| [REQ-16.5.4](CAP-16-discover-what-people-mean.md#req-1654-have-one-judgment-checked-by-another) Have one judgment checked by another | The system shall be able to have a judgment made in one way checked in another that does not know the first, and mark the statement as uncertain where they differ. | Should |
| [REQ-16.5.5](CAP-16-discover-what-people-mean.md#req-1655-choose-what-happens-at-each-degree-of-doubt) Choose what happens at each degree of doubt | The system shall let the owner set, for each kind of question, what is done at each degree of certainty, such as letting an understanding stand, looking again with more of the conversation, having another judge it, asking a person, or leaving it open. | Must |


## CAP-17 Discover what a conversation is about

Find out what a conversation is, what it is about, which kinds of content it holds, how likely each is, and where. A conversation is seldom one thing: a meeting retells an interview, settles a plan, and drifts to lunch. Knowing this comes before any closer look, so that an analysis begins where there is something to find, and nobody has to know beforehand what a conversation holds. [Full text](CAP-17-discover-what-a-conversation-is-about.md).

### [UC-17.1 Know at a glance what a conversation is](CAP-17-discover-what-a-conversation-is-about.md#uc-171-know-at-a-glance-what-a-conversation-is)

**Researcher:** See what a conversation is and what it is about without reading it. *(Scope: Open (OQ-9))*

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-17.1.1](CAP-17-discover-what-a-conversation-is-about.md#req-1711-say-what-kind-of-conversation-it-is) Say what kind of conversation it is | The system shall state for each conversation as a whole how likely it is to be of each conversation kind it knows. | Must |
| [REQ-17.1.2](CAP-17-discover-what-a-conversation-is-about.md#req-1712-say-what-it-is-about) Say what it is about | The system shall state in at most three sentences what each conversation was about, what it was for, and what came of it. | Must |
| [REQ-17.1.3](CAP-17-discover-what-a-conversation-is-about.md#req-1713-say-when-it-is-more-than-one-kind) Say when it is more than one kind | The system shall name each conversation kind to which a considerable part of a conversation belongs, with that part. | Must |
| [REQ-17.1.4](CAP-17-discover-what-a-conversation-is-about.md#req-1714-say-when-it-is-none-of-them) Say when it is none of them | The system shall say that a conversation fits none of the kinds it knows, and describe it in words of its own, instead of naming the nearest. | Should |

### [UC-17.2 Know what a conversation holds, and where](CAP-17-discover-what-a-conversation-is-about.md#uc-172-know-what-a-conversation-holds-and-where)

**Researcher:** Know which kinds of content are in a conversation, and go straight to them. *(Scope: Open (OQ-9))*

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-17.2.1](CAP-17-discover-what-a-conversation-is-about.md#req-1721-say-how-likely-each-kind-of-content-is) Say how likely each kind of content is | The system shall state for each kind of content, such as decisions, promises, experiences with a product, problems, arguments, or personal talk, how likely a conversation is to hold it, each apart from the others. | Must |
| [REQ-17.2.2](CAP-17-discover-what-a-conversation-is-about.md#req-1722-say-where) Say where | The system shall name the places in a conversation where each kind of content is likely to be, and allow one place to hold several kinds. | Must |
| [REQ-17.2.3](CAP-17-discover-what-a-conversation-is-about.md#req-1723-say-how-much-of-it-there-is) Say how much of it there is | The system shall state what share of a conversation each kind of content takes up, apart from how likely it is to be there. | Should |
| [REQ-17.2.4](CAP-17-discover-what-a-conversation-is-about.md#req-1724-tell-ones-own-from-what-is-retold) Tell one's own from what is retold | The system shall tell what people in a conversation say of themselves from what they pass on from someone who is not there. | Must |
| [REQ-17.2.5](CAP-17-discover-what-a-conversation-is-about.md#req-1725-mean-the-likelihoods) Mean the likelihoods | The system shall give likelihoods of kinds and of places such that of those given the same likelihood that share proves right. | Must |
| [REQ-17.2.6](CAP-17-discover-what-a-conversation-is-about.md#req-1726-show-what-it-was-told-by) Show what it was told by | The system shall name for each kind of content given as likely the statements that show it best. | Should |
| [REQ-17.2.7](CAP-17-discover-what-a-conversation-is-about.md#req-1727-tell-not-there-from-not-looked-for) Tell "not there" from "not looked for" | The system shall tell a kind of content that it looked for and did not find from one that it never looked for. | Must |

### [UC-17.3 Begin an analysis with a first pass](CAP-17-discover-what-a-conversation-is-about.md#uc-173-begin-an-analysis-with-a-first-pass)

**Researcher:** Have an analysis look closely where there is something to find, and not pay for the rest.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-17.3.1](CAP-17-discover-what-a-conversation-is-about.md#req-1731-find-where-to-look-before-looking-closely) Find where to look before looking closely | The system shall establish which conversations, and which places in them, are likely to hold what an analysis looks for, before that analysis looks closely at any. | Must |
| [REQ-17.3.2](CAP-17-discover-what-a-conversation-is-about.md#req-1732-offer-the-analyses-that-would-find-something) Offer the analyses that would find something | The system shall offer for each conversation the analyses that are likely to find something in it, each with how likely and why. | Must |
| [REQ-17.3.3](CAP-17-discover-what-a-conversation-is-about.md#req-1733-pass-nothing-over-in-silence) Pass nothing over in silence | The system shall name what an analysis passed over because the first pass gave it little chance, with that chance, and look at it closely when a person asks. | Must |
| [REQ-17.3.4](CAP-17-discover-what-a-conversation-is-about.md#req-1734-miss-next-to-nothing-by-it) Miss next to nothing by it | The system shall pass something over only where analyses that begin with a first pass were measured to miss no more than a set share of what a close look at everything finds. | Must |
| [REQ-17.3.5](CAP-17-discover-what-a-conversation-is-about.md#req-1735-check-what-was-passed-over) Check what was passed over | The system shall look closely at a share of what was passed over, and report what it found there. | Should |

### [UC-17.4 Find the conversations that hold something](CAP-17-discover-what-a-conversation-is-about.md#uc-174-find-the-conversations-that-hold-something)

**Researcher:** Find, among hundreds of conversations, those worth opening for a question.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-17.4.1](CAP-17-discover-what-a-conversation-is-about.md#req-1741-list-conversations-by-what-they-hold) List conversations by what they hold | The system shall list the conversations of a project that are likely to hold a given kind of content, likeliest first, with the places. | Must |
| [REQ-17.4.2](CAP-17-discover-what-a-conversation-is-about.md#req-1742-show-what-a-project-holds-and-lacks) Show what a project holds and lacks | The system shall show for a project how many conversations hold each kind of content and which kinds hardly occur. | Should |

### [UC-17.5 Keep the picture right](CAP-17-discover-what-a-conversation-is-about.md#uc-175-keep-the-picture-right)

**Reviewer:** Rely on what a conversation is said to hold, and put it right where it is wrong.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-17.5.1](CAP-17-discover-what-a-conversation-is-about.md#req-1751-let-people-settle-it) Let people settle it | The system shall let a person confirm, change, add, or take away a conversation's kind, a kind of content, or a place, and keep that person's word over its own. | Must |
| [REQ-17.5.2](CAP-17-discover-what-a-conversation-is-about.md#req-1752-say-when-it-does-not-fit-what-was-stated) Say when it does not fit what was stated | The system shall say when what a conversation turns out to be differs from the kind a person recorded for it, and leave the recorded kind as it is. | Should |
| [REQ-17.5.3](CAP-17-discover-what-a-conversation-is-about.md#req-1753-look-again-when-more-is-known) Look again when more is known | The system shall bring what a conversation is said to hold up to date when its statements are understood, or corrected, in a way that bears on it, and keep what was said before in its history. | Must |
| [REQ-17.5.4](CAP-17-discover-what-a-conversation-is-about.md#req-1754-add-a-kind-by-describing-it) Add a kind by describing it | The system shall let a person add a conversation kind or a kind of content by describing it with examples, and look for it in conversations that are already there. | Must |
| [REQ-17.5.5](CAP-17-discover-what-a-conversation-is-about.md#req-1755-measure-it) Measure it | The system shall report for each kind of content how often it was missed, how often it was named where there was none, and how far its places were off, on conversations marked by people. | Must |


## CAP-18 Hold conversations in custody

Make sure that someone answers for every conversation, and that each person sees of it what they should and no more. Three things are kept apart that are easily taken for one: the transcript, which never changes; its enriched version, which goes on changing; and the insights drawn from it, which travel furthest. A product team can then learn what a board meeting said about its product, and nothing of what the leadership said among themselves in the same hour. [Full text](CAP-18-hold-conversations-in-custody.md).

### [UC-18.1 Know whose a conversation is](CAP-18-hold-conversations-in-custody.md#uc-181-know-whose-a-conversation-is)

**Custodian:** Be the one who answers for a conversation, and be known as such.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-18.1.1](CAP-18-hold-conversations-in-custody.md#req-1811-one-custodian) One custodian | The system shall keep for each conversation exactly one custodian, a person or a team, from its arrival to its removal. | Must |
| [REQ-18.1.2](CAP-18-hold-conversations-in-custody.md#req-1812-the-custodian-decides) The custodian decides | The system shall let only its custodian open a conversation to others, hand it on, or have it removed, apart from removals that a participant or its retention period asks for. | Must |
| [REQ-18.1.3](CAP-18-hold-conversations-in-custody.md#req-1813-custody-covers-what-is-made-from-it) Custody covers what is made from it | The system shall keep everything made from a conversation within what its custodian opened or released, whoever made it and whenever. | Must |
| [REQ-18.1.4](CAP-18-hold-conversations-in-custody.md#req-1814-hand-custody-on) Hand custody on | The system shall let a custodian hand a conversation to another person or team, once they accept it, with everything that was opened staying as it was. | Must |
| [REQ-18.1.5](CAP-18-hold-conversations-in-custody.md#req-1815-never-without-a-custodian) Never without a custodian | The system shall pass a conversation whose custodian leaves to someone the owner names, and open it to nobody new until then. | Must |
| [REQ-18.1.6](CAP-18-hold-conversations-in-custody.md#req-1816-running-it-is-not-reading-it) Running it is not reading it | The system shall give whoever runs it no words, titles, or insights of a conversation that its custodian has not opened to them. | Should |

### [UC-18.2 Open a conversation to the right people](CAP-18-hold-conversations-in-custody.md#uc-182-open-a-conversation-to-the-right-people)

**Custodian:** Let others work with a conversation, as far as they need to.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-18.2.1](CAP-18-hold-conversations-in-custody.md#req-1821-closed-until-opened) Closed until opened | The system shall show a new conversation to its custodian alone, until they, or a default they set for its kind, open it. | Must |
| [REQ-18.2.2](CAP-18-hold-conversations-in-custody.md#req-1822-open-to-people-teams-and-projects) Open to people, teams, and projects | The system shall let a custodian open a conversation to people, to teams, and to projects. | Must |
| [REQ-18.2.3](CAP-18-hold-conversations-in-custody.md#req-1823-choose-what-is-opened) Choose what is opened | The system shall let a custodian open the transcript, the enriched version, or only the insights drawn from it, each without the others. | Must |
| [REQ-18.2.4](CAP-18-hold-conversations-in-custody.md#req-1824-as-it-stands-or-as-it-stood) As it stands, or as it stood | The system shall let a custodian open an enriched version either with every later change or as it stood at a moment they choose. | Should |
| [REQ-18.2.5](CAP-18-hold-conversations-in-custody.md#req-1825-end-what-was-opened) End what was opened | The system shall end an opening on the date set for it or when the custodian says so, from the next request on. | Must |
| [REQ-18.2.6](CAP-18-hold-conversations-in-custody.md#req-1826-see-it-as-they-see-it) See it as they see it | The system shall show a custodian exactly what a given person, team, or project sees of a conversation, before it is opened and after. | Should |
| [REQ-18.2.7](CAP-18-hold-conversations-in-custody.md#req-1827-ask-for-more) Ask for more | The system shall let a person ask a custodian to open something, and tell them nothing about it by the asking. | Could |

### [UC-18.3 Open part of a conversation](CAP-18-hold-conversations-in-custody.md#uc-183-open-part-of-a-conversation)

**Custodian:** Let the product team see what a board meeting said about their product, and nothing else of it.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-18.3.1](CAP-18-hold-conversations-in-custody.md#req-1831-draw-lines-within-a-conversation) Draw lines within a conversation | The system shall let a custodian give any run of statements an audience of its own. | Must |
| [REQ-18.3.2](CAP-18-hold-conversations-in-custody.md#req-1832-show-nothing-of-the-rest) Show nothing of the rest | The system shall show those who may see only a part no words, speakers, subjects, or insights of the rest. | Must |
| [REQ-18.3.3](CAP-18-hold-conversations-in-custody.md#req-1833-keep-the-rest-out-of-what-an-open-part-is-said-to-mean) Keep the rest out of what an open part is said to mean | The system shall let nothing in the enriched version of an opened part tell what only the closed rest tells. | Must |
| [REQ-18.3.4](CAP-18-hold-conversations-in-custody.md#req-1834-say-that-it-is-not-everything) Say that it is not everything | The system shall tell whoever sees a part, or an answer that something was left out of, that it is not everything, and not what is missing. | Must |
| [REQ-18.3.5](CAP-18-hold-conversations-in-custody.md#req-1835-suggest-where-to-draw-the-lines) Suggest where to draw the lines | The system shall suggest to a custodian which statements may need to stay closed, how likely each is, and for what reason, such as talk about a person who is not present, pay, health, legal advice, or plans not yet announced. | Should |
| [REQ-18.3.6](CAP-18-hold-conversations-in-custody.md#req-1836-open-nothing-on-a-likelihood) Open nothing on a likelihood | The system shall open nothing that a person, or a default a person set, has not opened, however sure it is. | Must |
| [REQ-18.3.7](CAP-18-hold-conversations-in-custody.md#req-1837-keep-the-lines-where-they-were-drawn) Keep the lines where they were drawn | The system shall keep each audience with its statements when a conversation is corrected, divided differently, or understood anew. | Must |
| [REQ-18.3.8](CAP-18-hold-conversations-in-custody.md#req-1838-tell-when-an-open-statement-looks-different) Tell when an open statement looks different | The system shall tell the custodian when an opened statement comes to be understood as something that may need to stay closed. | Should |

### [UC-18.4 Pass on an insight without its source](CAP-18-hold-conversations-in-custody.md#uc-184-pass-on-an-insight-without-its-source)

**Custodian:** Let people act on what a conversation showed when they may not see the conversation.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-18.4.1](CAP-18-hold-conversations-in-custody.md#req-1841-no-more-open-than-what-it-rests-on) No more open than what it rests on | The system shall show an insight only to those who may see insights from everything it rests on, unless it was released. | Must |
| [REQ-18.4.2](CAP-18-hold-conversations-in-custody.md#req-1842-check-how-far-it-goes) Check how far it goes | The system shall compare, before an insight goes to people who may not see what it rests on, whom it reaches and what it tells with what its sources were open to. | Must |
| [REQ-18.4.3](CAP-18-hold-conversations-in-custody.md#req-1843-point-out-what-would-give-it-away) Point out what would give it away | The system shall show with an insight that waits for a custodian which words of the text repeat a closed statement, and how likely it is that the text tells what only a closed one tells. | Should |
| [REQ-18.4.4](CAP-18-hold-conversations-in-custody.md#req-1844-say-that-something-stands-behind-it) Say that something stands behind it | The system shall show with a released insight that it rests on something closed, since when it has been open to its readers, and whom to ask. | Must |
| [REQ-18.4.5](CAP-18-hold-conversations-in-custody.md#req-1845-keep-a-release-as-it-was-read) Keep a release as it was read | The system shall show a released insight in the words that were checked, and check it again when what it rests on has changed. | Must |
| [REQ-18.4.6](CAP-18-hold-conversations-in-custody.md#req-1846-ask-every-custodian) Ask every custodian | The system shall release an insight that waits for a person, and rests on conversations of several custodians, only when each of them has said yes. | Must |
| [REQ-18.4.7](CAP-18-hold-conversations-in-custody.md#req-1847-wait-for-a-person-when-it-goes-much-further) Wait for a person when it goes much further | The system shall hold an insight that goes much further than its sources until its custodian has read it as it will be shown, and said yes. | Must |
| [REQ-18.4.8](CAP-18-hold-conversations-in-custody.md#req-1848-tell-the-custodian-every-time) Tell the custodian every time | The system shall tell the custodian of each insight that goes further than its sources, whether or not it waited for them. | Must |
| [REQ-18.4.9](CAP-18-hold-conversations-in-custody.md#req-1849-record-each-choice-to-go-further) Record each choice to go further | The system shall record each choice to let an insight go further, with whom it reached before and after, what was found, and who or what chose. | Must |
| [REQ-18.4.10](CAP-18-hold-conversations-in-custody.md#req-18410-be-stricter-where-it-matters) Be stricter where it matters | The system shall let a custodian have every insight from a conversation, or from chosen statements, wait for them. | Should |
| [REQ-18.4.11](CAP-18-hold-conversations-in-custody.md#req-18411-pass-the-rest-on-without-waiting) Pass the rest on without waiting | The system shall pass on an insight that goes only a little further than its sources without waiting for anybody. | Must |
| [REQ-18.4.12](CAP-18-hold-conversations-in-custody.md#req-18412-end-it) End it | The system shall let a custodian end a released insight at any time. | Must |
| [REQ-18.4.13](CAP-18-hold-conversations-in-custody.md#req-18413-set-what-much-further-means) Set what "much further" means | The system shall let the company set what makes an insight go much further than its sources. | Must |

### [UC-18.5 Take a conversation into a project](CAP-18-hold-conversations-in-custody.md#uc-185-take-a-conversation-into-a-project)

**Researcher:** Work with conversations that others answer for.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-18.5.1](CAP-18-hold-conversations-in-custody.md#req-1851-in-any-number-of-projects) In any number of projects | The system shall let a conversation be part of any number of projects without being copied or changing hands. | Must |
| [REQ-18.5.2](CAP-18-hold-conversations-in-custody.md#req-1852-on-the-terms-it-was-given) On the terms it was given | The system shall take a conversation into a project only as its custodian allows: which part, in which form, for which purpose, and for how long. | Must |
| [REQ-18.5.3](CAP-18-hold-conversations-in-custody.md#req-1853-a-project-sees-what-it-was-given) A project sees what it was given | The system shall show and use in a project the same of each conversation for everyone in it, whatever any of them may see elsewhere. | Must |
| [REQ-18.5.4](CAP-18-hold-conversations-in-custody.md#req-1854-keep-a-projects-work-its-own) Keep a project's work its own | The system shall keep the findings, corrections, and notes made in a project with that project, until the custodian takes them into the conversation. | Should |
| [REQ-18.5.5](CAP-18-hold-conversations-in-custody.md#req-1855-take-it-back) Take it back | The system shall close to a project, when a conversation is taken back from it, the words and every insight that rests on them, and say at each place that something was taken back. | Must |
| [REQ-18.5.6](CAP-18-hold-conversations-in-custody.md#req-1856-see-how-far-it-has-gone) See how far it has gone | The system shall show a custodian every project, artifact, release, and reader that a conversation or a part of it has reached. | Must |
| [REQ-18.5.7](CAP-18-hold-conversations-in-custody.md#req-1857-tell-when-a-project-grows) Tell when a project grows | The system shall tell a custodian when more people come into a project that holds their conversation, and close it to them until the custodian agrees where they asked for that. | Should |
| [REQ-18.5.8](CAP-18-hold-conversations-in-custody.md#req-1858-point-out-what-a-project-was-not-given) Point out what a project was not given | The system shall point out to someone who writes in a project any words that repeat a statement they may see elsewhere and the project was not given. | Should |

### [UC-18.6 Account for what happened to a conversation](CAP-18-hold-conversations-in-custody.md#uc-186-account-for-what-happened-to-a-conversation)

**Custodian:** Show, when asked, where a conversation has been and in whose hands.

| Requirement | Statement | Priority |
| --- | --- | --- |
| [REQ-18.6.1](CAP-18-hold-conversations-in-custody.md#req-1861-keep-the-whole-history-of-custody) Keep the whole history of custody | The system shall record when and from whom a conversation came, each custodian, each opening and release with what it covered, and when each ended. | Must |
| [REQ-18.6.2](CAP-18-hold-conversations-in-custody.md#req-1862-say-who-could-see-it) Say who could see it | The system shall say who could see a given statement at a given time, in which form, and by whose leave. | Should |
| [REQ-18.6.3](CAP-18-hold-conversations-in-custody.md#req-1863-show-that-the-transcript-is-the-one-that-came) Show that the transcript is the one that came | The system shall show for any conversation whether its transcript is still exactly the one that arrived, and what was taken out of it if not. | Must |

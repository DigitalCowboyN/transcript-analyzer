# EL-EXT Extractor

- **Level:** Component
- **Parent:** EL-PIPE
- **Responsibility:** Apply one lens to one conversation and return candidate findings with quotes.

## How it works

It sends the conversation's turns, with speakers, and the lens definition to the outside
service, and gets back findings in a fixed shape (DEC-0020). For a very long conversation it does so
once for each part the reading planner prepared (EL-PLAN). What comes back is a candidate until
the evidence checker has found its quotes.

## DR-EXT-001 Read the whole conversation

The extractor shall read each part it is given in one request for each lens, the whole conversation being one part unless the reading planner divided it.

- **Satisfies:** REQ-03.5.3, DR-SYS-008
- **Rationale:** Context decides what a sentence means.
- **Verification:** Test
- **Acceptance:** Each reference conversation takes one extraction request per lens.

## DR-EXT-002 Divide long conversations at topics

The extractor shall divide a conversation too long for one request where topics change, and merge findings that rest on the same words.

- **Derived:** A conversation longer than one request would otherwise fail or lose its end.
- **Verification:** Test
- **Acceptance:** Cutting the request limit to a quarter gives no duplicate findings on the reference set and recall within the tolerance.
- **Status:** retired

## DR-EXT-003 Return typed findings with quotes

The extractor shall return each finding with its type, its fields, its speaker, and at least one quote.

- **Satisfies:** REQ-04.1.1
- **Verification:** Test
- **Acceptance:** Results that lack any of these are rejected before the evidence check.

## DR-EXT-004 Find decisions and who made them

The extractor shall return each decision with who made it when the conversation says.

- **Satisfies:** REQ-03.1.1
- **Verification:** Test
- **Acceptance:** Both decisions of the team meeting are found, within the recall and precision targets.

## DR-EXT-005 Find action items with owner and date

The extractor shall return each action item with its owner and due date when the conversation states them.

- **Satisfies:** REQ-03.1.2
- **Verification:** Test
- **Acceptance:** All four action items of the team meeting have the right owner and date.

## DR-EXT-006 Tell committed from tentative

The extractor shall mark each objective as committed or tentative.

- **Satisfies:** REQ-03.1.4
- **Verification:** Test
- **Acceptance:** In the team meeting, two objectives are committed, and the emerging one, if returned, is tentative.

## DR-EXT-007 Give a finding to the person it belongs to

The extractor shall attribute a goal, pain point, request, or quote to the participant it belongs to, even when someone else restates it.

- **Satisfies:** REQ-03.2.5
- **Verification:** Test
- **Acceptance:** No finding in the reference interviews belongs to the interviewer because they restated it.

## DR-EXT-008 Return quotes as spoken

The extractor shall return notable quotes as the speaker's exact words.

- **Satisfies:** REQ-03.2.4
- **Verification:** Test
- **Acceptance:** Every flagged quotable line in the reference interviews is found word for word.

## DR-EXT-009 Separate claims of fact from opinion

The extractor shall return each claim with its speaker, marked as fact or opinion.

- **Satisfies:** REQ-03.4.1, REQ-03.4.2
- **Verification:** Test
- **Acceptance:** Every claim returned carries both; accuracy waits for reference answers.

## DR-EXT-011 Point to what lies outside

The extractor shall return, with a finding from a part, each reference in it to something said outside that part.

- **Satisfies:** REQ-03.6.2
- **Rationale:** "As we agreed this morning" is a loose end that only the joiner can tie.
- **Verification:** Test
- **Acceptance:** On the long reference conversations, each planted reference to an earlier part is returned with the words that make it.

## DR-EXT-010 Leave out excluded passages

The extractor shall not send passages a person excluded, or that were marked unreadable.

- **Satisfies:** REQ-05.2.4, REQ-01.1.6
- **Verification:** Test
- **Acceptance:** The request for a conversation with an excluded passage does not contain its words.

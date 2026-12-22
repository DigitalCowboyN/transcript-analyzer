# EL-ASK Question answerer

- **Level:** Component
- **Parent:** EL-SYN
- **Responsibility:** Answer a plain question from what a project's conversations say.

## How it works

While the project is within the reading length measured for answering (DR-METHOD-005), all of it goes out
with the question. Once it is not, the model
is given means to look: search the words, list findings and themes, open a conversation. It uses
them for as many rounds as it needs, up to a limit. Either way the answer comes back as separate
claims with quotes, and every quote is looked up as for a finding.

## DR-ASK-001 Answer in one piece

The question answerer shall answer a plain-language question about a project with one answer drawn from all its conversations.

- **Satisfies:** REQ-06.4.1
- **Verification:** Test
- **Acceptance:** To be scored once the reference set has questions with answers (REQ-06.4.1).

## DR-ASK-002 Drop claims without evidence

The question answerer shall leave out any claim whose quotes the evidence checker does not find.

- **Satisfies:** REQ-06.4.2
- **Verification:** Test
- **Acceptance:** Every claim in answers to 20 questions on the reference project has a citation found word for word.

## DR-ASK-003 Admit when there is no answer

The question answerer shall say that the conversations do not answer the question when no supported claim is left.

- **Satisfies:** REQ-06.4.3
- **Verification:** Test
- **Acceptance:** A question about something no reference conversation covers gets that reply.

## DR-ASK-004 Start answering early

The question answerer shall show at once what it is reading, and give the finished answer within the target time.

- **Satisfies:** REQ-10.1.4, DR-SYS-009
- **Verification:** Test
- **Acceptance:** On a project of the target size, 95 of 100 answers finish within target (OQ-4).

## DR-ASK-005 Let the model look for itself

The question answerer shall, for a project too large for one request, let the model search and open conversations in rounds until it can answer or the limit is reached.

- **Satisfies:** REQ-06.4.1, DR-SYS-009
- **Rationale:** Passages picked in advance answer only from what resembles the question.
- **Verification:** Test
- **Acceptance:** With the request limit cut so that the reference project does not fit, answers cite the same conversations as with the whole project.

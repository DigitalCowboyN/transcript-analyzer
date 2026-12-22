# EL-OPENED Opened project

- **Level:** Component
- **Parent:** EL-STORE
- **Uses:** IF-RECS, IF-RESULTS
- **Responsibility:** Hold a project in memory as a graph, and answer questions about it.

## What is linked

A project to its conversations and artifacts; a conversation to its turns, topics, and runs; a turn to who spoke and to its statements; a statement to those it responds to, whom it
addresses, the points it acts on, and the findings and artifact parts that rest on it; a point to everything done to it, in order (EL-POINTS); a finding to its evidence, its lens, and
the changes on it; evidence to the turn it stands in; an identity to its appearances; a theme to its findings. Every link is
kept from both ends. The words are held as the text itself, beside any corrected wording. A project's
conversations are read from the spaces of their custodians, each as far as the project was given it.

## DR-OPENED-001 Show a change at once

An opened project shall include every change from the moment it is accepted.

- **Satisfies:** REQ-06.5.1, REQ-07.3.2
- **Acceptance:** A question asked right after a correction, a new finding, or a removal reflects it.

## DR-OPENED-002 Answer without a wait

An opened project shall answer 95 of 100 questions within a tenth of a second, at the target size, with eight people asking.

- **Satisfies:** REQ-10.1.4
- **Rationale:** The trial took 27 milliseconds for the slowest of them, word search, at a thousand hours of talk (DEC-0017).
- **Acceptance:** On the generated large project, each kind of question meets it.

## DR-OPENED-003 Hold nothing of its own

An opened project shall hold nothing that is not in the files.

- **Derived:** It can then be dropped at any moment, and cannot disagree with them.
- **Acceptance:** Dropping and opening a project between any two questions changes no answer.

## DR-OPENED-004 Open quickly, and close what nobody uses

An opened project shall be ready within a second at the target size, and be closed when it has not been used for a set time or memory runs short.

- **Satisfies:** REQ-10.1.4
- **Acceptance:** With memory for ten projects, a hundred asked about in turn are all answered, each within a second.

## DR-OPENED-005 Lay changes over results in the order asked

An opened project shall lay each layer of changes over the results in the order the request gives, up to the time it gives.

- **Satisfies:** REQ-06.3.3, REQ-05.4.3
- **Rationale:** A filter has to work on what people see. Which layers count is for the composer to say.
- **Acceptance:** A finding whose type was corrected is found under its new type and not its old one, and the other way around for a time before the correction.

## DR-OPENED-006 Answer within the sight

An opened project shall leave out what lies beyond the sight that comes with a question before it searches, counts, or follows a link.

- **Satisfies:** REQ-18.3.2, REQ-18.4.1
- **Acceptance:** For every kind of question, the reply within a sight equals the reply of a project that holds nothing else.

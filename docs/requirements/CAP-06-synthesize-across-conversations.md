# CAP-06 Synthesize across conversations

**Intent.** Turn many conversations into one body of knowledge: the same person and the same
thing recognized everywhere they appear, recurring themes surfaced, and questions answered
across the whole project with citations, so researchers see patterns no single conversation
shows.

**Sources.** UC:know-who-said-what-across-interviews; UC:get-a-grounded-answer-from-my-corpus;
UC:surface-the-signal; CAP:resolve-persons; CAP:canonicalize-entities;
CAP:merge-split-link-alias; ADR-0011; MANIFEST.

## UC-06.1 Follow a person across conversations

- **Actor:** Researcher
- **Goal:** See everything one person said across the project.
- **Outcome:** A person's appearances in different conversations are linked, and wrong links can be undone.

### REQ-06.1.1 Link a person's appearances

The system shall recognize when the same person appears in more than one conversation of a
project, and link those appearances.

- **Acceptance:** Maya Chen, Jordan Alvarez, and Priya Nandan, who each appear in two reference conversations, are each linked across both.
- **Priority:** Should
- **Source:** UC:know-who-said-what-across-interviews; CAP:resolve-persons

### REQ-06.1.2 Confirm uncertain identity matches

The system shall propose, rather than make, a link between appearances it is not sure belong
to the same person, and let a person confirm or reject it.

- **Rationale:** Two people with the same first name are common; a wrong merge corrupts everything built on it.
- **Acceptance:** Priya Nandan and Priya Nair, different people in different reference conversations, are not linked without confirmation.
- **Priority:** Must
- **Source:** ADR-0011

### REQ-06.1.3 Never link across projects

The system shall not link people or things across projects unless a person asks it to.

- **Acceptance:** The same name in two projects yields two separate identities until a person links them.
- **Priority:** Must
- **Source:** ADR-0011 (auto-link only within project)

### REQ-06.1.4 Merge, split, and alias identities

The system shall let a person merge two identities, split one, and record an alias, for both
people and things mentioned.

- **Acceptance:** Each operation can be done and undone, and later findings use the result.
- **Priority:** Should
- **Source:** CAP:merge-split-link-alias

## UC-06.2 Use one name for each thing

- **Actor:** Researcher
- **Goal:** Count and compare mentions of an organization or product across the project, whatever it was called.
- **Outcome:** Each organization or product has one canonical name, with all its forms grouped under it.

### REQ-06.2.1 Group name forms across conversations

The system shall group the forms used for the same organization or product across all
conversations of a project under one canonical name.

- **Acceptance:** Across the reference conversations, each organization or product has one canonical name, and forms that differ only in letter case are grouped.
- **Priority:** Must
- **Source:** CAP:canonicalize-entities; MANIFEST ("Acme Corp" / "acme corp")

## UC-06.3 See patterns across conversations

- **Actor:** Researcher
- **Goal:** Know which goals, pain points, and requests recur, and how often.
- **Outcome:** Similar findings from different conversations are grouped into themes with counts and evidence.

### REQ-06.3.1 Group similar findings into themes

The system shall group findings of the same type that express the same idea across a project's
conversations into themes, each naming its member findings.

- **Acceptance:** TBD: the reference set needs several interviews on overlapping topics.
- **Priority:** Should
- **Source:** UC:surface-the-signal

### REQ-06.3.2 Show how widespread a theme is

The system shall report for each theme how many conversations and participants it appears in.

- **Acceptance:** A theme's counts match its member findings.
- **Priority:** Should
- **Source:** UC:surface-the-signal

### REQ-06.3.3 Filter and compare findings

The system shall let a researcher filter a project's findings by type, speaker, conversation,
date, theme, and status, and compare groups of them.

- **Acceptance:** Each filter can be applied and combined, and the results match the filter.
- **Priority:** Could
- **Source:** UC:navigate-the-transcript-by-meaning

### REQ-06.3.4 Count people, not repetitions

The system shall count a person once in every number of people it gives, however often that person, or
others, repeat what was said.

- **Rationale:** Something one user said, and a colleague then told a meeting, is still one user.
- **Acceptance:** In the reference project, what Jordan Alvarez said in an interview and Maya Chen told the meeting counts as one person.
- **Priority:** Must
- **Source:** NEW (moved from design, 2026-12-22)

## UC-06.4 Ask a question of the project

- **Actor:** Researcher
- **Goal:** Get an answer to a plain-language question that may be spread across many conversations.
- **Outcome:** One answer, every claim cited to the conversations it came from, or a plain statement that the conversations do not answer the question.

### REQ-06.4.1 Answer in plain language

The system shall answer a plain-language question about a project's conversations with one
synthesized answer.

- **Acceptance:** TBD: the reference set needs questions with reference answers.
- **Priority:** Could
- **Source:** UC:get-a-grounded-answer-from-my-corpus

### REQ-06.4.2 Cite every claim

The system shall support every claim in an answer with evidence quoted exactly from named
conversations.

- **Acceptance:** Every claim in an answer has at least one citation, and every citation is found word for word in its conversation.
- **Priority:** Must
- **Source:** UC:get-a-grounded-answer-from-my-corpus; CAP:cited-synthesis

### REQ-06.4.3 Say when the conversations do not answer

The system shall say when a project's conversations do not answer a question, rather than
answering from elsewhere.

- **Acceptance:** A question about something no reference conversation covers gets an answer saying so.
- **Priority:** Must
- **Source:** NEW

### REQ-06.4.4 Say what an answer drew on

The system shall say with each answer whether it drew on every conversation asked about, and otherwise
which it left out and why.

- **Rationale:** A reader otherwise takes silence for absence.
- **Acceptance:** An answer from a selection of the reference project names the selection; one that drew on all says so.
- **Priority:** Must
- **Source:** NEW (moved from design, 2026-12-22)

## UC-06.5 Find what was said

- **Actor:** Researcher
- **Goal:** Find the passages where something was said, across a project's conversations.
- **Outcome:** Matching passages, each with its speaker, conversation, and place in it.

### REQ-06.5.1 Search what was said

The system shall find passages in a project's conversations by their words, speaker,
conversation kind, and date.

- **Acceptance:** In the reference project, searching for a phrase returns every passage containing it, and narrowing by speaker or date returns only matching ones.
- **Priority:** Must
- **Source:** NEW (intent review, 2026-12-20)

### REQ-06.5.2 Find it by either wording

The system shall find a passage whose wording was corrected by its corrected and by its original words.

- **Rationale:** People remember one or the other.
- **Acceptance:** After a wording correction on a reference conversation, both wordings find the passage.
- **Priority:** Should
- **Source:** NEW (moved from design, 2026-12-22)

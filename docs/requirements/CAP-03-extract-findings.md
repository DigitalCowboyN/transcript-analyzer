# CAP-03 Extract findings

**Intent.** Pull out what people need from a conversation (decisions, action items, goals,
pain points, requests, quotes, claims, and the organizations and products mentioned), shaped
for the purpose at hand, so nobody has to mine transcripts by hand.

**Sources.** README "What it does"; UC:surface-the-signal; UC:tailor-the-reading-to-the-audience;
CAP:extract-insights-via-lenses; CAP:extract-claims; the meeting_minutes and persona lens
profiles; MANIFEST.

## UC-03.1 Produce meeting minutes

- **Actor:** Team lead
- **Goal:** Get a meeting's decisions, actions, and objectives without writing minutes by hand.
- **Outcome:** Decisions, action items, objectives, and open follow-ups, each grounded in what was said.

### REQ-03.1.1 Extract decisions

The system shall extract each decision made in a conversation and, when stated, who made it.

- **Acceptance:** On the reference meeting, both decisions are found, and recall and precision against the reference answers meet targets (TBD).
- **Priority:** Must
- **Source:** meeting_minutes lens; MANIFEST

### REQ-03.1.2 Extract action items with owner and due date

The system shall extract each action item with its owner and due date when the conversation
states them.

- **Acceptance:** On the reference meeting, all four action items are found with the correct owner and due date.
- **Priority:** Must
- **Source:** meeting_minutes lens; MANIFEST

### REQ-03.1.3 Resolve relative dates

The system shall express a date stated relative to the conversation ("next Friday",
"tomorrow") as a calendar date, using the conversation's date.

- **Acceptance:** In the reference meeting, dated 2026-03-18, "this Thursday" becomes 2026-03-19 and "next Friday, the twenty-seventh" becomes 2026-03-27.
- **Priority:** Should
- **Source:** EVAL

### REQ-03.1.4 Distinguish committed from tentative objectives

The system shall extract the objectives stated in a conversation and mark each as committed or
tentative.

- **Acceptance:** On the reference meeting, the two committed objectives are found, and the emerging one, if reported, is marked tentative.
- **Priority:** Should
- **Source:** MANIFEST; EVAL

### REQ-03.1.5 Extract open follow-ups

The system shall extract the questions and topics participants agree to come back to.

- **Acceptance:** TBD: the reference answers do not cover follow-ups yet.
- **Priority:** Could
- **Source:** meeting_minutes lens (follow-ups)

## UC-03.2 Build a participant profile

- **Actor:** Researcher
- **Goal:** Understand what a participant wants, what gets in their way, and what they ask for, in their own words.
- **Outcome:** A profile of the participant's goals, pain points, requests, and notable quotes, each grounded.

### REQ-03.2.1 Extract goals

The system shall extract what a participant is trying to achieve.

- **Acceptance:** On the reference interviews, the required goals are found, with recall and precision meeting targets (TBD).
- **Priority:** Must
- **Source:** persona lens; MANIFEST

### REQ-03.2.2 Extract pain points

The system shall extract the problems and frustrations a participant describes.

- **Acceptance:** On the reference interviews, the three and six required pain points are found, with recall and precision meeting targets (TBD).
- **Priority:** Must
- **Source:** persona lens; MANIFEST

### REQ-03.2.3 Extract requests

The system shall extract what a participant asks to have changed or added, as a finding type
separate from goals and pain points.

- **Rationale:** Requests are what product teams most want from interviews, and they blur with goals and pain points unless kept apart.
- **Acceptance:** TBD: the reference answers need a requests category (today they file requests as optional goals).
- **Priority:** Should
- **Source:** NOTES (tighter lens categories); EVAL

### REQ-03.2.4 Extract notable quotes verbatim

The system shall extract quotable statements exactly as spoken.

- **Acceptance:** On the reference interviews, the flagged quotable lines are found, each word for word.
- **Priority:** Must
- **Source:** persona lens; MANIFEST

### REQ-03.2.5 Attribute to the person it belongs to

The system shall attribute each goal, pain point, request, and quote to the participant it
belongs to, even when another speaker restates it.

- **Acceptance:** On the reference interviews, no finding is attributed to the interviewer merely because the interviewer restated it.
- **Priority:** Should
- **Source:** EVAL (interviewer restatements)

### REQ-03.2.6 Describe lasting traits

The system shall describe the lasting characteristics a participant shows across the
conversation.

- **Acceptance:** TBD: the reference answers do not cover traits yet.
- **Priority:** Could
- **Source:** persona lens (traits)

## UC-03.3 Identify what was mentioned

- **Actor:** Researcher
- **Goal:** Know which organizations, products, and people come up, under every name used for them.
- **Outcome:** A list of what was mentioned, with every form of each name.

### REQ-03.3.1 Identify organizations, products, and people mentioned

The system shall identify the organizations, products, and people mentioned in a conversation.

- **Acceptance:** In each reference conversation, every required organization and product is identified.
- **Priority:** Must
- **Source:** CAP:resolve-entities-and-people; MANIFEST

### REQ-03.3.2 Group the forms of one name

The system shall group the different forms used for the same thing within a conversation, such
as "Acme Corp", "Acme", and "acme corp".

- **Acceptance:** In the reference conversations, all forms of each required entity are grouped together, and no two entities are merged.
- **Priority:** Must
- **Source:** MANIFEST

## UC-03.4 Trace claims to who made them

- **Actor:** Researcher
- **Goal:** Know what was asserted as fact or opinion, and by whom.
- **Outcome:** A list of claims, each with its speaker and evidence.

### REQ-03.4.1 Extract claims with their speaker

The system shall extract the claims made in a conversation, each with the speaker who made it.

- **Acceptance:** TBD: the reference answers do not cover claims yet.
- **Priority:** Could
- **Source:** README "Who it's for" (tracing claims to who said what); CAP:extract-claims

### REQ-03.4.2 Separate fact from opinion

The system shall mark each claim as a statement of fact or of opinion.

- **Acceptance:** TBD: the reference answers do not cover claims yet.
- **Priority:** Could
- **Source:** CAP:extract-claims

## UC-03.5 Define a new lens

- **Actor:** Team lead
- **Goal:** Get a new shape of output, such as usability findings, without waiting for engineering work.
- **Outcome:** A new lens is available to apply to any conversation.

### REQ-03.5.1 Define lenses by description

The system shall let a user define a new lens (its finding types and what each one means)
without changing the system.

- **Acceptance:** A lens defined by description alone produces grounded findings on a reference conversation.
- **Priority:** Must
- **Source:** ADR-0009; UC:tailor-the-reading-to-the-audience

### REQ-03.5.2 Define every finding type

The system shall require each finding type in a lens to have a one-line definition, at least
one example, and, where another type is easily taken for it, what tells the two apart.

- **Rationale:** Vague categories hurt extraction and checking alike; goal, pain point, and request were the hardest to tell apart when writing the reference answers.
- **Acceptance:** A lens with a finding type that lacks a definition or an example is refused, with the reason; for goal, pain point, and request, each says what tells it from the other two.
- **Priority:** Should
- **Source:** NOTES; EVAL

### REQ-03.5.3 Apply any lens on demand

The system shall apply any defined lens to any conversation when asked, including
conversations added before the lens existed.

- **Acceptance:** A lens defined after a conversation was added can be applied to it and produces findings.
- **Priority:** Must
- **Source:** NOTES (run lenses on demand)

### REQ-03.5.4 Keep every version of a lens

The system shall keep every version of a lens's definition and record which version produced
each finding.

- **Rationale:** Lenses change; without their versions, a finding cannot be explained or re-run (REQ-10.5.2).
- **Acceptance:** After a lens is changed, findings produced before and after name different versions, and both versions can be read.
- **Priority:** Should
- **Source:** NEW (intent review, 2026-12-20)

### REQ-03.5.5 Try a lens before keeping it

The system shall let a person apply a lens that is not kept yet to one conversation, and see its
findings and their cost.

- **Rationale:** A lens is only as good as its definitions, and one trial shows that sooner than a whole project does.
- **Acceptance:** A lens is tried on a reference conversation, changed, and tried again, and nothing of either trial stays in the project.
- **Priority:** Should
- **Source:** NEW (moved from design, 2026-12-22)

## UC-03.6 Read a very long conversation

- **Actor:** Researcher
- **Goal:** Rely on the findings of an all-day workshop as much as on those of a half-hour interview.
- **Outcome:** Findings from every part of the conversation, with what was said hours apart brought together.

### REQ-03.6.1 Miss no more in a long conversation

The system shall find what a long conversation holds as completely as it does in a short one,
wherever in the conversation it was said.

- **Rationale:** Something said in the fifth hour is as easily needed as something said in the first minute, and nobody reads a whole day again to see what was missed.
- **Acceptance:** On reference conversations of up to a full day, coverage and accuracy in every stretch are within TBD of those on conversations of an hour or less.
- **Priority:** Must
- **Source:** OWNER (2026-12-22)

### REQ-03.6.2 Bring together what was said far apart

The system shall give one finding, with all its evidence, for something said, completed, or
reversed at different times in one conversation.

- **Rationale:** A decision made in the morning may be undone in the afternoon, and showing it as standing would be worse than missing it.
- **Acceptance:** In a reference conversation where a decision is reversed hours later, and an owner is named long after the action, each gives one finding in its final form that cites both moments.
- **Priority:** Must
- **Source:** OWNER (2026-12-22)

### REQ-03.6.3 Say when length puts findings in doubt

The system shall tell the researcher when a conversation is longer than any on which its findings
have been measured, or when its own checks suggest that something was missed.

- **Acceptance:** A conversation longer than the longest measured one shows so with its findings, and so does one whose checks were made to fail.
- **Priority:** Should
- **Source:** NEW (design review, 2026-12-22)

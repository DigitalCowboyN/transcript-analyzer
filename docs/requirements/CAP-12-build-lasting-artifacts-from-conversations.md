# CAP-12 Build lasting artifacts from conversations

**Intent.** Let one conversation serve several purposes at once. What it holds for a meeting's
minutes, for a body of user feedback, and for a record of decisions goes into each, which are kept
as things of their own, grow as new conversations arrive, and always lead back to the words they
rest on.

**Sources.** OWNER (2026-12-22); NEW.

## UC-12.1 Use one conversation for several purposes

- **Actor:** Researcher
- **Goal:** Get out of one conversation everything it holds, for each purpose it serves.
- **Outcome:** Each purpose has its own artifact, holding what belongs to it, with nothing copied by hand.

### REQ-12.1.1 Recognize what a conversation holds

The system shall recognize the purposes that parts of a conversation serve, such as running a
meeting, giving user feedback, or making a decision, including several in one conversation.

- **Acceptance:** On the reference meeting, what is told from a user's interview is offered as user feedback, beside the meeting's own decisions and actions.
- **Priority:** Must
- **Source:** OWNER (2026-12-22)

### REQ-12.1.2 Use a statement in any number of artifacts

The system shall let the same statement be part of any number of artifacts.

- **Acceptance:** One statement of the reference meeting stands in its minutes, in the feedback on the product, and in the record of decisions at once.
- **Priority:** Must
- **Source:** OWNER (2026-12-22)

### REQ-12.1.3 Say why a statement is included

The system shall record, for each statement in an artifact, who or what included it and what it is
there for.

- **Acceptance:** Each statement in a reference artifact shows both.
- **Priority:** Should
- **Source:** NEW (design review, 2026-12-22)

### REQ-12.1.4 Let people decide what goes in

The system shall let a person include or leave out any statement or finding, and keep that choice
when the artifact is made again.

- **Acceptance:** A statement left out by a person stays out after re-analysis, and one added by a person stays in.
- **Priority:** Must
- **Source:** NEW (design review, 2026-12-22)

## UC-12.2 Keep an artifact as a thing of its own

- **Actor:** Team lead
- **Goal:** Rely on an artifact weeks later, and know whether it still holds.
- **Outcome:** The artifact is kept with its history, leads to its sources, and says what has changed underneath it.

### REQ-12.2.1 Keep artifacts

The system shall keep each artifact, with its purpose, contents, and history, until a person
removes it.

- **Acceptance:** An artifact made from the reference meeting can be opened, with its history, after the meeting has been analyzed again twice.
- **Priority:** Must
- **Source:** OWNER (2026-12-22)

### REQ-12.2.2 Lead back to the words

The system shall lead from every part of an artifact to the statements it rests on, in their
context.

- **Acceptance:** From each line of the reference minutes, the statements behind it open in the conversation.
- **Priority:** Must
- **Source:** OWNER (2026-12-22)

### REQ-12.2.3 Say what has changed underneath

The system shall show in an artifact each part whose statements have changed, in their wording or
their context, since that part was made or last confirmed.

- **Acceptance:** After the reply under a reference decision is corrected, the minutes that hold the decision show it, and an untouched part does not.
- **Priority:** Must
- **Source:** OWNER (2026-12-22)

### REQ-12.2.4 Keep what was given out

The system shall keep an artifact exactly as it stood each time it was given out, and be able to
compare that with how it stands now.

- **Rationale:** People act on the copy they were given.
- **Acceptance:** Minutes sent on Monday and changed on Tuesday can be shown both ways, with the difference.
- **Priority:** Must
- **Source:** NEW (design review, 2026-12-22)

### REQ-12.2.5 Keep people's own words

The system shall let a person write and change the text of an artifact, and never replace that
text with its own.

- **Acceptance:** A paragraph a person rewrote is unchanged after the artifact takes in a new conversation.
- **Priority:** Must
- **Source:** NEW (consistency with REQ-05.3.4)

## UC-12.3 Let an artifact grow

- **Actor:** Team lead
- **Goal:** Keep one body of feedback, decisions, or commitments current without starting again.
- **Outcome:** What new conversations hold for the artifact is added to it, and what is new can be told from what was there.

### REQ-12.3.1 Take in new conversations

The system shall add to a standing artifact what each new conversation holds for it.

- **Acceptance:** A feedback record made from the first reference interview takes in the second, joining what both say and keeping each one's statements.
- **Priority:** Must
- **Source:** OWNER (2026-12-22)

### REQ-12.3.2 Show what is new

The system shall show what was added to, changed in, and removed from an artifact since a person
last looked.

- **Acceptance:** After a new conversation, a returning reader sees exactly what it brought.
- **Priority:** Should
- **Source:** NEW (design review, 2026-12-22)

### REQ-12.3.3 Ask before adding, where wanted

The system shall hold additions to an artifact for a person's approval where its keeper has asked
for that.

- **Acceptance:** With approval asked for, an addition is seen as proposed and is not in what is given out until it is approved.
- **Priority:** Should
- **Source:** NEW (design review, 2026-12-22)

## UC-12.4 See where a statement is used

- **Actor:** Reviewer
- **Goal:** Know everything that depends on a statement before correcting or removing it.
- **Outcome:** A list of every finding, theme, and artifact that uses it.

### REQ-12.4.1 List every use

The system shall list every finding, theme, kept answer, and artifact in which a statement is
used, naming those the asker may not see only by their number.

- **Acceptance:** For a statement used in three reference artifacts, one of them in a project closed to the asker, two are named and one is counted.
- **Priority:** Must
- **Source:** OWNER (2026-12-22)

### REQ-12.4.2 Reach every artifact on removal

The system shall take a removed conversation's or participant's words out of every artifact,
including those already given out that it still keeps.

- **Acceptance:** After a participant is removed, no artifact, as it stands or as it was given out, holds their words, and each shows that something was removed.
- **Priority:** Must
- **Source:** NEW (consistency with REQ-09.3.1)

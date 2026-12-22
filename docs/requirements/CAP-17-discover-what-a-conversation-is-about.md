# CAP-17 Discover what a conversation is about

**Intent.** Find out what a conversation is, what it is about, which kinds of content it holds, how likely
each is, and where. A conversation is seldom one thing: a meeting retells an interview, settles a plan,
and drifts to lunch. Knowing this comes before any closer look, so that an analysis begins where there is
something to find, and nobody has to know beforehand what a conversation holds.

**Sources.** OWNER (2026-12-22, "discovering what the interview is about. Classifying it by kinds and
likelihood of ... content being present and where ... this can be used when an analysis spins up as a first
pass"); reviews/2026-12-22-kinds-of-analysis (row 17).

## UC-17.1 Know at a glance what a conversation is

- **Scope:** Open (OQ-9)
- **Actor:** Researcher
- **Goal:** See what a conversation is and what it is about without reading it.
- **Outcome:** Each conversation says what kind it is and how surely, what it was about, and whether it is more than one thing.

### REQ-17.1.1 Say what kind of conversation it is

The system shall state for each conversation as a whole how likely it is to be of each conversation kind
it knows.

- **Rationale:** People often do not say what a conversation was, and a title such as "Call with Jordan" does not tell.
- **Acceptance:** Without being told, the system gives the highest likelihood to interview for the two reference interviews, to meeting for the team meeting and the stakeholder review, and to focus group for the focus group.
- **Priority:** Must
- **Source:** OWNER (2026-12-22, "overall classification of the transcript itself")

### REQ-17.1.2 Say what it is about

The system shall state in at most three sentences what each conversation was about, what it was for, and what
came of it.

- **Acceptance:** Given only these sentences for the five reference conversations, a person who knows none of them tells which is which.
- **Priority:** Must
- **Source:** OWNER (2026-12-22, "what the interview is about")

### REQ-17.1.3 Say when it is more than one kind

The system shall name each conversation kind to which a considerable part of a conversation belongs, with that part.

- **Rationale:** An interview that turns into a sales talk halfway is both, and each half calls for something else.
- **Acceptance:** A reference conversation that is an interview for its first half and a planning meeting for its second is given as both, each with its half.
- **Priority:** Must
- **Source:** OWNER (2026-12-22, "multiple kinds")

### REQ-17.1.4 Say when it is none of them

The system shall say that a conversation fits none of the kinds it knows, and describe it in words of its own,
instead of naming the nearest.

- **Acceptance:** A reference conversation of a kind that was taken off the list is given as none of them, with a fitting description.
- **Priority:** Should
- **Source:** NEW (consistency with REQ-16.3.4)

## UC-17.2 Know what a conversation holds, and where

- **Scope:** Open (OQ-9)
- **Actor:** Researcher
- **Goal:** Know which kinds of content are in a conversation, and go straight to them.
- **Outcome:** For each kind of content, how likely it is to be there, how much of it there is, and the places to look.

### REQ-17.2.1 Say how likely each kind of content is

The system shall state for each kind of content, such as decisions, promises, experiences with a product,
problems, arguments, or personal talk, how likely a conversation is to hold it, each apart from the others.

- **Rationale:** Kinds of content do not shut one another out. If their likelihoods had to share one whole, a conversation rich in everything would look unsure of everything.
- **Acceptance:** On the reference meeting, decisions, promises, and experiences of a user are all given as likely at once, and personal talk as unlikely.
- **Priority:** Must
- **Source:** OWNER (2026-12-22, "multiple kinds and likelihoods")

### REQ-17.2.2 Say where

The system shall name the places in a conversation where each kind of content is likely to be, and allow
one place to hold several kinds.

- **Acceptance:** On the reference meeting, the five places where a user's experience is retold are named, and the one of them that also explains a decision is named for both.
- **Priority:** Must
- **Source:** OWNER (2026-12-22, "and where")

### REQ-17.2.3 Say how much of it there is

The system shall state what share of a conversation each kind of content takes up, apart from how likely it is to
be there.

- **Rationale:** "Surely there, in one sentence" and "perhaps there, throughout" call for different things.
- **Acceptance:** One sure decision in a reference interview is given as very likely and very small.
- **Priority:** Should
- **Source:** NEW (design review, 2026-12-22)

### REQ-17.2.4 Tell one's own from what is retold

The system shall tell what people in a conversation say of themselves from what they pass on from someone
who is not there.

- **Rationale:** Feedback retold in a meeting is feedback. It weighs less than the same words from the user.
- **Acceptance:** On the reference meeting, what Maya Chen tells of a user's interview is given as a user's experience, retold.
- **Priority:** Must
- **Source:** OWNER (2026-12-22, one meeting that also holds feedback)

### REQ-17.2.5 Mean the likelihoods

The system shall give likelihoods of kinds and of places such that of those given the same likelihood that share
proves right.

- **Acceptance:** Of the places on the marked reference conversations given with nine chances in ten, about nine in ten hold what was named, within a margin TBD, and so for each other level.
- **Priority:** Must
- **Source:** NEW (consistency with REQ-16.3.3)

### REQ-17.2.6 Show what it was told by

The system shall name for each kind of content given as likely the statements that show it best.

- **Acceptance:** For each likely kind on the reference meeting, a person reads at most three statements and sees why.
- **Priority:** Should
- **Source:** NEW (consistency with REQ-04.1.1)

### REQ-17.2.7 Tell "not there" from "not looked for"

The system shall tell a kind of content that it looked for and did not find from one that it never looked for.

- **Acceptance:** After a new kind of content is added, conversations not yet looked at again say so, and are not counted as holding none.
- **Priority:** Must
- **Source:** NEW (design review, 2026-12-22)

## UC-17.3 Begin an analysis with a first pass

- **Actor:** Researcher
- **Goal:** Have an analysis look closely where there is something to find, and not pay for the rest.
- **Outcome:** The analysis begins with what is likely to hold something, says what it passed over, and misses next to nothing by it.

### REQ-17.3.1 Find where to look before looking closely

The system shall establish which conversations, and which places in them, are likely to hold what an analysis
looks for, before that analysis looks closely at any.

- **Acceptance:** For an analysis of promises over the reference project, the meetings come first, and the interviews that hold none come last.
- **Priority:** Must
- **Source:** OWNER (2026-12-22, "when an analysis spins up as a first pass")

### REQ-17.3.2 Offer the analyses that would find something

The system shall offer for each conversation the analyses that are likely to find something in it, each with how
likely and why.

- **Acceptance:** For the reference meeting, minutes and feedback on the product are both offered, and an interview's conduct is not.
- **Priority:** Must
- **Source:** OWNER (2026-12-22)

### REQ-17.3.3 Pass nothing over in silence

The system shall name what an analysis passed over because the first pass gave it little chance, with that
chance, and look at it closely when a person asks.

- **Rationale:** What was passed over looks just like what holds nothing.
- **Acceptance:** Each conversation and place passed over in a reference run is listed with its likelihood, and one step has it looked at.
- **Priority:** Must
- **Source:** NEW (design review, 2026-12-22)

### REQ-17.3.4 Miss next to nothing by it

The system shall pass something over only where analyses that begin with a first pass were measured to miss no more
than a set share of what a close look at everything finds.

- **Acceptance:** On the reference set, the share of findings lost to the first pass stays below the target (TBD) for every finding type; for a type above it, everything is looked at closely.
- **Priority:** Must
- **Source:** NEW (consistency with REQ-08.2.2)

### REQ-17.3.5 Check what was passed over

The system shall look closely at a share of what was passed over, and report what it found there.

- **Rationale:** A first pass that misses something never finds out by itself.
- **Acceptance:** With ten findings planted where the first pass gave little chance, the report's estimate of what was missed includes the true number.
- **Priority:** Should
- **Source:** NEW (design review, 2026-12-22)

## UC-17.4 Find the conversations that hold something

- **Actor:** Researcher
- **Goal:** Find, among hundreds of conversations, those worth opening for a question.
- **Outcome:** The conversations that are likely to hold a kind of content, likeliest first, and what a whole project is rich and poor in.

### REQ-17.4.1 List conversations by what they hold

The system shall list the conversations of a project that are likely to hold a given kind of content, likeliest first,
with the places.

- **Acceptance:** Asked for users' experiences, the reference project gives the user interview first, and the team meeting with its five places after it.
- **Priority:** Must
- **Source:** NEW (design review, 2026-12-22)

### REQ-17.4.2 Show what a project holds and lacks

The system shall show for a project how many conversations hold each kind of content and which kinds hardly occur.

- **Rationale:** A researcher who learns early that nobody talked about price can still ask.
- **Acceptance:** On a reference project in which no conversation touches one kind of content, that kind is named as missing.
- **Priority:** Should
- **Source:** NEW (design review, 2026-12-22)

## UC-17.5 Keep the picture right

- **Actor:** Reviewer
- **Goal:** Rely on what a conversation is said to hold, and put it right where it is wrong.
- **Outcome:** People's word stands, new kinds can be added, and how well it works is known.

### REQ-17.5.1 Let people settle it

The system shall let a person confirm, change, add, or take away a conversation's kind, a kind of content, or a place, and
keep that person's word over its own.

- **Acceptance:** A place taken away on a reference conversation stays away after a new look, and one added stays.
- **Priority:** Must
- **Source:** NEW (consistency with REQ-05.3.4)

### REQ-17.5.2 Say when it does not fit what was stated

The system shall say when what a conversation turns out to be differs from the kind a person recorded for it, and leave
the recorded kind as it is.

- **Acceptance:** A reference interview recorded as a meeting is pointed out with the reason, and stays a meeting until a person changes it.
- **Priority:** Should
- **Source:** NEW (design review, 2026-12-22)

### REQ-17.5.3 Look again when more is known

The system shall bring what a conversation is said to hold up to date when its statements are understood, or corrected,
in a way that bears on it, and keep what was said before in its history.

- **Acceptance:** When the reply that made a proposal a decision turns out to be only listening, and nothing else settled it, the place is no longer given as a decision, and the history says why.
- **Priority:** Must
- **Source:** NEW (consistency with REQ-16.4.1)

### REQ-17.5.4 Add a kind by describing it

The system shall let a person add a conversation kind or a kind of content by describing it with examples, and look for it in
conversations that are already there.

- **Acceptance:** A kind of content described today is found, with places, in reference conversations added before.
- **Priority:** Must
- **Source:** NEW (consistency with REQ-13.4.5)

### REQ-17.5.5 Measure it

The system shall report for each kind of content how often it was missed, how often it was named where there was none, and how
far its places were off, on conversations marked by people.

- **Rationale:** Missing something costs more here than looking once in vain.
- **Acceptance:** On marked reference conversations with planted mistakes, all three figures equal those worked out by hand.
- **Priority:** Must
- **Source:** NEW (consistency with REQ-08.1.3)

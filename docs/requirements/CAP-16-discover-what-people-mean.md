# CAP-16 Discover what people mean

**Intent.** Find out what people are actually saying, which is often not what their words say, and
check that it was understood rightly. This is the heart of the system. A decision, a promise, a theme,
or a report is worth no more than the understanding of the statements under it, so everything else
rests on this, and nothing else may weaken it.

**Sources.** OWNER (2026-12-22, "it discovers and validates what ... people are actually saying not what is
written in text"); reviews/2026-12-22-kinds-of-analysis; CAP-02, where the first of these requirements stood.

## UC-16.1 Know what a statement means

- **Actor:** Researcher
- **Goal:** Know what a speaker meant, and not only which words were used.
- **Outcome:** Every statement says in full what was meant, what it does, to whom, and in response to what; what is said indirectly is found, and every doubt is marked.
- **Scope:** Open (OQ-9)

### REQ-16.1.1 Say in full what was meant

The system shall state what was meant by each statement, in words that can be understood by someone who
has not read the conversation.

- **Rationale:** "Perfect." is worth nothing to whoever comes later. "Priya accepts that Ravi writes the design by 27 March" is.
- **Acceptance:** On the reference meeting, "Perfect." names who accepts, whose promise, what was promised, and by when. A reader who sees only these sentences tells correctly what the meeting settled.
- **Priority:** Must
- **Source:** OWNER (2026-12-22)

### REQ-16.1.2 Say what each statement does

The system shall state what each statement does in the conversation, such as making a point,
asking, answering, agreeing, objecting, deciding, promising, or only showing that someone is
listening, and allow one statement to do several things.

- **Acceptance:** On the reference meeting, "Yes, please log that" is shown to answer a question, approve a wording, and ask for something to be recorded; accuracy over all statements meets the target (TBD).
- **Priority:** Must
- **Source:** OWNER (2026-12-22)

### REQ-16.1.3 Tie each statement to what it responds to

The system shall name what each responding statement responds to: the earlier statement, proposal,
person, or topic that it answers, accepts, rejects, corrects, or takes further.

- **Rationale:** "Okay" says nothing until one knows what it answers. The previous project labeled such a sentence "Answer" and never said to what.
- **Acceptance:** On the reference meeting, each of the two replies "Perfect" is tied to the promise it accepts; accuracy over all responding statements meets the target (TBD).
- **Priority:** Must
- **Source:** OWNER (2026-12-22)

### REQ-16.1.4 Say whom a statement addresses

The system shall state whether a statement is addressed to one person, to several, or to the whole
group.

- **Acceptance:** On the reference meeting, each request made to one person names that person.
- **Priority:** Should
- **Source:** OWNER (2026-12-22)

### REQ-16.1.5 Say what words such as "that" stand for

The system shall state, for each statement that cannot be understood without it, what its words
for people and things mentioned elsewhere stand for.

- **Acceptance:** On the reference meeting, "I can own the technical design for that" names the work it is about.
- **Priority:** Should
- **Source:** OWNER (2026-12-22)

### REQ-16.1.6 Never take a listening sound for consent

The system shall treat a short reply as agreement, a promise, or an answer only where the
conversation shows that it is one.

- **Rationale:** A decision nobody made, resting on somebody's "mm-hm", is worse than a missed one.
- **Acceptance:** In a reference set of short replies marked by a person, none that only shows listening is counted as agreement, and no finding rests on one.
- **Priority:** Must
- **Source:** OWNER (2026-12-22)

### REQ-16.1.7 Say when a statement can be read in more than one way

The system shall give the likeliest understanding of a statement that allows several, name the
others, and mark it as uncertain.

- **Acceptance:** On reference statements that two careful people read differently, the system marks doubt and names both readings.
- **Priority:** Must
- **Source:** OWNER (2026-12-22)

### REQ-16.1.8 Find what is said indirectly

The system shall recognize a statement whose words say less than, more than, or something other than what the
speaker meant, such as a hint, a polite refusal, a softened objection, irony, or an answer that avoids the
question, and state both what the words say and what was meant.

- **Rationale:** "We could look at that some time" is often a no. Reading a no as a yes is the costliest mistake there is here, and seeing hidden meaning where there is none is the next.
- **Acceptance:** On reference statements that people marked as indirect, and as many plain ones that look like them, the shares found and falsely found meet the target (TBD).
- **Priority:** Must
- **Source:** OWNER (2026-12-22, "not what is written in text")

### REQ-16.1.9 Keep what was said apart from what was meant

The system shall always show what it understood as its own understanding, with the exact words beside
it, and never as something the speaker said.

- **Acceptance:** Wherever a meaning is shown or handed on, the words it was drawn from are one step away, and no quotation holds a word that was not spoken.
- **Priority:** Must
- **Source:** NEW (design review, 2026-12-22)

## UC-16.2 Follow what is on the table

- **Actor:** Team lead
- **Goal:** Know what was raised, how it went, and where it stands, without following the talk again.
- **Outcome:** Everything that people put to one another is named once, with what each statement did to it and how it stands.

### REQ-16.2.1 Name each point

The system shall name each point that a conversation puts on the table, such as a question, request, proposal,
offer, promise, decision, or problem, once, in words that can be understood alone.

- **Rationale:** An "okay" acts on something. Unless that is named, what the okay did cannot be said.
- **Acceptance:** On the reference meeting, every point marked by a person is named once, and a point raised again later is the same one.
- **Priority:** Must
- **Source:** OWNER (2026-12-22, "what is that okay?"); NEW (design review, 2026-12-22)

### REQ-16.2.2 Say what each statement did to it

The system shall state which points each statement acts on, and what it does to each: raise, explain,
support, object, change, soften, accept, settle, drop, or repeat it.

- **Acceptance:** On the reference meeting, the course of the promise to write the design names its six statements in order, each with what it did.
- **Priority:** Must
- **Source:** OWNER (2026-12-22)

### REQ-16.2.3 Say where each point stands

The system shall state where each point stands at any moment of the conversation and at its end: open,
answered, promised, accepted, decided, or dropped, by whom, on what terms, and who said nothing.

- **Acceptance:** On the reference meeting, budgets as a range are open at the question whether to commit, a stretch goal after the answer, and an objective that may come at the end; when a person says that a reply was only listening, the point is open again, unless another statement settled it too.
- **Priority:** Must
- **Source:** NEW (design review, 2026-12-22)

## UC-16.3 Check that it was understood rightly

- **Actor:** Reviewer
- **Goal:** Trust an understanding because it was checked, and not because it sounds right.
- **Outcome:** Every understanding shows what it rests on, how sure it is, and what it was checked against; what the conversation does not show is left open.
- **Scope:** Open (OQ-9)

### REQ-16.3.1 Show what an understanding rests on

The system shall name, for each understanding, the statements that show it.

- **Acceptance:** For any meaning, action, or link on the reference meeting, the statements it rests on are listed, and with one of them taken away the understanding is looked at again.
- **Priority:** Must
- **Source:** NEW (consistency with REQ-04.1.1)

### REQ-16.3.2 Check it against how people took it

The system shall compare its understanding of a statement with how the others responded to it and with
what is said about it later, such as a correction or a reading back, and name each place where the
two do not fit.

- **Rationale:** People show one another all the time how they understood what was said. Nobody knew better at that moment.
- **Acceptance:** On the reference meeting, the system names the points settled and then left out when the decisions and actions were read back, and nothing else.
- **Priority:** Must
- **Source:** OWNER (2026-12-22, "validates"); NEW (design review, 2026-12-22)

### REQ-16.3.3 Say how sure it is, and mean it

The system shall state how likely each understanding is, such that of those given the same likelihood that share proves right.

- **Acceptance:** Of the reference statements understood with nine chances in ten, about nine in ten are as people marked them, within a margin TBD, and so for each other level.
- **Priority:** Must
- **Source:** NEW (consistency with REQ-04.2.2)

### REQ-16.3.4 Leave open what the conversation does not show

The system shall say that it cannot tell what was meant where the conversation does not show it,
instead of choosing.

- **Acceptance:** Of reference statements that people marked as impossible to tell, the share given a definite meaning stays below a target (TBD).
- **Priority:** Must
- **Source:** NEW (design review, 2026-12-22)

### REQ-16.3.5 Let people settle it in one step

The system shall let a person who took part, or a reviewer, confirm, correct, or reject an
understanding in one step from where it is shown.

- **Acceptance:** A doubtful reference statement is settled in one step, and everything that rests on it follows.
- **Priority:** Must
- **Source:** OWNER (2026-12-22, "validates"); NEW (consistency with REQ-05.3.4)

### REQ-16.3.6 Keep apart what people see differently

The system shall keep each person's understanding where careful people differ, name who holds which, and not
count one of them as a mistake.

- **Rationale:** People agree far more often on what a statement does than on what was intended by it. A single right answer would then be made up.
- **Acceptance:** Two people's different understandings of one reference statement are both shown, and an analysis that rests on it says so.
- **Priority:** Should
- **Source:** NEW (design review, 2026-12-22)

### REQ-16.3.7 Give the word of those who were there the most weight

The system shall prefer what a person who took part says was meant to every other judgment, and what a
reviewer says to every judgment of its own.

- **Acceptance:** After a participant settles a reference statement, neither a new analysis nor a reviewer's different understanding changes what stands; the reviewer's is kept beside it.
- **Priority:** Must
- **Source:** NEW (consistency with REQ-05.3.4)

### REQ-16.3.8 Look harder where it is less sure

The system shall put more effort into understanding a statement the less sure it is what was meant.

- **Rationale:** A plain yes or no hides which answers are worth a second look. How sure it is shows where more thinking pays, and where it would be wasted.
- **Acceptance:** On the reference statements, with the same effort in all, more mistakes are found than when every statement gets an equal part of it.
- **Priority:** Must
- **Source:** OWNER (2026-12-22, "we spend additional effort in places where it is needed and not where it isn't")

### REQ-16.3.9 Hand on how likely each reading was

The system shall give whoever looks at a statement next how likely each reading was found to be, unless they are meant to judge without knowing.

- **Rationale:** "Agrees 45%, only listens 40%" tells the next one far more than "agrees" does. It is one more thing to go by.
- **Acceptance:** For a doubtful reference statement, the second look and every finding that rests on it have the likelihood of each reading, and not only the likeliest one.
- **Priority:** Must
- **Source:** OWNER (2026-12-22, "another reference point")

## UC-16.4 Keep the understanding true

- **Actor:** Researcher
- **Goal:** Rely on what was understood last month, although more has been said since.
- **Outcome:** An understanding is looked at again when something bears on it, and at the words themselves when a question needs it.

### REQ-16.4.1 Look again when more is known

The system shall look again at a statement when a later statement, a later conversation, or a
correction bears on what was meant by it, and keep what was understood before in its history.

- **Acceptance:** When a person in a later reference meeting says "I never agreed to that date", the reply that had been taken as acceptance is marked for another look, with the reason.
- **Priority:** Should
- **Source:** OWNER (2026-12-22, context "added, changed and removed")

### REQ-16.4.2 Go back to the words when a question needs it

The system shall look at the words again when a question asks about something that no kept understanding
answers, and say that it did.

- **Rationale:** Whatever is worked out beforehand was worked out without knowing the question.
- **Acceptance:** Asked something about the reference meeting that nobody foresaw, the system answers from the words and says so.
- **Priority:** Must
- **Source:** NEW (design review, 2026-12-22)

## UC-16.5 Find the best way to judge

- **Actor:** Owner
- **Goal:** Choose how meaning is judged by results, and choose again when a better way appears.
- **Outcome:** Ways of judging are compared on the same questions with what people say, and each kind of question goes to the way that does it best.
- **Scope:** Open (OQ-9)

### REQ-16.5.1 Put the same questions to every way of judging

The system shall put the same questions about the same statements to each way of judging meaning, and
report for each kind of question how often it is right, how often its certainty holds, how often it
agrees with itself, how long it takes, and what it costs.

- **Acceptance:** Two ways of judging are compared on the reference statements, and the report shows all five for each kind of question.
- **Priority:** Must
- **Source:** OWNER (2026-12-22, "I want to test this")

### REQ-16.5.2 Know how far people agree

The system shall report, beside each result, how often two careful people agree on the same questions.

- **Rationale:** Without it no result can be read. Where careful people agree in eight cases of ten, eight may be all there is to reach.
- **Acceptance:** Every result on the reference statements stands beside the agreement of the people who marked them.
- **Priority:** Must
- **Source:** NEW (design review, 2026-12-22)

### REQ-16.5.3 Weigh mistakes by what they do

The system shall count a consent that nobody gave, and an objection that was missed, as worse than a doubt
too many.

- **Acceptance:** Of two ways of judging with the same number of mistakes, the one that takes listening for agreement scores lower.
- **Priority:** Must
- **Source:** NEW (consistency with REQ-16.1.6)

### REQ-16.5.4 Have one judgment checked by another

The system shall be able to have a judgment made in one way checked in another that does not know the
first, and mark the statement as uncertain where they differ.

- **Acceptance:** Of mistakes planted in the first judgments, the share marked as uncertain is reported for each pair of ways.
- **Priority:** Should
- **Source:** OWNER (2026-12-22, "discovers and validates")

### REQ-16.5.5 Choose what happens at each degree of doubt

The system shall let the owner set, for each kind of question, what is done at each degree of certainty, such as
letting an understanding stand, looking again with more of the conversation, having another judge it, asking a person, or leaving it open.

- **Acceptance:** After the owner raises the certainty at which a consent stands by itself, the reference statements that now fall below it are looked at again, and no others.
- **Priority:** Must
- **Source:** OWNER (2026-12-22, "one of many possibilities we can set up")

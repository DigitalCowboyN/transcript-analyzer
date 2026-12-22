# CAP-08 Assure quality

**Intent.** Know how good the findings are, in numbers, before trusting them or changing how
they are produced, and keep improving from what reviewers correct. Without this, no claim
that a method is better can be checked.

**Sources.** NOTES (eval before rebuild; choose by score); EVAL; MANIFEST (ground truth);
the old project had no extraction-quality measure, which the review found to be its largest gap.

## UC-08.1 Measure findings against reference answers

- **Actor:** Owner
- **Goal:** Know how accurate the findings are, for each kind of finding.
- **Outcome:** A score for each finding type, attribution, and name grouping, against hand-checked answers.

### REQ-08.1.1 Keep a reference set

The system shall keep a reference set of conversations with hand-checked answers that covers
every labeling state it accepts and every finding type in its standard lenses.

- **Acceptance:** Every labeling state in REQ-01.1.1 and every finding type in UC-03.1 to UC-03.3 has reference answers in at least one conversation.
- **Priority:** Must
- **Source:** MANIFEST; EVAL

### REQ-08.1.2 Check the reference answers

The system shall check that every reference answer is consistent with its conversation, such
as that its evidence appears there word for word.

- **Acceptance:** A reference answer whose evidence is not in its conversation is reported as an error.
- **Priority:** Must
- **Source:** EVAL (gold check)

### REQ-08.1.3 Score what matters

The system shall score findings for coverage of the required answers, correctness, grounding,
and duplication; speaker attribution for accuracy; and name grouping for wrong splits and
merges.

- **Acceptance:** A scorecard for a method run on the reference set reports each of these by conversation and by finding type.
- **Priority:** Must
- **Source:** EVAL

### REQ-08.1.4 Score fairly

The system shall score a finding as matching a reference answer when their evidence
substantially overlaps, so that wording differences alone do not decide the score.

- **Acceptance:** A finding whose evidence covers half or more of a reference answer's evidence scores as a match; a finding that paraphrases without quoting does not.
- **Priority:** Should
- **Source:** EVAL (overlap matching)

### REQ-08.1.5 Never fit the answers to the method

The system shall change reference answers only to correct them against their conversation,
never to make a method score better.

- **Acceptance:** Every change to the reference answers records the reason it was made, and that reason is a fix against the conversation.
- **Priority:** Must
- **Source:** NOTES (never change gold to make a system pass)

### REQ-08.1.6 Measure every supported language

The system shall offer analysis in a language only once the reference set has conversations in
that language with hand-checked answers.

- **Acceptance:** Support for a language with no reference conversations is refused or marked as unmeasured, and its findings say so.
- **Priority:** Should
- **Source:** OWNER (OQ-3)

### REQ-08.1.7 Measure consistency between runs

The system shall measure how much the findings differ between repeated runs of the same method
on the same conversation.

- **Rationale:** A method that gives different findings each time cannot be trusted or compared on one run's score.
- **Acceptance:** Running a method several times on the reference set reports, by finding type, how much the runs agree.
- **Priority:** Should
- **Source:** NEW (intent review, 2026-12-20)

### REQ-08.1.8 Measure by length

The system shall measure how the quality of findings changes with the length of a conversation and
with where in it they were said.

- **Rationale:** Quality can fall long before anything fails, and nothing in the result would show it. The present reference conversations are too short to tell: the longest is about twenty minutes of talk.
- **Acceptance:** For each method, coverage and accuracy are reported at five or more lengths up to a full day, and for each tenth of a conversation.
- **Priority:** Must
- **Source:** OWNER (2026-12-22)

### REQ-08.1.9 Measure what findings are built on

The system shall measure, apart from findings, how well conversations are divided into topics, how well people and names are
linked across conversations, and whether the wording of a finding says what its evidence says.

- **Rationale:** A finding can cite the right words and still say something else. A wrong link spoils every count built on it.
- **Acceptance:** A scorecard for the reference set reports all three, each with planted mistakes counted as worked out by hand.
- **Priority:** Should
- **Source:** NOTES (eval gaps to close)

### REQ-08.1.10 Measure on real conversations

The system shall measure methods on real conversations beside written ones, and show those who see the results nothing of
the real ones they may not see.

- **Rationale:** Written conversations are orderly. In all five of today's, each speaker can be told from the words.
- **Acceptance:** A scorecard gives the real ones apart from the written ones; a person without access to them sees the figures and none of the words.
- **Priority:** Must
- **Source:** NOTES (real transcripts before judging anything)

## UC-08.2 Choose and change methods safely

- **Actor:** Owner
- **Goal:** Pick the method that produces findings, and change it, on evidence.
- **Outcome:** Methods are compared on quality, cost, and time, and a change that makes things worse is caught before it is used.

### REQ-08.2.1 Compare methods side by side

The system shall compare two or more methods on the reference set for quality, cost, and time.

- **Acceptance:** A comparison of two methods reports all three for each, by finding type.
- **Priority:** Must
- **Source:** NOTES (choose the method by its score)

### REQ-08.2.2 Measure before use

The system shall not put a method into use until it has been scored on the reference set.

- **Acceptance:** Every method in use has a score on record from the current reference set.
- **Priority:** Must
- **Source:** NOTES

### REQ-08.2.3 Catch regressions

The system shall detect when a change to a method or lens makes any score worse than the
method in use by more than a tolerance (TBD).

- **Acceptance:** A deliberately weakened method is flagged before it goes into use.
- **Priority:** Should
- **Source:** NEW

## UC-08.3 Learn from corrections

- **Actor:** Owner
- **Goal:** Use what reviewers correct in real work to see where methods fail.
- **Outcome:** Correction rates show which finding types need work, and corrected conversations can become reference answers.

### REQ-08.3.1 Report correction rates

The system shall report how often reviewers change, reject, or add findings, by finding type
and method.

- **Acceptance:** After a set of corrections on a reference conversation, the reported rates match the corrections made.
- **Priority:** Should
- **Source:** NOTES (learn from corrections)

### REQ-08.3.2 Promote corrected conversations

The system shall let the owner add a reviewed conversation to the reference set, with its
corrected findings as the answers, when its use permits.

- **Acceptance:** A reviewed conversation can be added, and the reference check (REQ-08.1.2) passes for it.
- **Priority:** Could
- **Source:** NEW

### REQ-08.3.3 Learn a project's ways from its corrections

The system shall be able to use the corrections people made in a project when it analyzes further conversations of that
project, once this was measured to give better findings, and name the corrections it used.

- **Rationale:** Whoever has corrected the same thing five times expects it to be right the sixth.
- **Acceptance:** On a reference project with corrections of one repeated mistake, the next conversation shows fewer of it, and its findings name the corrections; without a measured gain it stays off.
- **Priority:** Could
- **Source:** NOTES (learn from corrections); NEW (left out of the first design for lack of a requirement)

## UC-08.4 Measure without a person present

- **Actor:** Owner
- **Goal:** Have quality measured automatically, on every change, without anyone attending it.
- **Outcome:** The whole reference set is analyzed and scored unattended, using testing access that is separate from production.

### REQ-08.4.1 Run unattended

The system shall analyze and score the whole reference set with no person present.

- **Acceptance:** A run started by a change or a schedule ends with a scorecard, and no person acts during it.
- **Priority:** Must
- **Source:** OWNER (OQ-5)

### REQ-08.4.2 Separate testing access from production

The system shall let testing reach outside services through different access from production,
chosen by the owner's settings alone.

- **Acceptance:** The same reference run succeeds under testing access and under production access, switched by settings alone, and each scorecard records which access it used.
- **Priority:** Must
- **Source:** OWNER (OQ-5)

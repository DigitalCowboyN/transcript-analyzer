# EL-SCORER Scorer

- **Level:** Component
- **Parent:** EL-EVAL
- **Uses:** IF-ANSWERS, IF-HITS, IF-PREDS, IF-SOUND
- **Technology:** Rattle (DEC-0018)
- **Responsibility:** Turn predictions and reference answers into a scorecard.

## DR-SCORER-001 Score what matters

The scorer shall report recall, precision, grounding, duplication, speaker accuracy, and wrong splits and merges of names, by conversation and by finding type.

- **Satisfies:** REQ-08.1.3
- **Acceptance:** A hand-made prediction with known faults gets exactly the expected number for each.

## DR-SCORER-002 Say what it could not score

The scorer shall name each finding type and conversation it had no answers or predictions for.

- **Derived:** A missing score is otherwise easily read as a good one.
- **Acceptance:** Leaving out one prediction file shows it as not scored, and never as zero or full marks.

## DR-SCORER-003 Score by length and place

The scorer shall report coverage and accuracy by length of conversation, and by the tenth of the conversation in which the evidence stands.

- **Satisfies:** REQ-08.1.8
- **Acceptance:** A made-up prediction that misses everything in the seventh tenth of long conversations shows exactly that.

## DR-SCORER-004 Score statements and analyses

The scorer shall report how often what a statement does, whom it addresses, and what it responds to agrees with people's marks, short replies apart, and the same figures for every analysis as for a lens.

- **Satisfies:** REQ-08.1.3, REQ-13.4.4
- **Acceptance:** A prediction file with twenty planted errors in statements gets exactly the score worked out by hand.

## DR-SCORER-005 Score judgments beside people

The scorer shall report for each way of judging and each kind of question how often it is right, how well its shares hold, and how often it agrees with itself, beside how often the people who marked the statements agree with one another.

- **Satisfies:** REQ-16.5.1, REQ-16.5.2
- **Acceptance:** On answers made up to be right in a known share, the report shows that share, and people's agreement stands in the next column.

## DR-SCORER-006 Weigh what a mistake does

The scorer shall count consent that nobody gave and an objection that was missed by the weight set for them, and report both by themselves.

- **Satisfies:** REQ-16.5.3
- **Acceptance:** Of two sets with ten mistakes each, the one with three false consents scores lower, and the three are listed.

## DR-SCORER-007 Score maps

The scorer shall report for each kind of content how often it was missed, how often it was named where there was none, how far its places lie from those people marked, and how well its shares hold.

- **Satisfies:** REQ-17.5.5
- **Acceptance:** A made-up map with planted mistakes of each sort gets exactly the figures worked out by hand.

## DR-SCORER-008 Score what findings are built on

The scorer shall report how far topic boundaries lie from those people marked, and wrong links and missed links of people and names across conversations.

- **Satisfies:** REQ-08.1.9
- **Acceptance:** With Priya Nair linked to Priya Nandan, and Maya Chen left apart in two conversations, it reports one wrong link and one missed.

## DR-SCORER-009 Score what a finding says

The scorer shall report for findings that match a reference answer how often their wording says the same, as judged by whoever judges best on wordings that people marked.

- **Satisfies:** REQ-08.1.9
- **Rationale:** Today only the place of the evidence is scored. A finding that cites the right words and turns them around scores full marks.
- **Acceptance:** Of findings with planted reversals, such as "wants" for "does not want", the share reported as wrong is within the target (OQ-4) of the true one.

## DR-SCORER-010 Keep real and written apart

The scorer shall report real and written conversations in separate columns, and for the real ones figures only.

- **Satisfies:** REQ-08.1.10
- **Acceptance:** A scorecard of both parts shows two columns, and holds no word of a conversation from the private part.

# EL-PLAN Reading planner

- **Level:** Component
- **Parent:** EL-PIPE
- **Uses:** IF-METHODS
- **Responsibility:** Decide whether a conversation is read whole or in parts, and which parts, and prepare them.

## How it works

Each method version has a reading length for each lens: the longest conversation on which it was
measured to miss no more than on a short one (DR-METHOD-005). Up to that length, the whole
conversation is one part, and nothing below applies.

Beyond it, the planner cuts at topic boundaries into parts that fit. Each reader of a part gets three
things:

| Given | What it is | What the reader does with it |
| --- | --- | --- |
| Frame | who takes part, the date, what kind of conversation it is and what it is about (DA-MAP), the topics of the whole conversation in order, and the names and terms used | understands who and what is meant |
| Its own part | consecutive whole topics | finds everything the lens asks for |
| Margins | the turns just before and just after | finds things there too, so what crosses a cut is seen whole at least once, and two readers can be compared |

The planner calls no outside service. The same conversation, method, and lens always give the same
parts.

## DR-PLAN-001 Read whole while that is safe

The reading planner shall have a conversation read whole when it is no longer than the reading length of the method and lens.

- **Satisfies:** REQ-03.6.1
- **Rationale:** Every cut can lose something. It is made only when not cutting is measured to lose more.
- **Acceptance:** A conversation one turn under the reading length makes one part, and one a turn over makes two.

## DR-PLAN-002 Give each turn to one part

The reading planner shall place every turn in exactly one part, each part being consecutive whole topics that fit the reading length with frame and margins.

- **Satisfies:** REQ-03.6.1
- **Acceptance:** For a hundred made-up conversations, parts cover every turn once and none is too long; a topic too long by itself is cut at its longest pause between turns.

## DR-PLAN-003 Overlap the parts

The reading planner shall add to each part margins of the turns before and after it, at least a tenth of its length on each side.

- **Satisfies:** REQ-03.6.2
- **Rationale:** The share is a first guess, to be tuned by measurement.
- **Acceptance:** A statement of up to twenty turns that crosses a cut lies whole within at least one part and its margins.

## DR-PLAN-004 Give every reader the same frame

The reading planner shall give each part the same frame, made from the results of the earlier steps.

- **Satisfies:** REQ-03.6.1
- **Rationale:** A reader who joins in the fifth hour needs to know who is talking and what about.
- **Acceptance:** The frame is the same in every part of a conversation, and names every participant and topic.

## DR-PLAN-005 Pass over parts only in what is too long

The reading planner shall leave out a part of a conversation beyond the reading length when its map gives no kind of content the lens needs a share above the threshold there, and never a part of a shorter one.

- **Satisfies:** REQ-17.3.1, REQ-17.3.4
- **Rationale:** In the reference conversations, three quarters of all stretches hold something. Leaving parts out of those saves little and can lose a lot.
- **Acceptance:** On a long reference conversation, a lens for promises gets the parts with places and their margins, and the others are named as passed over; on a short one, one part holds everything.
